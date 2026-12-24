import json
import unittest
from pathlib import Path
from unittest import mock

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_updates  # noqa: E402


SAMPLE_PDF_V1 = b"%PDF-1.7\n1 0 obj\n<< /Title (cATO v1) >>\nendobj\n%%EOF\n"
SAMPLE_PDF_V2 = b"%PDF-1.7\n1 0 obj\n<< /Title (cATO v2 Updated) >>\nendobj\n%%EOF\n"
WAF_HTML = b"<html><head><title>Access Denied</title></head><body>Akamai Edge</body></html>"

SAMPLE_LIBRARY_V1 = b"""
<html><body>
  <a href="/Portals/0/Documents/Library/cATO-EvaluationCriteria.pdf?ver=abc">cATO Evaluation Criteria</a>
  <a href="/Portals/0/Documents/Library/DoDCIO-ContinuousAuthorizationImplementationGuide.pdf">DevSecOps Continuous Authorization Implementation Guide</a>
  <a href="/Portals/0/Documents/Library/Memo-AcceleratingSecureSoftware.pdf">Memo: Accelerating Secure Software</a>
  <a href="/unrelated/intern.pdf">EMSEPP Student Intern Program</a>
</body></html>
"""

SAMPLE_LIBRARY_V2 = b"""
<html><body>
  <a href="/Portals/0/Documents/Library/cATO-EvaluationCriteria.pdf?ver=xyz">cATO Evaluation Criteria</a>
  <a href="/Portals/0/Documents/Library/DoDCIO-ContinuousAuthorizationImplementationGuide.pdf">DevSecOps Continuous Authorization Implementation Guide</a>
  <a href="/Portals/0/Documents/Library/Memo-AcceleratingSecureSoftware.pdf">Memo: Accelerating Secure Software</a>
  <a href="/Portals/0/Documents/Library/cATO-Implementation-Guide-v2.pdf">DevSecOps cATO Implementation Guide v2.0</a>
</body></html>
"""


class TestCheckUpdates(unittest.TestCase):
    def setUp(self) -> None:
        self.sources = [
            {
                "id": "cato-impl-guide",
                "tier": "Tier 1",
                "title": "DevSecOps cATO Implementation Guide",
                "type": "pdf",
                "url": "https://dodcio.defense.gov/Portals/0/Documents/Library/DoDCIO-ContinuousAuthorizationImplementationGuide.pdf",
                "translation_path": "docs/translations/02_cato_implementation_guide_2024_ja.md",
            },
            {
                "id": "dod-cio-library",
                "tier": "Portal",
                "title": "DoD CIO Library",
                "type": "cio_library_html",
                "url": "https://dodcio.defense.gov/library/",
                "translation_path": "docs/overview_guide.md",
                "keywords": ["cato", "continuous authorization", "devsecops", "accelerating secure software"],
            },
        ]

    def test_bootstrap_and_detect_unchanged(self) -> None:
        def fetcher(url: str) -> check_updates.FetchResult:
            if url.endswith(".pdf"):
                return check_updates.FetchResult(200, {"etag": '"v1"'}, SAMPLE_PDF_V1, url)
            return check_updates.FetchResult(200, {}, SAMPLE_LIBRARY_V1, url)

        empty_baseline = {"schema_version": 1, "initialized": False, "updated_at": None, "entries": {}}
        init_report = check_updates.evaluate_sources(
            self.sources, empty_baseline, fetcher=fetcher, update_baseline=True, now_iso="2026-12-24T00:00:00Z"
        )
        self.assertTrue(init_report["new_baseline"]["initialized"])
        self.assertEqual(len(init_report["updates"]), 0)
        self.assertEqual(len(init_report["errors"]), 0)

        # Subsequent run with identical content (even if ?ver= query parameter changes on HTML links)
        check_report = check_updates.evaluate_sources(
            self.sources,
            init_report["new_baseline"],
            fetcher=fetcher,
            update_baseline=False,
            now_iso="2026-12-31T00:00:00Z",
        )
        self.assertEqual(len(check_report["updates"]), 0)
        self.assertEqual(len(check_report["warnings"]), 0)
        self.assertEqual(len(check_report["errors"]), 0)

    def test_detect_pdf_and_library_updates(self) -> None:
        def fetcher_v1(url: str) -> check_updates.FetchResult:
            if url.endswith(".pdf"):
                return check_updates.FetchResult(200, {"etag": '"v1"', "last-modified": "Thu, 11 Apr 2024 00:00:00 GMT"}, SAMPLE_PDF_V1, url)
            return check_updates.FetchResult(200, {}, SAMPLE_LIBRARY_V1, url)

        def fetcher_v2(url: str) -> check_updates.FetchResult:
            if url.endswith(".pdf"):
                return check_updates.FetchResult(200, {"etag": '"v2"', "last-modified": "Mon, 04 Jan 2027 00:00:00 GMT"}, SAMPLE_PDF_V2, url)
            return check_updates.FetchResult(200, {}, SAMPLE_LIBRARY_V2, url)

        baseline = check_updates.evaluate_sources(
            self.sources, {"initialized": False, "entries": {}}, fetcher=fetcher_v1, update_baseline=True
        )["new_baseline"]

        report = check_updates.evaluate_sources(
            self.sources, baseline, fetcher=fetcher_v2, update_baseline=False, now_iso="2027-01-04T00:00:00Z"
        )
        self.assertEqual(len(report["updates"]), 2)

        pdf_update = next(u for u in report["updates"] if u["id"] == "cato-impl-guide")
        self.assertEqual(pdf_update["kind"], "pdf_changed")
        title, body, label = check_updates.format_update_issue(pdf_update, report["checked_at"])
        self.assertEqual(label, "upstream-update")
        self.assertIn("watch-fingerprint:", body)
        self.assertIn("02_cato_implementation_guide_2024_ja.md", body)
        self.assertIn("[Tier 1]", title)

        lib_update = next(u for u in report["updates"] if u["id"] == "dod-cio-library")
        self.assertEqual(lib_update["kind"], "library_changed")
        self.assertEqual(len(lib_update["added_links"]), 1)
        self.assertIn("cATO-Implementation-Guide-v2.pdf", lib_update["added_links"][0]["url"])
        self.assertEqual(len(lib_update["removed_links"]), 0)

    def test_waf_html_and_403_do_not_trigger_false_updates(self) -> None:
        def fetcher_v1(url: str) -> check_updates.FetchResult:
            if url.endswith(".pdf"):
                return check_updates.FetchResult(200, {}, SAMPLE_PDF_V1, url)
            return check_updates.FetchResult(200, {}, SAMPLE_LIBRARY_V1, url)

        baseline = check_updates.evaluate_sources(
            self.sources, {"initialized": False, "entries": {}}, fetcher=fetcher_v1, update_baseline=True
        )["new_baseline"]

        def fetcher_waf(url: str) -> check_updates.FetchResult:
            if url.endswith(".pdf"):
                # HTTP 200 with HTML WAF challenge instead of PDF
                return check_updates.FetchResult(200, {}, WAF_HTML, url)
            return check_updates.FetchResult(403, {}, WAF_HTML, url)

        report = check_updates.evaluate_sources(self.sources, baseline, fetcher=fetcher_waf, update_baseline=False)
        self.assertEqual(len(report["updates"]), 0)
        self.assertEqual(len(report["warnings"]), 0)
        self.assertEqual(len(report["errors"]), 2)

    def test_404_creates_warning_not_update(self) -> None:
        def fetcher_404(url: str) -> check_updates.FetchResult:
            return check_updates.FetchResult(404, {}, b"Not Found", url)

        report = check_updates.evaluate_sources(
            [self.sources[0]], {"initialized": True, "entries": {}}, fetcher=fetcher_404, update_baseline=False
        )
        self.assertEqual(len(report["updates"]), 0)
        self.assertEqual(len(report["warnings"]), 1)
        self.assertEqual(report["warnings"][0]["kind"], "url_not_found")
        _, body, label = check_updates.format_update_issue(report["warnings"][0], report["checked_at"])
        self.assertEqual(label, "watcher-warning")
        self.assertIn("HTTP 404", body)

    def test_issue_deduplication(self) -> None:
        fake_report = {
            "checked_at": "2027-01-04T00:00:00Z",
            "updates": [
                {
                    "id": "cato-impl-guide",
                    "tier": "Tier 1",
                    "title": "DevSecOps cATO Implementation Guide",
                    "url": "https://example.gov/guide.pdf",
                    "translation_path": "docs/translations/02_cato_implementation_guide_2024_ja.md",
                    "kind": "pdf_changed",
                    "fingerprint": "cato-impl-guide:abcdef1234567890",
                    "previous": {"sha256": "old"},
                    "current": {"sha256": "abcdef1234567890"},
                }
            ],
            "warnings": [],
        }

        with mock.patch.object(check_updates, "ensure_label"), mock.patch.object(
            check_updates,
            "list_open_issue_bodies",
            return_value=["<!-- watch-fingerprint: cato-impl-guide:abcdef1234567890 -->\nAlready opened"],
        ), mock.patch.object(check_updates.subprocess, "run") as mock_run:
            created = check_updates.create_github_issues(fake_report, "Canalroy/dod-cato-ja")
            self.assertEqual(created, [])
            mock_run.assert_not_called()

    def test_sources_json_is_valid(self) -> None:
        sources_path = Path(__file__).resolve().parent.parent / "watch" / "sources.json"
        data = json.loads(sources_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["sources"]), 17)
        ids = [s["id"] for s in data["sources"]]
        self.assertEqual(len(ids), len(set(ids)), "Source IDs must be unique")


if __name__ == "__main__":
    unittest.main()
