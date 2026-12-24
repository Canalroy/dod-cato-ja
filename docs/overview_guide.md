# 米国防総省（DoD）cATO 体系的理解ガイド & 参照すべき米国公式ドキュメント一覧

> [!NOTE]
> **本ドキュメントについて（AI 利用の明記・名称表記）**
> - **AI による作成・補助**：この文書は **AI または AI の補助を用いて作成しています**。非公式の整理資料であり、米国防総省（DoD / DoW）の公式見解ではありません。実務等で利用される場合は必ず各リンク先の米国公式原文（一次ソース）をご確認ください。
> - **名称表記について（2025〜2026年の変更）**：米国防総省の公式ライブラリ（`dodcio.defense.gov/library/` 等）では、2025年後半〜2026年にかけて「Department of War（DoW）」表記（例：`DoWI 8430.01`、`dowcio.war.gov`）が導入されており、従来の「DoD」表記の文書と混在しています。本ガイドでは慣例に従い主に「DoD」と表記しつつ、2025〜2026年の公式文書は原題どおり「DoW / DoWI」と記載しています。

---

## 1. cATO（Continuous Authorization to Operate）とは何か

### 1.1 背景と定義
従来の米国政府・DoDのセキュリティ認可である **ATO（Authorization to Operate）** は、NIST RMF（Risk Management Framework：DoDI 8510.01）に基づき、**特定時点（Point-in-Time）** のスナップショットとして大量の文書審査・統制評価を行い、一定期間（例：3年）の運用許可を与える仕組みでした。しかし、アジャイル開発やCI/CDによってソフトウェアを日次・週次で更新する現代の環境では、ATO取得に数か月〜数年かかることが最大のボトルネックとなっていました。

**cATO（Continuous Authorization to Operate）** は、以下の公式定義（DoD CIO『DevSecOps Continuous Authorization Implementation Guide』2024年4月）のとおり、**「静的な文書審査」から「継続的なリスク監視・自動化された統制評価」へのパラダイムシフト**です。

> **cATO の公式定義（要旨）**
> システムを開発・保護・運用する組織が、レジリエントなサイバーセキュリティ態勢を維持する十分な成熟度を実証し、従来の定期的なリスク評価と再認可が不要となった状態。継続的監視（ISCM）、アクティブサイバー防御（ACD）、セキュアなソフトウェアサプライチェーン（SSSC）を実装し、セキュリティ態勢を損なうことなく機能を継続的にデリバリーできる状態を指す。

### 1.2 従来型 ATO との違いと前提条件

| 観点 | 従来型 ATO（Point-in-Time） | cATO（Continuous ATO） |
| :--- | :--- | :--- |
| **評価の性質** | 特定時点の文書・統制ベース評価（スナップショット） | 継続的なリスク判定・自動証跡ベース評価（ニアリアルタイム） |
| **評価対象** | 主にシステム単体の統制実装状況 | **DevSecOpsプラットフォーム（DSOP）・プロセス・人（チーム）** の3軸 |
| **有効期限** | 原則として期限あり（または大規模変更ごとに再認可） | **有効期限なし**（リアルタイムのリスク態勢が維持される限り継続） |
| **前提条件** | RMF ステップ 0〜5 を完了して新規取得 | **既に有効な従来型 ATO を保有し、RMF「Monitor」段階に入っていること**（未対処の High / Very High 所見がないこと） |
| **基準の高さ** | ベースライン準拠 | **従来型 ATO より高いセキュリティ基準（Gold Standard）**。要件逸脱時は cATO 権限のみ剥奪され、元の ATO に戻る |

> [!IMPORTANT]
> **よくある誤解の払拭**
> cATO は「ATO を省略する近道」ではありません。NIST RMF（SP 800-37 Rev.2）の **Ongoing Authorization（継続的認可）の上位互換（Superset）** であり、まずは従来型 ATO を取得して RMF の Monitor フェーズに入った上で、さらに高度な自動化・防御能力・組織成熟度を実証して認められる「特権（Privilege）」です。

---

## 2. 体系的理解のためのフレームワーク（全体構造）

DoD の cATO を体系的に理解するには、**「3つの必須コンピテンシー（2022年メモ）」** と **「3つの評価軸（2024年実装ガイド・評価基準）」** の 3×3 マトリクスで捉えるのが最も明確です。

### 2.1 3つの必須コンピテンシー（What：何を実現するか）
2022年2月の DoD CIO メモで定義された 3 本柱です。

1. **継続的監視（CONMON：Continuous Monitoring）**
   - システム境界内（継承する共通統制含む）の RMF セキュリティ統制をニアリアルタイムで自動監視。
   - ログ・スキャン・テスト結果を **システムレベルのダッシュボード** に集約し、認可責任者（AO：Authorizing Official）がリアルタイムにリスク判断できること。
   - CMRS（Continuous Monitoring & Risk Scoring）への自動報告、COOP/DRP、インシデント対応、監査ログ分析（OMB M-21-31 準拠）を含む。
2. **アクティブサイバー防御（ACD：Active Cyber Defense）**
   - 「単なる脆弱性スキャンとパッチ適用では不十分」と明記されている。
   - **認定 CSSP（Cybersecurity Service Provider：DoDI 8530.01 準拠）** との緊密な連携、JFHQ-DoDIN / USCYBERCOM との脅威インテリジェンス連携、リアルタイムの対抗措置実行能力。
   - 適格な第三者によるペネトレーションテスト / Red・Blue チーム演習 / CORA（Cyber Operations Rapid Assessment）を **90日以内および以降毎年** 実施すること。
3. **セキュアなソフトウェアサプライチェーン（SSSC）と承認済み DevSecOps リファレンスデザイン**
   - DoD CIO が承認した **DoD Enterprise DevSecOps Reference Design** に準拠した **DevSecOps プラットフォーム（DSOP）** とソフトウェアファクトリー（SWF）の採用。
   - CI/CD パイプラインへの **コントロールゲート（Control Gates）** と **ガードレール（Guardrails）** の組み込み。
   - DSOP 自体および通過する全アプリの **SBOM（SPDX / SWID / CycloneDX）自動生成・保管・CVE 照合**、ならびに **CNAPP**（SCA, SAST/DAST/IAST, CSPM, CIEM, IaC スキャン, CWPP, CDR）の統合。

### 2.2 3つの評価軸（How：何を審査されるか）とのクロスウォーク
2024年の実装ガイドおよび評価基準では、上記の 3 コンピテンシーを **「Platform（DSOP）」「Process」「People（Team）」** の 3 軸で評価します。

| 評価軸 ＼ コンピテンシー | 1. 継続的監視（CONMON） | 2. アクティブサイバー防御（ACD） | 3. SSSC & DevSecOps |
| :--- | :--- | :--- | :--- |
| **Platform（DSOP）**<br>*ツール・自動化基盤* | ライフサイクル全体で機械証跡をニアリアルタイムに生成・分析・ダッシュボード表示 | 証跡とアラートを自動生成、不正コンテナを自動終了（Kill）、CSSP センサーを統合 | 承認済み Reference Design 準拠、サプライチェーン保護・ポリシー強制・コントロールゲート・SBOM・CNAPP の自動化 |
| **Process**<br>*リスク管理・運用プロセス* | CONMON プロセスを定期的に検証・テスト、リスクガバナンス体制による許容値管理 | 継続的なアクティブサイバーテスト（PenTest/Red-Blue）、インシデント対応・フォレンジックと改善ループ | IaC/CaC による環境ドリフト防止、コントロールゲートの開閉ルール定義、DSOP 継続改善 |
| **People（Team）**<br>*人材・スキル・文化* | CONMON 自動化ツールとソフトウェアファクトリーからのアラート対応訓練を実施 | アクティブ防御の成果物と防御手法を理解、CSSP が DevSecOps チームに統合 | 役割別 DevSecOps・cATO 訓練（DoDM 8140.03 資格含む）、職務分離・最小権限、机上演習（TTX）、内部脅威対策 |

---

## 3. アーキテクチャと2つの公式ユースケース

2024年の『cATO Evaluation Criteria』および『Implementation Guide』では、cATO の対象となるソフトウェアファクトリー（SWF）の境界構造を **2つのユースケース** に明確に分類しています。

```mermaid
flowchart LR
    subgraph UC1["Use Case 1: 単一認可境界（例: Platform One Party Bus）"]
        direction TB
        DSOP1["DSOP / CI-CDパイプライン<br>開発・テスト・ステージング"] -->|"自動ゲート通過"| PROD1["本番環境（SWF境界内）"]
        PROD1 -->|"リアルタイム監視・フィードバック"| DSOP1
    end

    subgraph UC2["Use Case 2: 複数認可境界（例: 海軍 Forge → 艦艇システム）"]
        direction TB
        subgraph SWF2["SWF 認可境界（cATO対象）"]
            DSOP2["DSOP / CI-CDパイプライン"]
        end
        subgraph TARGET2["別系統の本番認可境界（固有ATO）"]
            PROD2["武器システム / 組込環境 / 高機密環境"]
        end
        DSOP2 -->|"MOU / ISA に基づく受け渡し"| PROD2
        PROD2 -->|"運用テレメトリ・インシデントFB"| DSOP2
    end
```

- **Use Case 1（SWF 境界内に本番環境を含む）**：
  最も標準的な形態。DSOP と本番環境が単一の認可境界内にあり、プラットフォームチーム・アプリチーム・AO 評価チーム・ミッションセキュリティチームから成る **Cybersecurity Risk Governance Group** が一体的にリスク許容値（Risk Tolerance）を管理します（代表例：米空軍 Platform One の Party Bus）。
- **Use Case 2（SWF 境界外の本番環境にデプロイする）**：
  艦艇・航空機などの組込システムや、開発環境より高い機密区分（例：IL6 / Secret 等）の本番環境にデプロイする形態。SWF 側と本番側の間で **MOU（覚書）** および **ISA（相互接続セキュリティ協定）** を締結し、本番側 AO と合意したリスク許容値をパイプラインのゲートに実装するとともに、本番環境からの監視フィードバックループを構築します（代表例：米海軍の Forge Software Factory）。

---

## 4. cATO 評価プロセスと必須メトリクス

### 4.1 評価・認可・維持の 8 ステップ（RMF との対応）

```mermaid
flowchart LR
    subgraph PREP["RMF: Prepare"]
        S1["1. 評価チーム特定<br>(DSOP/Process/People知識)"] --> S2["2. 評価計画策定<br>(重み付け・基準合意)"]
    end
    subgraph ASSESS["RMF: Assess"]
        S3["3. DSOP 評価"] --> S4["4. チーム評価<br>(インタビュー・訓練実績)"]
        S4 --> S5["5. プロセス評価<br>(ゲート実演・証跡確認)"]
        S5 --> S6["6. 認可勧告作成<br>(スコア集計・条件整理)"]
    end
    subgraph AUTH["RMF: Authorize"]
        S7["7. cATO 認可<br>(AO + Component CISO → DoD CISO)"]
    end
    subgraph MON["RMF: Monitor"]
        S8["8. 継続的リスク監視<br>(閾値超過時はレビュー/剥奪判断)"]
    end
    S2 --> S3
    S6 --> S7
    S7 --> S8
```

### 4.2 実装ガイドが定める継続的認可メトリクス（Continuous Authorization Metrics）
2024年4月の実装ガイドでは、単なるチェックリストではなく、セキュリティ態勢が「継続的に改善しているか」を定量把握するため、以下の 5 群のメトリクス監視が重視されています。

1. **脆弱性パッチ平均適用時間（Mean Time to Patch Vulnerabilities）**：DSOP やアプリで脆弱性（特に High / Moderate）が検出されてから本番デプロイ完了までの平均時間。
2. **トレンドメトリクス（Trend Metrics）**：スプリントごとのコントロールゲート / ガードレールの PASS / FAIL 比率の推移。
3. **テストメトリクス（Test Metrics）**：テストカバレッジ、機能テスト合格率、深刻度別検出数、脅威アクション軽減率、リスク許容値に対する所見状況、統制準拠率。
4. **セキュリティ態勢ダッシュボードメトリクス**：各ステージにおけるリスク許容値・統制準拠状況・統制有効性の可視化。
5. **コンテナメトリクス（Container Metrics）**：コンテナの経過日数（Age）、使用回数、未解決セキュリティ課題に基づく残留リスク。

---

## 5. 見るべき米国公式ドキュメント一覧（体系的リーディングガイド）

読むべき順番（Tier 1 → Tier 4）に整理しています。まず **Tier 1 の 3 文書** を通読すれば cATO の骨格と審査要件の全体像が掴め、次に **Tier 2** で技術設計へ落とし込み、**Tier 3〜4** で上位規程と 2025〜2026 年の最新動向を補完する構成です。

### 【Tier 1】最優先・必読のコア 3 文書（cATO の定義・実装・審査基準）

| # | ドキュメント名 | 発行元 / 時期 | 役割・読むべきポイント | 公式リンク |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Memo: Continuous Authorization To Operate (cATO)** | DoD CIO / SISO<br>2022年2月3日 | **cATO の起点となった公式メモ（全3頁）**。3つのコンピテンシー（CONMON / ACD / SSSC）、有効期限なし、剥奪ルール、DoD CISO 承認プロセスを簡潔に規定。最初に読むべき文書。 | [PDF](https://media.defense.gov/2022/Feb/03/2002932852/-1/-1/0/CONTINUOUS-AUTHORIZATION-TO-OPERATE.PDF) |
| **2** | **DevSecOps Continuous Authorization Implementation Guide (v1.0)** | DoD CIO<br>2024年3月（4月公開） | **実装担当者向けの公式実装ガイド（全22頁）**。DSOP / Process / People の主要プラクティス、リスクガバナンス体制、5群の継続的認可メトリクス、実践的アドバイス（カルチャー変革含む）、Appendix B の要件一覧（Table 2）を網羅。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/DoDCIO-ContinuousAuthorizationImplementationGuide.pdf) |
| **3** | **Continuous Authorization to Operate (cATO) Evaluation Criteria – DevSecOps Use Case** | DoD CIO<br>2024年5月29日 | **cATO 申請パッケージの具体的な審査基準書（全19頁）**。Use Case 1/2 の境界定義、評価8ステップ、**Appendix D（提出必須成果物と詳細チェック項目：太字表記）** が最も実務的。CNAPP・SBOM・CSSP・90日以内PenTest・TTX 等の具体要件が明記。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/cATO-EvaluationCriteria.pdf) |

---

### 【Tier 2】DevSecOps 基盤・リファレンスデザイン文書群（技術実装の詳細）

cATO の要件である「承認済み DevSecOps リファレンスデザイン」と「Activities & Tools マッピング」の根拠となる文書群です。

| # | ドキュメント名 | 発行元 / 時期 | 役割・読むべきポイント | 公式リンク |
| :---: | :--- | :--- | :--- | :--- |
| **4** | **DoD Enterprise DevSecOps Fundamentals (v2.5)** | DoD CIO<br>2024年10月 | DoD の DevSecOps 基礎概念・10フェーズのインフィニティループ・SWF / DSOP / CI/CD / IaC の標準用語と構成要素を定義。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Fundamentals%20v2.5.pdf) |
| **5** | **DevSecOps Fundamentals Guidebook: Activities & Tools** | DoD CIO<br>2023年〜 | 各フェーズで **Required（必須）／Preferred（推奨）** となる活動とツールの一覧。cATO 審査（Evaluation Criteria §3.1）では、本ガイドブックへのマッピング表と POA&M の提出が求められる。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/DevSecOpsTools-ActivitiesGuidebook.pdf) |
| **6** | **DoD Enterprise DevSecOps Reference Designs**<br>・CNCF Kubernetes<br>・CNCF Multi-Cluster Kubernetes<br>・AWS Managed Services / Cloud IaC+GitHub+Azure | DoD CIO<br>2021〜2022年（継続改訂） | cATO 取得の要件となる承認済み技術リファレンス設計。Kubernetes、コントロールゲート、コンテナセキュリティ（Sidecar / Service Mesh）、プロベナンス管理等の具体設計。 | [CNCF K8s](https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Reference%20Design%20-%20CNCF%20Kubernetes%20w-DD1910_cleared_20211022.pdf)<br>[Multi-Cluster K8s](https://dodcio.defense.gov/Portals/0/Documents/Library/DoDReferenceDesign-CNCFMulti-ClusterKubernetes.pdf)<br>[AWS Managed](https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Reference%20Design%20-%20AWS%20Managed%20Services_DoD-CIO_20211019.pdf) |
| **7** | **The State of DevSecOps Report** | DoD CIO<br>2025年3月 | DoD 全体での DevSecOps・cATO 導入の実態、人材育成、組織文化の障壁、成功事例（陸軍 Pathfinder 等）をまとめた最新実態レポート。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/DevSecOpsStateOf.pdf) |

---

### 【Tier 3】上位規程・クラウド・調達・NIST 基礎文書（制度的裏付け）

| # | ドキュメント名 | 発行元 / 時期 | 役割・読むべきポイント | 公式リンク |
| :---: | :--- | :--- | :--- | :--- |
| **8** | **DoDI 8510.01: Risk Management Framework (RMF) for DoD Systems** | DoD CIO<br>2022年7月 | DoD における RMF・ATO・Ongoing Authorization の法的・規程上の根拠文書。cATO は本規程の枠組み上で運用される。 | [PDF](https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/851001p.pdf) |
| **9** | **Software Acquisition Pathway (SWP) Integration with RMF** | DoD CIO<br>2023年8月 | アダプティブ調達フレームワーク（AAF）のソフトウェア調達経路（SWP）において、RMF と DevSecOps / cATO / SBOM をどう統合するかを示すガイド。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/SWAPathwayIntegration-RMF.PDF) |
| **10** | **DoD Cloud Security Playbook (Overview / Vol.1 / Vol.2)** | DoD/DoW CIO<br>2024年12月〜2025年2月 | クラウド環境でのセキュリティ設計・統制継承・cATO 活用ソフトウェアファクトリーの利用指針を整理。 | [Vol.1](https://dodcio.defense.gov/Portals/0/Documents/Library/CloudSecurityPlaybookVol1.pdf) / [Vol.2](https://dodcio.defense.gov/Portals/0/Documents/Library/CloudSecurityPlaybookVol2.pdf) |
| **11** | **Software Modernization Implementation Plan Summary (FY25-26)** | DoD CIO<br>2025年4月 | ソフトウェア近代化戦略の FY25-26 実行計画。ソフトウェア専門人材（Software Cadre / DCWF）やエンタープライズ DevSecOps 推進計画を記載。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/SW-Mod-I-Plan25-26.pdf) |
| **12** | **NIST 基礎規格群** | NIST | cATO の技術・制度的ベースライン：<br>・**SP 800-37 Rev.2**（RMF / Ongoing Authorization）<br>・**SP 800-53 Rev.5**（セキュリティ統制）<br>・**SP 800-137**（情報セキュリティ継続的監視：ISCM）<br>・**SP 800-161 Rev.1**（C-SCRM：サプライチェーンリスク管理）<br>・**SP 800-218**（SSDF：セキュアソフトウェア開発フレームワーク） | [NIST CSRC](https://csrc.nist.gov/publications/sp) |

---

### 【Tier 4】2025〜2026年の最新動向（SWFT・DoWI 8430.01・各軍の動向）

2025年以降、DoD（DoW）は「個別プログラムごとに cATO を自前構築する難しさ（12〜18か月かかる問題）」を打破するため、**自動化・AI 活用・機械可読 SBOM・相互承認（Reciprocity）を徹底する方向へ大きく舵を切っています**。cATO の「現在地」を理解する上で以下の最新文書が重要です。

| # | ドキュメント名 | 発行元 / 時期 | 役割・最新トレンドのポイント | 公式リンク |
| :---: | :--- | :--- | :--- | :--- |
| **13** | **Memo: Accelerating Secure Software（SWFT イニシアチブ発足メモ）** | DoD CIO<br>2025年4月/5月 | **Software Fast Track（SWFT）** を創設。従来の遅い紙ベース RMF/ATO を刷新し、①明確なサイバー/SCRM要件、②厳格な検証プロセス（第三者評価・機械可読 SBOM）、③安全な情報共有、④政府主導の迅速なリスク判定と相互承認を推進。 | [PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/Memo-AcceleratingSecureSoftware.pdf) |
| **14** | **Software Fast Track (SWFT) RFI Combined Summary** | DoW CIO<br>2025年12月 | 民間企業420件の RFI 回答を統合分析した報告書。SWFT におけるツール、第三者評価手法、自動化・AI 活用、標準化された機械可読 SBOM・証跡データモデルの方向性を明示。 | [PDF](https://dowcio.war.gov/Portals/0/Documents/Library/SWFT-RFI-Combined-Summary.pdf) |
| **15** | **DoWI 8430.01: Accelerated Mission Software** | DoW<br>2026年9月8日 | **2026年発効の最新規程**。継続的 DevSecOps・テスト・cATO フレームワーク、MOSA（モジュラーオープンシステム）、機械可読なソフトウェア構成証跡（SBOM 等）を制度化。さらに **AI 生成コードを未検証入力として扱い、安全性・セキュリティ重要変更には人間レビュー（Human-in-the-Loop）を必須化**。 | [PDF](https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/843001p.pdf) |
| **16** | **公式ポータル・各軍の実践事例** | DoD/DoW CIO・各軍 | ・**DoW CIO Library（全公開文書ポータル）**：常に最新版を確認する一次ソース。<br>・**RMF Knowledge Service**（`https://rmfks.osd.mil` ※米軍 CAC 認証が必要）：cATO 承認メモのテンプレートや最新の詳細運用ガイドが置かれる権威あるリポジトリ。<br>・**米空軍**：Platform One（Party Bus / Iron Bank / Certificate to Field [CtF]）による cATO 実践の先駆モデル。<br>・**米陸軍**：Army Directive 2024-02 および **Army Directive 2026-19**（2026年7月）による DSOP/パイプライン認定と cATO 推進、Project Gatekeeper。<br>・**米海軍**：Forge Software Factory（Use Case 2 の代表例）。 | [DoW CIO Library](https://dodcio.defense.gov/library/)<br>[Army CIO](https://www.army.mil/cio) |

---

## 6. 目的別のおすすめ学習・調査ルート

1. **まず全体像と本質を短時間で掴みたい場合（所要：1〜2時間）**
   - `1. cATO Memo (2022)` → `2. Implementation Guide (2024)` の順に読む。
2. **自社システムや日本の防衛・政府向け DevSecOps 基盤への適用要件を洗い出したい場合**
   - `3. Evaluation Criteria (2024)` の **Appendix D** をチェックリスト化し、`5. Activities & Tools Guidebook` と `6. Reference Design (CNCF Kubernetes 等)` にマッピングする。
3. **2026年時点の最新政策トレンド（AI 活用・SBOM・SWFT・相互承認）を押さえたい場合**
   - `13. Memo: Accelerating Secure Software (2025)` → `14. SWFT RFI Combined Summary (2025)` → `15. DoWI 8430.01 (2026)` を確認する。
