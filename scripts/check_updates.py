#!/usr/bin/env python3
"""Check U.S. DoD/DoW cATO official documents for updates and optionally open GitHub Issues."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable


USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


@dataclass
class FetchResult:
    status_code: int
    headers: dict[str, str]
    body: bytes
    final_url: str
    error: str | None = None


class LinkExtractor(HTMLParser):
    """Extract anchor text and href pairs from HTML."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._current_href: str | None = None
        self._text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            attr_map = {k.lower(): v for k, v in attrs}
            href = attr_map.get("href")
            if href:
                self._current_href = href.strip()
                self._text_parts = []

    def handle_data(self, data: str) -> None:
        if self._current_href is not None:
            self._text_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._current_href is not None:
            text = re.sub(r"\s+", " ", "".join(self._text_parts)).strip()
            self.links.append((text, self._current_href))
            self._current_href = None
            self._text_parts = []


def parse_raw_http_headers(raw: bytes) -> dict[str, str]:
    """Parse the final HTTP response header block from curl -D output."""
    text = raw.decode("latin-1", errors="replace")
    blocks = [b.strip() for b in re.split(r"\r?\n\r?\n", text) if b.strip()]
    if not blocks:
        return {}
    final_block = blocks[-1]
    headers: dict[str, str] = {}
    for line in final_block.splitlines()[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            headers[k.strip().lower()] = v.strip()
    return headers


def fetch_with_curl(url: str, timeout: int = 60) -> FetchResult:
    """Fetch a URL using curl (HTTP/2 + standard TLS stack, more WAF-friendly on .gov/.mil)."""
    with tempfile.NamedTemporaryFile(delete=False) as hdr_tmp, tempfile.NamedTemporaryFile(
        delete=False
    ) as body_tmp:
        hdr_path = hdr_tmp.name
        body_path = body_tmp.name

    try:
        cmd = [
            "curl",
            "-sS",
            "-L",
            "--http2",
            "--compressed",
            "--retry",
            "3",
            "--retry-delay",
            "2",
            "--max-time",
            str(timeout),
            "-A",
            USER_AGENT,
            "-H",
            "Accept: text/html,application/pdf,application/xhtml+xml,*/*;q=0.9",
            "-H",
            "Accept-Language: en-US,en;q=0.9",
            "-D",
            hdr_path,
            "-o",
            body_path,
            "-w",
            "%{http_code}\n%{url_effective}",
            url,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            err = proc.stderr.strip() or f"curl exited with code {proc.returncode}"
            return FetchResult(0, {}, b"", url, error=err)

        lines = proc.stdout.strip().splitlines()
        status_code = int(lines[0]) if lines and lines[0].isdigit() else 0
        final_url = lines[1] if len(lines) > 1 else url
        headers = parse_raw_http_headers(Path(hdr_path).read_bytes())
        body = Path(body_path).read_bytes()
        return FetchResult(status_code, headers, body, final_url)
    finally:
        for p in (hdr_path, body_path):
            try:
                os.unlink(p)
            except OSError:
                pass


def fetch_with_urllib(url: str, timeout: int = 60) -> FetchResult:
    """Fallback URL fetcher using Python urllib."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/pdf,*/*;q=0.9",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            return FetchResult(resp.status, headers, resp.read(), resp.geturl())
    except urllib.error.HTTPError as exc:
        headers = {k.lower(): v for k, v in exc.headers.items()} if exc.headers else {}
        return FetchResult(exc.code, headers, b"", url, error=f"HTTP {exc.code}: {exc.reason}")
    except Exception as exc:  # noqa: BLE001
        return FetchResult(0, {}, b"", url, error=str(exc))


def default_fetch(url: str, timeout: int = 60) -> FetchResult:
    if shutil.which("curl"):
        return fetch_with_curl(url, timeout=timeout)
    return fetch_with_urllib(url, timeout=timeout)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_valid_pdf(data: bytes) -> bool:
    """Verify PDF magic header to prevent treating HTML WAF/error pages as PDF updates."""
    return b"%PDF-" in data[:1024]


def extract_library_links(
    html_bytes: bytes, base_url: str, keywords: list[str]
) -> list[dict[str, str]]:
    """Extract normalized, keyword-matched links from the DoD/DoW CIO Library page."""
    parser = LinkExtractor()
    parser.feed(html_bytes.decode("utf-8", errors="replace"))
    lowered_keywords = [k.lower() for k in keywords]

    seen: set[tuple[str, str]] = set()
    matched: list[dict[str, str]] = []
    for text, href in parser.links:
        if not href or href.startswith(("#", "javascript:", "mailto:")):
            continue
        abs_url = urllib.parse.urljoin(base_url, href)
        # Strip unstable cache-busting query params like ?ver=... when normalizing comparison key
        parsed = urllib.parse.urlsplit(abs_url)
        clean_url = urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", ""))
        haystack = f"{text} {clean_url}".lower()
        if any(kw in haystack for kw in lowered_keywords):
            key = (text, clean_url)
            if key not in seen:
                seen.add(key)
                matched.append({"text": text, "url": clean_url})

    matched.sort(key=lambda item: (item["url"].lower(), item["text"].lower()))
    return matched


def evaluate_sources(
    sources: list[dict[str, Any]],
    baseline: dict[str, Any],
    fetcher: Callable[[str], FetchResult] = default_fetch,
    update_baseline: bool = False,
    now_iso: str | None = None,
) -> dict[str, Any]:
    """Evaluate all configured sources against baseline and return a structured report."""
    timestamp = now_iso or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    baseline_initialized = bool(baseline.get("initialized", False))
    old_entries: dict[str, Any] = baseline.get("entries", {})
    new_entries: dict[str, Any] = json.loads(json.dumps(old_entries))

    updates: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    results: list[dict[str, Any]] = []

    for src in sources:
        src_id = src["id"]
        src_type = src["type"]
        url = src["url"]
        tier = src.get("tier", "Unknown")
        title = src.get("title", src_id)
        translation_path = src.get("translation_path")

        resp = fetcher(url)

        if resp.error and resp.status_code == 0:
            errors.append(
                {
                    "id": src_id,
                    "tier": tier,
                    "title": title,
                    "url": url,
                    "reason": resp.error,
                }
            )
            results.append({"id": src_id, "tier": tier, "title": title, "status": "ERROR", "detail": resp.error})
            continue

        if resp.status_code in (404, 410):
            fingerprint = f"{src_id}:http-{resp.status_code}"
            warnings.append(
                {
                    "id": src_id,
                    "tier": tier,
                    "title": title,
                    "url": url,
                    "translation_path": translation_path,
                    "kind": "url_not_found",
                    "status_code": resp.status_code,
                    "fingerprint": fingerprint,
                }
            )
            results.append(
                {
                    "id": src_id,
                    "tier": tier,
                    "title": title,
                    "status": "WARNING",
                    "detail": f"HTTP {resp.status_code} (URL moved or removed)",
                }
            )
            continue

        if resp.status_code != 200:
            reason = f"HTTP {resp.status_code} (possible WAF/transient error)"
            errors.append(
                {
                    "id": src_id,
                    "tier": tier,
                    "title": title,
                    "url": url,
                    "reason": reason,
                }
            )
            results.append({"id": src_id, "tier": tier, "title": title, "status": "ERROR", "detail": reason})
            continue

        if src_type == "pdf":
            if not is_valid_pdf(resp.body):
                reason = "HTTP 200 returned non-PDF content (possible WAF challenge page)"
                errors.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "url": url,
                        "reason": reason,
                    }
                )
                results.append({"id": src_id, "tier": tier, "title": title, "status": "ERROR", "detail": reason})
                continue

            digest = sha256_bytes(resp.body)
            entry = {
                "type": "pdf",
                "url": url,
                "final_url": resp.final_url,
                "sha256": digest,
                "content_length": len(resp.body),
                "last_modified": resp.headers.get("last-modified"),
                "etag": resp.headers.get("etag"),
                "checked_at": timestamp,
            }

            prev = old_entries.get(src_id)
            if update_baseline or not baseline_initialized or prev is None:
                new_entries[src_id] = entry
                status_label = "INITIALIZED" if (update_baseline or not baseline_initialized or prev is None) else "OK"
                results.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "status": status_label,
                        "detail": f"sha256:{digest[:12]} ({len(resp.body):,} bytes)",
                    }
                )
            elif prev.get("sha256") != digest:
                fingerprint = f"{src_id}:{digest[:16]}"
                updates.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "url": url,
                        "translation_path": translation_path,
                        "kind": "pdf_changed",
                        "fingerprint": fingerprint,
                        "previous": prev,
                        "current": entry,
                    }
                )
                results.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "status": "UPDATED",
                        "detail": f"{str(prev.get('sha256', ''))[:12]} -> {digest[:12]}",
                    }
                )
            else:
                results.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "status": "UNCHANGED",
                        "detail": f"sha256:{digest[:12]}",
                    }
                )

        elif src_type == "cio_library_html":
            keywords = src.get("keywords", ["cato", "devsecops"])
            links = extract_library_links(resp.body, resp.final_url or url, keywords)
            if len(links) < 3:
                reason = f"Only {len(links)} matched links found in HTML (possible WAF/bot challenge)"
                errors.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "url": url,
                        "reason": reason,
                    }
                )
                results.append({"id": src_id, "tier": tier, "title": title, "status": "ERROR", "detail": reason})
                continue

            canonical = json.dumps(links, ensure_ascii=False, sort_keys=True).encode("utf-8")
            links_hash = sha256_bytes(canonical)
            entry = {
                "type": "cio_library_html",
                "url": url,
                "final_url": resp.final_url,
                "sha256": links_hash,
                "link_count": len(links),
                "links": links,
                "checked_at": timestamp,
            }

            prev = old_entries.get(src_id)
            if update_baseline or not baseline_initialized or prev is None:
                new_entries[src_id] = entry
                results.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "status": "INITIALIZED",
                        "detail": f"{len(links)} links (sha256:{links_hash[:12]})",
                    }
                )
            elif prev.get("sha256") != links_hash:
                prev_map = {(l["text"], l["url"]) for l in prev.get("links", [])}
                curr_map = {(l["text"], l["url"]) for l in links}
                added = sorted(
                    [{"text": t, "url": u} for (t, u) in (curr_map - prev_map)],
                    key=lambda x: (x["url"].lower(), x["text"].lower()),
                )
                removed = sorted(
                    [{"text": t, "url": u} for (t, u) in (prev_map - curr_map)],
                    key=lambda x: (x["url"].lower(), x["text"].lower()),
                )
                fingerprint = f"{src_id}:{links_hash[:16]}"
                updates.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "url": url,
                        "translation_path": translation_path,
                        "kind": "library_changed",
                        "fingerprint": fingerprint,
                        "previous": {"sha256": prev.get("sha256"), "link_count": prev.get("link_count")},
                        "current": {"sha256": links_hash, "link_count": len(links)},
                        "added_links": added,
                        "removed_links": removed,
                    }
                )
                results.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "status": "UPDATED",
                        "detail": f"+{len(added)} / -{len(removed)} links",
                    }
                )
            else:
                results.append(
                    {
                        "id": src_id,
                        "tier": tier,
                        "title": title,
                        "status": "UNCHANGED",
                        "detail": f"{len(links)} links (sha256:{links_hash[:12]})",
                    }
                )
        else:
            errors.append(
                {
                    "id": src_id,
                    "tier": tier,
                    "title": title,
                    "url": url,
                    "reason": f"Unsupported source type: {src_type}",
                }
            )
            results.append({"id": src_id, "tier": tier, "title": title, "status": "ERROR", "detail": "Unsupported type"})

    new_baseline = {
        "schema_version": 1,
        "initialized": bool(new_entries) and (baseline_initialized or update_baseline or not baseline_initialized),
        "updated_at": timestamp if (update_baseline or not baseline_initialized) else baseline.get("updated_at"),
        "entries": new_entries,
    }
    if not new_entries:
        new_baseline["initialized"] = False

    return {
        "checked_at": timestamp,
        "baseline_was_initialized": baseline_initialized,
        "update_baseline": update_baseline,
        "updates": updates,
        "warnings": warnings,
        "errors": errors,
        "results": results,
        "new_baseline": new_baseline,
    }


def format_update_issue(item: dict[str, Any], checked_at: str) -> tuple[str, str, str]:
    """Return (title, body, label) for a detected update or warning."""
    fp = item["fingerprint"]
    marker = f"<!-- watch-fingerprint: {fp} -->"
    translation_info = (
        f"`{item['translation_path']}`" if item.get("translation_path") else "未翻訳（ガイド一覧参照対象）"
    )

    if item["kind"] == "pdf_changed":
        prev = item["previous"]
        curr = item["current"]
        title = f"[公式文書更新] [{item['tier']}] {item['title']}"
        body = "\n".join(
            [
                marker,
                "## 米国公式 PDF の更新を検知しました",
                "",
                f"- **検知日時 (UTC)**: `{checked_at}`",
                f"- **対象区分**: `{item['tier']}` (`{item['id']}`)",
                f"- **文書名**: {item['title']}",
                f"- **公式 URL**: {item['url']}",
                f"- **リポジトリ内対応ファイル**: {translation_info}",
                "",
                "### 変更メタデータ比較",
                "",
                "| 項目 | ベースライン（旧） | 最新（新） |",
                "| :--- | :--- | :--- |",
                f"| SHA-256 | `{prev.get('sha256')}` | `{curr.get('sha256')}` |",
                f"| サイズ (bytes) | `{prev.get('content_length')}` | `{curr.get('content_length')}` |",
                f"| Last-Modified | `{prev.get('last_modified')}` | `{curr.get('last_modified')}` |",
                f"| ETag | `{prev.get('etag')}` | `{curr.get('etag')}` |",
                "",
                "### 対応チェックリスト",
                "- [ ] 最新 PDF の変更箇所（改訂履歴・要件・評価基準等）を確認する",
                "- [ ] 必要に応じて日本語訳・ガイド（`docs/`）を更新する",
                "- [ ] 反映後、GitHub Actions `Watch DoD cATO Official Documents` を `update_baseline=true` で手動実行し、`watch/baseline.json` を最新化する",
            ]
        )
        return title, body, "upstream-update"

    if item["kind"] == "library_changed":
        added_lines = [f"- [{l['text'] or l['url']}]({l['url']})" for l in item.get("added_links", [])] or ["- （なし）"]
        removed_lines = [f"- [{l['text'] or l['url']}]({l['url']})" for l in item.get("removed_links", [])] or ["- （なし）"]
        title = f"[CIO Library 更新] {item['title']}"
        body = "\n".join(
            [
                marker,
                "## DoD/DoW CIO Library ページのリンク一覧に変更を検知しました",
                "",
                f"- **検知日時 (UTC)**: `{checked_at}`",
                f"- **監視ページ**: {item['url']}",
                f"- **リンク件数**: `{item['previous'].get('link_count')}` → `{item['current'].get('link_count')}`",
                "",
                "### 追加されたリンク",
                *added_lines,
                "",
                "### 削除または URL 変更されたリンク",
                *removed_lines,
                "",
                "### 対応チェックリスト",
                "- [ ] 新規公開または改訂された公式文書の内容を確認する",
                "- [ ] 必要に応じて `watch/sources.json` および `docs/overview_guide.md` を更新する",
                "- [ ] 確認後、GitHub Actions `Watch DoD cATO Official Documents` を `update_baseline=true` で手動実行し、ベースラインを更新する",
            ]
        )
        return title, body, "upstream-update"

    # url_not_found warning
    title = f"[URL 要確認 (HTTP {item['status_code']})] [{item['tier']}] {item['title']}"
    body = "\n".join(
        [
            marker,
            f"## 監視対象 URL が HTTP {item['status_code']} を返しました",
            "",
            f"- **検知日時 (UTC)**: `{checked_at}`",
            f"- **対象区分**: `{item['tier']}` (`{item['id']}`)",
            f"- **文書名**: {item['title']}",
            f"- **URL**: {item['url']}",
            "",
            "米国防総省側でファイル名変更（新バージョン移行）や URL 移動が行われた可能性があります。",
            "",
            "### 対応チェックリスト",
            "- [ ] [DoD/DoW CIO Library](https://dodcio.defense.gov/library/) 等で最新 URL を確認する",
            "- [ ] 必要であれば `watch/sources.json` とドキュメント内リンクを更新する",
        ]
    )
    return title, body, "watcher-warning"


def ensure_label(repo: str, name: str, color: str, description: str) -> None:
    subprocess.run(
        [
            "gh",
            "label",
            "create",
            name,
            "-R",
            repo,
            "--color",
            color,
            "--description",
            description,
            "--force",
        ],
        check=False,
        capture_output=True,
        text=True,
    )


def list_open_issue_bodies(repo: str) -> list[str]:
    proc = subprocess.run(
        [
            "gh",
            "issue",
            "list",
            "-R",
            repo,
            "--state",
            "open",
            "--limit",
            "100",
            "--json",
            "body",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    data = json.loads(proc.stdout or "[]")
    return [item.get("body") or "" for item in data]


def create_github_issues(report: dict[str, Any], repo: str) -> list[str]:
    """Create deduplicated GitHub Issues for detected updates and 404 warnings."""
    events = list(report["updates"]) + list(report["warnings"])
    if not events:
        return []

    ensure_label(repo, "upstream-update", "1d76db", "U.S. DoD/DoW official document update detected")
    ensure_label(repo, "watcher-warning", "d93f0b", "Tracked official URL returned 404/410")

    existing_bodies = list_open_issue_bodies(repo)
    created_urls: list[str] = []

    for item in events:
        title, body, label = format_update_issue(item, report["checked_at"])
        marker = f"<!-- watch-fingerprint: {item['fingerprint']} -->"
        if any(marker in existing for existing in existing_bodies):
            print(f"[SKIP] Open issue already exists for {item['fingerprint']}")
            continue

        proc = subprocess.run(
            [
                "gh",
                "issue",
                "create",
                "-R",
                repo,
                "--title",
                title,
                "--body",
                body,
                "--label",
                label,
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        issue_url = proc.stdout.strip()
        created_urls.append(issue_url)
        existing_bodies.append(body)
        print(f"[CREATED] {issue_url}")
        time.sleep(1)

    return created_urls


def render_markdown_summary(report: dict[str, Any]) -> str:
    lines = [
        "## DoD cATO 公式ドキュメント監視レポート",
        "",
        f"- **実行日時 (UTC)**: `{report['checked_at']}`",
        f"- **更新検知**: `{len(report['updates'])}` 件",
        f"- **URL 警告 (404/410)**: `{len(report['warnings'])}` 件",
        f"- **取得エラー (WAF/一時障害等)**: `{len(report['errors'])}` 件",
        "",
        "| Tier | ID | 状態 | 詳細 |",
        "| :--- | :--- | :---: | :--- |",
    ]
    for r in report["results"]:
        lines.append(f"| {r['tier']} | `{r['id']}` | **{r['status']}** | {r['detail']} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Watch U.S. DoD cATO official documents for updates.")
    parser.add_argument("--sources", default="watch/sources.json", help="Path to sources.json")
    parser.add_argument("--baseline", default="watch/baseline.json", help="Path to baseline.json")
    parser.add_argument("--update-baseline", action="store_true", help="Write fetched hashes to baseline.json")
    parser.add_argument(
        "--bootstrap-if-uninitialized",
        action="store_true",
        help="Automatically write baseline.json if baseline is not yet initialized",
    )
    parser.add_argument("--create-issues", action="store_true", help="Create GitHub Issues via gh CLI")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""), help="owner/repo for gh CLI")
    parser.add_argument("--output-json", default="", help="Optional path to write full JSON report")
    parser.add_argument(
        "--summary-file",
        default=os.environ.get("GITHUB_STEP_SUMMARY", ""),
        help="Optional path to append Markdown summary",
    )
    args = parser.parse_args(argv)

    sources_data = json.loads(Path(args.sources).read_text(encoding="utf-8"))
    baseline_path = Path(args.baseline)
    baseline_data = (
        json.loads(baseline_path.read_text(encoding="utf-8"))
        if baseline_path.exists()
        else {"schema_version": 1, "initialized": False, "updated_at": None, "entries": {}}
    )

    should_update_baseline = args.update_baseline or (
        args.bootstrap_if_uninitialized and not baseline_data.get("initialized", False)
    )

    report = evaluate_sources(
        sources=sources_data["sources"],
        baseline=baseline_data,
        update_baseline=should_update_baseline,
    )

    if should_update_baseline and report["new_baseline"]["entries"]:
        baseline_path.write_text(
            json.dumps(report["new_baseline"], ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"[BASELINE UPDATED] Wrote {len(report['new_baseline']['entries'])} entries to {baseline_path}")

    summary_md = render_markdown_summary(report)
    print(summary_md)

    if args.summary_file:
        with open(args.summary_file, "a", encoding="utf-8") as fh:
            fh.write(summary_md)

    if args.output_json:
        Path(args.output_json).write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    if args.create_issues and not should_update_baseline:
        if not args.repo:
            print("[ERROR] --repo or GITHUB_REPOSITORY is required with --create-issues", file=sys.stderr)
            return 2
        create_github_issues(report, args.repo)

    # Do not fail workflow on transient single-URL WAF errors unless ALL sources failed
    if report["results"] and len(report["errors"]) == len(report["results"]):
        print("[ERROR] All monitored sources failed to fetch.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
