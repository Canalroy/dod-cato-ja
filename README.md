# DoD cATO（Continuous Authorization to Operate）日本語ガイド＆公式文書非公式訳

米国防総省（DoD / DoW：Department of Defense / Department of War）が一般公開している **cATO（Continuous Authorization to Operate：継続的運用認可）** 関連の公式ドキュメントについて、体系的な解説ガイド・中核 3 文書の日本語訳（専門用語の公式参照脚注付き）・米国公式ドキュメントの自動更新監視ワークフローをまとめたリポジトリです。

> [!WARNING]
> **免責事項・AI 利用の明記（Disclaimer）**
> - **AI による作成・補助について**：本リポジトリ内の解説ガイド・日本語訳・脚注・スクリプト等のドキュメントは、**AI または AI の補助を用いて作成・翻訳しています**。
> - 本リポジトリに含まれる日本語訳および解説は **非公式の翻訳・整理資料** であり、米国防総省（DoD / DoW）または米国政府による承認・推奨・公式見解を示すものではありません。
> - 翻訳の正確性には細心の注意を払っていますが、実務・契約・審査等で利用される場合は必ず各ドキュメント冒頭に記載された **米国公式原文 PDF（一次ソース）** をご確認ください。
> - 本リポジトリでは米国公式 PDF バイナリの再配布は行わず、Markdown 形式の非公式日本語訳および公式 URL への参照のみを掲載しています。
> - 原典である米国連邦政府の公開文書（UNCLASSIFIED / Cleared for Open Publication / Distribution Statement A）は米国著作権法（17 U.S.C. § 105）に基づき米国内においてパブリックドメインとされますが、国際法上の扱い・外部請負者著作物の可能性等にはご留意ください。

---

## ドキュメント構成

### 体系的理解ガイド
- [**DoD cATO 体系的理解ガイド & 参照すべき米国公式ドキュメント一覧**](docs/overview_guide.md)
  - 従来型 ATO との違い、3 つのコンピテンシー × 3 つの評価軸クロスウォーク、2 つのユースケース、評価 8 ステップ、メトリクス、2025〜2026 年の最新動向（SWFT / DoWI 8430.01）、Tier 1〜4 公式文書一覧を整理。

### コア 3 文書（Tier 1）の日本語訳（専門用語脚注付き）
| # | 日本語訳ファイル | 原題 | 公開日 | 原文 |
| :---: | :--- | :--- | :--- | :--- |
| 1 | [01_cato_memo_2022_ja.md](docs/translations/01_cato_memo_2022_ja.md) | *Continuous Authorization To Operate (cATO) Memo* | 2022-02-03 | [PDF](https://media.defense.gov/2022/Feb/03/2002932852/-1/-1/0/CONTINUOUS-AUTHORIZATION-TO-OPERATE.PDF) |
| 2 | [02_cato_implementation_guide_2024_ja.md](docs/translations/02_cato_implementation_guide_2024_ja.md) | *DevSecOps Continuous Authorization Implementation Guide (v1.0)* | 2024-04-11 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/DoDCIO-ContinuousAuthorizationImplementationGuide.pdf) |
| 3 | [03_cato_evaluation_criteria_2024_ja.md](docs/translations/03_cato_evaluation_criteria_2024_ja.md) | *Continuous Authorization to Operate (cATO) Evaluation Criteria – DevSecOps Use Case* | 2024-05-29 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/cATO-EvaluationCriteria.pdf) |

---

## 米国公式ドキュメント自動更新監視（GitHub Actions）

本リポジトリは、米国側の公式ドキュメント（Tier 1〜4 の主要 PDF 16 本＋DoD/DoW CIO Library ポータル）の変更を自動検知し、**GitHub Issue を自動起票して通知する仕組み**を備えています。

### 監視の仕組み
- **ワークフロー**：[`.github/workflows/watch-dod-cato-updates.yml`](.github/workflows/watch-dod-cato-updates.yml)
- **実行スケジュール**：**毎週月曜 09:00 JST（`0 0 * * 1` UTC）** ＋ GitHub Actions 画面からの手動実行（`workflow_dispatch`）
- **2 段構えの差分検知**：
  1. **PDF 直接監視（SHA-256）**：[`watch/sources.json`](watch/sources.json) に定義された Tier 1〜4 の全 16 PDF を取得し、PDF ヘッダー（`%PDF-`）を検証した上で SHA-256 ハッシュおよび HTTP メタデータ（`Last-Modified` / `ETag` / `Content-Length`）を [`watch/baseline.json`](watch/baseline.json) と比較します。
  2. **DoD/DoW CIO Library ページ監視**：`https://dodcio.defense.gov/library/` の `Continuous Authority to Operate` および `Modern Software Practices` 等に関連するリンク一覧を抽出し、**別ファイル名・別 URL で新バージョンや新メモが公開された場合も検知**します。
- **重複 Issue 防止**：変更ごとに一意のフィンガープリント（`<!-- watch-fingerprint: ... -->`）を Issue 本文に埋め込み、同一変更に対する Open Issue が既にある場合は重複起票しません。
- **WAF / 一時障害耐性**：HTTP 403 / 5xx / タイムアウトや WAF の HTML チャレンジ画面を返された場合は「文書更新」と誤検知せず警告として記録します。URL が `404 Not Found` になった場合は URL 変更・削除の可能性があるため `watcher-warning` ラベルで通知します。

> [!IMPORTANT]
> **GitHub-hosted ランナー（`ubuntu-latest`）利用時の制約事項**
> 米国防総省の WEB.mil（`dodcio.defense.gov` / `media.defense.gov` / `dowcio.war.gov` / `esd.whs.mil`）は、GitHub-hosted ランナーのクラウド IP 帯（Azure）からの自動リクエストに対して `HTTP 403` を返します（実測確認済み）。そのため、初期状態では定期 `schedule` トリガーをコメントアウトしています。
>
> 自動監視を稼働させる場合は、以下のいずれかの方式をご利用ください。
> 1. **Self-Hosted Runner を利用する**：自宅 PC・社内サーバー等に GitHub Actions Self-Hosted Runner を登録し、リポジトリ変数 `WATCHER_RUNNER=self-hosted` を設定した上でワークフロー内の `schedule` を有効化する。
> 2. **ローカル環境／定期ジョブから実行する**：通常回線から `python3 scripts/check_updates.py --sources watch/sources.json --baseline watch/baseline.json --create-issues --repo Canalroy/dod-cato-ja` を定期実行する（初回は `--update-baseline` を付与）。
> 3. **AI エージェントのスケジュール実行（Antigravity `/schedule` 等）を利用する**：定期的に公式公開ライブラリ・検索結果を確認し、更新検知時に本リポジトリへ自動で Issue 起票する。

### 運用フロー（更新通知が来たら）
1. リポジトリを **Watch** しておくと、`upstream-update` ラベル付き Issue が起票された際に GitHub 通知／メールが届きます。
2. Issue に記載された更新対象 PDF／新規リンクを確認し、必要に応じて日本語訳やガイドを更新します。
3. 翻訳更新が完了したら、Self-Hosted Runner またはローカル環境で `--update-baseline`（ワークフローの `update_baseline = true`）を実行し、`watch/baseline.json` を最新化します。

---

## ローカルでのテスト・実行方法

```bash
# 単体テストの実行
python3 -m unittest discover -s tests -v

# 更新チェックのドライラン（ネットワーク接続環境）
python3 scripts/check_updates.py \
  --sources watch/sources.json \
  --baseline watch/baseline.json \
  --output-json /tmp/watch_report.json
```

---

## ライセンス

- 本リポジトリ内のスクリプト・ワークフローおよび独自解説文は [MIT License](LICENSE) の下で提供されます。
- 翻訳元の米国防総省公式文書は米国連邦政府の公開著作物であり、各文書の出典・公開条件は原文 PDF に準拠します。
