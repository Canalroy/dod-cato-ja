# 【日本語訳】継続的運用認可（cATO）評価基準書 — DevSecOps ユースケース

> [!NOTE]
> **原典情報**
> - **原題**：*Continuous Authorization to Operate (cATO) Evaluation Criteria — DevSecOps Use Case*
> - **発行元**：米国防総省 最高情報責任者室（DoD CIO）
> - **公開日**：2024年5月29日（全19頁、DISTRIBUTION STATEMENT A：一般公開承認・無制限配布）
> - **原文PDF**：[cATO-EvaluationCriteria.pdf](https://dodcio.defense.gov/Portals/0/Documents/Library/cATO-EvaluationCriteria.pdf)
> - **注記**：付録 D において、原文どおり **太字で強調された項目は cATO 申請パッケージとして提出が必須の文書または成果物（artifacts）** を示しています。専門用語・関連規程・ツール分類には脚注で解説と公式参照先を付しています。
> - **AI による作成・補助**：この文書は **AI または AI の補助を用いて作成・翻訳しています**。
> - **免責事項**：本書は非公式の日本語訳であり、米国防総省（DoD/DoW）または米国政府の公式見解・承認ではありません。正確性が必要な場合は必ず上記原文 PDF をご参照ください。

---

## エグゼクティブサマリー（Executive Summary）

競争優位を維持するため、国防総省（DoD）はセキュリティを向上させながら、より高い速度と俊敏性（アジリティ）でソフトウェアを開発・配備しなければならない。さらに DoD は、機能・サイバーセキュリティ・レジリエンス・サバイバビリティを継続的に統合・デリバリー（CI/CD）[^cicd]することにより、急速に変化する脅威へ迅速に対応する必要がある。国防総省はこれを、ソフトウェア開発における DevSecOps[^devsecops] プラクティスの採用によって実現している。DevSecOps プラクティスを用いるソフトウェアファクトリー（SWF）[^swf]は、運用中だけでなくソフトウェア開発の早期段階で脅威を軽減することができる。ソフトウェアデリバリー組織がより安全なソフトウェアをより迅速に現場へ配備できるようにするため、国防総省はシステム認可への新たなアプローチである **継続的運用認可（cATO：Continuous Authorization to Operate）** [^cato] を実装する。

cATO は、より高速に行動することを望み、必要な文化変革を受け入れる意思のあるソフトウェアデリバリー組織と協働するよう設計された、近代化された認可プロセスである。cATO は、（一部に特定時点の文書は引き続き必要であるものの）文書のみに依存した特定時点（point-in-time）の技術的セキュリティ評価アプローチから脱却し、継続的な評価・監視・リスク管理を通じた継続的リスク判定・認可の概念へと軸足を移すものである。cATO は従来の運用認可（ATO）[^ato]よりもセキュリティ基準を引き上げ、セキュリティを向上させながらソフトウェアをより迅速に現場へ配備する能力をもたらす（より厳密な定義は用語集を参照）。

cATO を有するソフトウェアファクトリーは、システム認可境界[^auth-boundary]内に定められたリスク許容度を満たすソフトウェアを継続的に開発・評価・配備することが許可される。

DevSecOps cATO は、プロセスの継続的評価、SWF チームのスキル評価、および承認済みの **DoD Enterprise DevSecOps Reference Designs** [^dso-rd] のいずれかを満たし、継続的監視（CONMON）[^conmon]、アクティブサイバー防御（ACD）[^acd]、ならびに米国国立標準技術研究所（NIST）のセキュアサプライチェーンガイダンスを実装した **DevSecOps プラットフォーム（DSOP）** [^dsop] の使用に基づく。

### 概要（Overview）
本 cATO 評価基準書は、ソフトウェアファクトリーに対する継続的認可申請を評価するためのユースケースおよびガイドラインを確立するものである（DSOP とソフトウェアファクトリーの解説については *DoD Enterprise DevSecOps Fundamentals* を参照）。

さらに本書は、ソフトウェアファクトリーが cATO 申請パッケージを作成し、審査・承認のために **DCIO(CS)** [^dciocs] へ提出するための推奨プロセスおよび必要情報を提供する。付録 A は DevSecOps（DSO）cATO の申請が適切となる 2 つのユースケースを概説する。付録 B はベースラインガイダンス、評価概要、および cATO パッケージに必要な具体情報を示す。要件の進化に伴い、本書は RMF Knowledge Service（RMF KS）[^rmf-ks] 上の「生きた文書（living document）」として維持され、更新時には関係コミュニティへ通知される点に留意されたい。

---

## 付録 A：DevSecOps cATO の一般ユースケース適用範囲（Appendix A: Scope for General Use Cases）

DevSecOps（DSO）cATO を申請するプログラムまたはソフトウェアファクトリーは、既に以下のいずれかのユースケース区分に該当している必要がある。

- **ユースケース 1（ソフトウェアファクトリー境界内：Inside the Software Factory Boundary）**
  ソフトウェアファクトリーが既に ATO を保有する DevSecOps プラットフォーム（DSOP）を使用しており、ソフトウェアはそのファクトリー内で開発され、**同一のシステム認可境界内にある本番環境** へデプロイされる（原文 Figure 1: Single Authorization Boundary）。ソフトウェアファクトリーはその本番環境を含む cATO を申請する。これは cATO を活用する SWF の主要ユースケースである。
  - **事例**：**Platform One（P1）Party Bus** [^p1] を用いて開発され、本番稼働されるソフトウェア（※情報フローには開発・テスト・セキュリティ成果物が含まれる）。
- **ユースケース 2（ソフトウェアファクトリー境界外：Outside the SWF Boundary）**
  ソフトウェアファクトリーは既に ATO を保有する DSOP を使用しているが、開発されたソフトウェアは **固有の ATO を持つ別の認可境界（例：武器システム）** へデプロイされる（原文 Figure 2: Multiple Authorization Boundaries）。ソフトウェアファクトリーは本番環境への配備を可能にするファクトリー向け cATO を申請する。これには少なくとも 2 つの認可境界が関与し、境界を越えてソフトウェアを受け渡し、その後に運用結果とフィードバックをソフトウェアファクトリーへ返却するための合意が整備されていなければならない。
  - **事例**：米海軍の **Forge Software Factory** はソフトウェアをビルドする ATO を保有し、それぞれ固有の ATO を持つ海軍艦艇へソフトウェアを配備する。

ユースケース 2 に対して cATO を発行する成果は、**覚書（MOU：Memorandum of Understanding）** [^mou-isa] および **相互接続セキュリティ協定（ISA：Interconnection Security Agreement）** [^mou-isa] を通じて、ソフトウェアファクトリーの成果物を本番環境へシームレスに引き渡すことである。

*(原文 Figure 3: Software Factory/Production Boundary — DevSecOps の継続的ライフサイクルと、ソフトウェア製品を作成する SWF 側・実行する本番環境側の境界区分を示す図。外周に RMF ステップが示されているが、ライフサイクル各フェーズと 1 対 1 で直接対応するものではない。システムが cATO を申請するには、すべての RMF ステップを完了し、RMF の「Monitor」フェーズに入っていなければならない。)*

---

## 付録 B：実装ガイダンスおよび評価基準の概要（Appendix B: Implementation Guidance and Evaluation Criteria）

DoD RMF Knowledge Service が cATO 実装ガイダンスの権威ある情報源である一方、本付録では DoD ISCM 戦略[^iscm]に基づき、cATO における SWF の評価方法および SWF 認可境界外へアプリケーションを配備するための要件の概要を示す。

### 評価手法の全体フロー（原文 Figure 4: Assessment Method Overview）

```mermaid
flowchart LR
    subgraph P["RMF: Prepare"]
        A1["1. 評価者特定<br>(スキル特定・手法訓練)"] --> A2["2. 評価計画策定<br>(重要プラクティス・基準・採点・スケジュール/予算・PMO/AO調整)"]
    end
    subgraph AS["RMF: Assess"]
        A3["3. DSOP評価"] --> A4["4. チーム評価"]
        A4 --> A5["5. プロセス評価<br>(証跡確認・インタビュー・採点・所見収集)"]
        A5 --> A6["6. cATO認可勧告作成<br>(スコア集計・制約特定・PMO/AOレビュー)"]
    end
    subgraph AU["RMF: Authorize"]
        A7["7. cATO認可<br>(CISOレビュー・CISOによる認可発行)"]
    end
    subgraph M["RMF: Monitor"]
        A8["8. リスク監視<br>(継続監視・異常時アラート・cATOレビュー→剥奪判断)"]
    end
    A2 --> A3
    A6 --> A7
    A7 --> A8
```

*(注：RMF のその他ステップ［Categorize, Select, Implement］は本 cATO レビュープロセスの外側で既に完了している。)*

cATO に求められるソフトウェアファクトリー・プラクティスは、既存の RMF ATO 評価および継続的監視の実装を土台としている。これは、cATO を申請する前にソフトウェアファクトリーが既に RMF の監視（Monitor）フェーズへ進んでおり、有効な ATO を保有していることを前提とする。cATO 評価ではさらに RMF の「Prepare」「Assess」「Authorize」フェーズを評価する。

しかし、cATO 取得の鍵は、監査計画およびインシデント対応計画の中に承認済み閾値に基づく自動トリガーを備えた堅牢な継続的監視戦略を持つことにある。自動トリガーおよび承認済み閾値は、内部脅威および外部脅威の双方をカバーすべきである。加えて、脆弱性スキャンやコンプライアンスチェックをリアルタイムのセキュリティインシデント検知・対応活動と統合する **「シフト・セキュリティ・レフト＆シールド・ライト（Shift Security Left and Shield Right）」** [^shift-left-shield-right] の概念を完全に理解・実装（または実装計画）している必要がある。これには **サイバーセキュリティサービスプロバイダー（CSSP）** [^cssp] および（設置されている場合）**セキュリティオペレーションセンター（SOC）** との緊密な統合が含まれる。環境（開発・テスト・ステージング・本番等）をクラウド上でホストする場合は、**クラウドネイティブアプリケーション保護プラットフォーム（CNAPP）** [^cnapp] の配備が必須となる。

最高情報セキュリティ責任者（CISO）[^ciso-fn1]が cATO を付与した後、継続的監視プラクティス（CSSP を含む）がリスクを監視する。問題や異常が識別された場合、CSSP は **セキュリティ統制評価者（SCA：Security Control Assessor）** [^sca] と協力して調査し、必要に応じて軽減措置を講じる。問題や異常が合意済みの閾値を超過した場合、CSSP または SCA は認可責任者（AO）[^ao]と連携して cATO のレビュー（再審査）を開始できる。その結果、CISO は cATO の剥奪（revoke）を決定する場合がある。ただし、cATO が剥奪された場合でも、元のコンポーネント認可責任者の承認を得て、コンポーネントの RMF インベントリツール上で新たなワークフローを開始することにより、**システムは元の ATO に復帰することができる**。

DevSecOps ソフトウェアファクトリー内での cATO プロセス実装承認は、**CNSSI 1253** [^cnssi1253]、**NIST SP 800-53** [^nist-800-53]、および **DoDI 8510.01** [^dodi-8510-01] に定められた RMF ガイドラインに従って付与される。承認済み cATO を取得するためには、ソフトウェアファクトリーは **未軽減の「High」または「Very High」所見が存在しない現行 ATO** を保有していなければならない。cATO 分析では、既存認可をレビューし、継続的監視戦略を精査し、アクティブサイバー防御が適切に実装されていることを確認し、DevSecOps およびサプライチェーンプロセスを評価するとともに、**NIST SP 800-161 Rev.1** [^nist-800-161] に従ったサイバーセキュリティサプライチェーンリスク管理（C-SCRM）ガイダンスに準拠していることを検証する。

---

## 付録 C：DevSecOps cATO 評価概要（Appendix C: Assessment Overview）

2022年2月3日付メモ『Continuous Authorization to Operate (cATO)』の 3 つのコンピテンシーは、(1) **継続的監視（CONMON）**、(2) **アクティブサイバー防御（ACD）**、(3) **セキュアなソフトウェアサプライチェーン（SSSC）** である。一方、本ユースケースの評価は **DevSecOps プラットフォーム（DSOP）**、**プロセス（Processes）**、**人／チーム（People/Teams）** の評価として構成されている。本節では、これら 2 組の概念を整合させる。

cATO の検討対象となるためには、環境は以下の 3 点を確保しなければならない。
1. DevSecOps プラットフォーム（DSOP）が、CONMON、ACD を可能にし、SSSC のための DevSecOps（DSO）ツール群を支える不可欠な自動化を備えていること。
2. DSOP を使用・運用・保守する人々のためのプロセスが定義されていること。
3. 人々が DSOP とそのプロセスについて訓練を受けていること。

cATO は、DSOP を含むソフトウェアファクトリーと、そのソフトウェアファクトリーによって生産されるソフトウェアに適用される。

### Figure 5：cATO メモ・コンピテンシー評価クロスウォーク

| cATO 評価軸 ＼ cATO メモ・コンピテンシー | CONMON（継続的監視） | Active Cyber Defense（アクティブサイバー防御） | SSSC & DevSecOps |
| :--- | :--- | :--- | :--- |
| **DSOP** | ライフサイクル全体で機械証跡をニアリアルタイムに生成・分析・表示する | 自動化が証跡とアラートを生成し、不正コンテナを自動終了（kill）する。CSSP が DSOP チームと統合されている | サプライチェーンを保護し、ポリシーを強制し、コントロールゲートを実現する自動化を備える |
| **Process** | CONMON プロセスが定期的に検証・テストされている | インシデント対応を含む継続的なアクティブサイバーテストを実施する | プラクティスを監視・改善するための DSOP エンジニアリングを実施する |
| **People** | チームが CONMON 自動化および SWF が生成する DSOP アラートの訓練を受けている | チームがアクティブサイバー成果物と防御アプローチを理解し、CSSP がチームに統合されている | サイバーダッシュボードが全 DSO ステージの関連情報を収集し、全スタッフが DSO プロセスの訓練を受けている |

---

## 付録 D：cATO 評価基準詳細（Appendix D: cATO Evaluation Criteria）

以下の活動一覧は、コンポーネント CISO が cATO 状態への移行を申請するシステムを提示した際、DoD CISO が審査に用いる cATO コンピテンシー別の評価基準である。これら活動の実施有無は、ログ・テスト・以下の各活動から得られた情報を集約し環境のリアルタイムビューを提供するシステムレベルダッシュボードの実演によって一部判定される。コンポーネントは実施手法を画一的に制限されるものではないが、本書は cATO 達成のためのガイドラインを提供する。

> [!IMPORTANT]
> **太字表記の意味**：本付録において **太字** で記載された項目は、**cATO 申請パッケージの一部として提出が必須となる文書または成果物（documents or artifacts）** を示す。

---

### 1.0 継続的監視（Continuous Monitoring）

- **cATO リスク管理戦略（cATO Risk Management Strategy）**
  - コンポーネントのリスク態勢指針に基づき確立された cATO リスク許容度を含めること
  - 内部脅威および外部脅威のプロセス・管理・追跡を含めること
  - DoDI 8510.01 に準拠（IAW：In Accordance With）すること
- **システム CONMON 戦略（System CONMON Strategy）**
  - 組織のリスク管理戦略に従って評価されること
  - インフラ内のすべてのシステム資産に対する脆弱性を継続的に評価・追跡する計画を含むこと
  - パターンを確立し脅威を識別するため、組織またはソフトウェアファクトリー固有のメトリクス（測定指標）を定義すること：
    - セキュリティポリシーの実行を測定する **実装メトリクス（Implementation measures）**
    - セキュリティサービス提供の成果を測定する **有効性／効率性メトリクス（Effectiveness/efficiency measures）**
    - セキュリティイベントによる業務・ミッション影響を測る **影響メトリクス（Impact measures）**
  - セキュリティ統制の継続的監視タイムラインを含むこと（自動監視は毎時・毎分・毎秒、手動統制は年1回など）
  - 監査戦略およびインシデント対応戦略と密接に結合（tight coupling）していること
- **システム認可境界図（System Authorization Boundary Diagram）**
  - データフロー（個人識別情報［PII］を含む）を記載すること
  - **DISA 接続プロセスガイド（DISA Connection Process Guide）** [^disa-cpg] 付録 E の図表要件に従い、すべての外部接続の詳細情報を含めること
- **ビジネスルール（Business Rules）**
  - システムにより確立されるべきビジネスルールの例：
    - プログラムのライフサイクル全体を通じ、**DoDM 8140.03** [^dodm-8140] 認定サイバーセキュリティ専門家を緊密に関与させること
    - サイバーセキュリティの役割と責任を定義・割り当てすること
    - 運用中のシステムサイバーセキュリティリスク態勢を維持するため、専門知見担当者（SME：Subject Matter Experts）を特定・確保すること
    - 脆弱性調整窓口（POC：Point of Contact）を設置すること
    - 検知・特定された脆弱性に対処できるよう人員配置を整えること
    - AO および指定サイバーセキュリティ要員が、相互合意した形式（ダッシュボード、アラート等）で、プラットフォームまたはアプリケーションレベルのテスト・スキャン・監視・パフォーマンスメトリクス結果へリアルタイムにアクセスできること
    - リスク情報をリアルタイムに特定・評価・優先順位付け・共有すること
    - リスクをリアルタイムに特定し、軽減するための是正行動計画を開始すること
- **自動監視情報（Automated Monitoring Information）**
  - ダッシュボード化の状況（稼働中ダッシュボードの **デモンストレーション** を含む）
  - 容易にアクセス可能であり、実現可能な限りニアリアルタイムであること
  - セキュリティ要員の業務遂行を支援する最新の関連情報および要件を備えたダッシュボードを含むこと
  - 可能な限り自動化プロセスにより、記録システムである **CMRS（Continuous Monitoring & Risk Scoring）** [^cmrs] へコンプライアンス報告統計を提供すること（自動化できない場合は、自動化開発完了まで手動報告が必須）
  - 適切なタイミングでセキュリティ要員へ通知するアラート機能を備えること
  - どのセキュリティ統制がシステムレベルダッシュボードビューへ連携され、AO が環境を把握するためのリアルタイムかつ堅牢な仕組みを提供しているかを実証すること
  - ソフトウェアサプライチェーン保護のため、ソフトウェア開発パイプラインおよびその環境自体も監視対象とすること
- **システム認可パッケージ文書（System Authorization Package Documentation）**（コンポーネントの RMF インベントリツールから活用）
  - **セキュリティ評価計画（SAP：Security Assessment Plan）** [^rmf-docs]
  - **セキュリティ評価報告書（SAR：Security Assessment Report）** [^rmf-docs]
  - **リスク評価報告書（RAR：Risk Assessment Report）** [^rmf-docs]
  - **システムセキュリティ計画（SSP：System Security Plan）** [^rmf-docs]
  - **署名済み ATO メモ（ATO memo - Signed）**
  - **改善行動計画（POA&Ms：Plan of Action and Milestones）** [^rmf-docs]
  - CONMON プロセスに応じてこれら文書を更新すること
  - **セキュリティ評価（Security Assessment）**：デリバリーパイプラインを含むライフサイクル全体を支える DSOP を網羅し、以下に対処すること：
    - 脅威モデリングおよび脆弱性分析
    - 評価計画および証跡の独立検証
    - ペネトレーションテスト
    - 攻撃対象領域（アタックサーフェス）レビュー
    - 手動コードレビュー
    - テストおよび評価（T&E）の範囲検証
    - **SAST**（静的アプリケーションセキュリティテスト）、**DAST**（動的アプリケーションセキュリティテスト）、**IAST**（対話型アプリケーションセキュリティテスト）[^ast]
- **業務継続計画（COOP）／災害復旧計画（DRP）** [^coop-drp]
  - **COOP/DRP テストの証跡**（例：読み合わせ、ウォークスルー、シミュレーション、バックアップ活動、復旧計画）
- **インシデント対応計画（Incident Response Plan）**
  - インシデント対応管理：以下を含むプログラムが存在する証跡（ポリシー、計画、手順、役割定義、訓練、コミュニケーション実績）
  - 証跡の例：読み合わせ、ウォークスルー、シミュレーション、**机上演習（Tabletop Exercise：TTX）** [^ttx]
  - 攻撃者を検知・対応する能力：挙動監視（Behavior Monitoring）の証跡、侵入検知／防御システム（IDS/IPS）の証跡
- **継続的脆弱性管理文書（Continuous Vulnerability Management Documentation）**
  - 軽減措置の証跡：是正行動計画および修正対応の期待値・タイムラインの公表、要員・リソース確保計画の公表、不備報告書（Deficiency Reports）およびシステムレベル POA&M による所見追跡
  - **DoDI 8530.01** [^dodi-8530] に準拠した脆弱性スキャン手順
  - 最優先で修正すべき項目・脆弱性を特定するためのプロセスおよび自動化の活用（文書およびデモで検証）
  - DoD およびコンポーネントレベルの ISCM 戦略に従った新規脅威・脆弱性情報の監視。**Critical および Moderate の脆弱性は発見時に記録し、AO が許容する期間内に軽減すること**
- **監査ログ分析（Audit log analysis）**
  - NIST SP 800-53 セキュリティ統制に従い、監査ログを収集・分析・アラート発報・レビュー・保持すること
  - **OMB M-21-31** [^omb-m21-31] 付録 A に記載されるとおり、攻撃の検知・把握・復旧に資するイベントを評価すること
- **cATO 承認メモ（cATO Approval Memo）**（RMF Knowledge Service 上に配置）
  - cATO 承認権限は DoD CISO にあるが、このテンプレートは cATO 評価手法ワーキンググループが記入し、コンポーネントの cATO パッケージとともに提出される。

---

### 2.0 アクティブサイバー防御（Active Cyber Defense：ACD）

- **認定サイバーセキュリティサービスプロバイダー（Certified CSSP）** [^cssp]
  - **DoDI 8530.01** に準拠し、評価者採点メトリクス（Evaluator's Scoring Metrics）要件を満たすこと
  - 外部（External）：オンプレミスおよびクラウドシステム双方の **CSSP サービスレベル合意（SLA）**
  - 内部（Internal）：ACD を支える手法の文書化
  - 継承（Inherited）：統合が発生する箇所の合意書／文書
  - オンプレミスおよびクラウドシステムに対する CSSP 支援の範囲とパラメータを明記すること
  - 脆弱性検知のために CSSP センサーおよびツールを配備すること
  - **監視対象となるソフトウェアファクトリーに関して、CSSP が DevSecOps 原則の訓練を受けた証跡を提出すること**
- **外部評価結果および修正証跡（External Assessment Results and Remediation Evidence）**
  - AO の判断に基づき、適格な第三者によって開発環境および運用環境に対するペネトレーションテストを **90日以内に完了し、以降毎年実施** すること（以下のいずれかを選択）：
    - **CORA（Cyber Operations Rapid Assessment）** [^cora]
    - **Red/Blue チーム評価**
    - **ペネトレーションテスト（Pen Testing）**
    - 上記以外の評価手法を用いる場合はポリシー例外申請（Exception-to-Policy）が必要
  - 重点領域の例（これに限定されない）：
    - サイバーセキュリティ防御態勢（人・プロセス・技術）の弱点を特定・悪用し、攻撃者の目的と行動をシミュレートすることによるエンタープライズ資産の有効性・レジリエンス検証
    - **DoDI 8531.01** [^dodi-8531] に準拠した認可境界のテスト（不正アクセスを可能にする弱点の探索）
  - **脆弱性およびペネトレーション評価報告書（Vulnerability and Penetration Assessment）** を提出すること
  - 所見および計画中の軽減策を AO へ提供した結果
  - 必要に応じた POA&M 文書の更新
  - 教訓（Lessons Learned）の追跡
- **セキュリティテストおよび文書化（Security Testing and Documentation）**
  - 実世界の観測に基づく攻撃者の戦術・技術（TTPs）に対し、継続的にセキュリティテストを実施すること
  - 自動化サイバーセキュリティテストリソースの戦略および予算
  - 継続的なサイバーセキュリティ分析およびペネトレーションテストの反復実施に関する文書化
  - システムまたは環境の変更がサイバーセキュリティ防御態勢に与える影響の文書化および評価

---

### 3.0 セキュアなソフトウェアサプライチェーン（SSSC）および DevSecOps

#### 3.1 DevSecOps プラットフォームの認可（Authorize the DevSecOps Platform）
- **承認済み DevSecOps リファレンスデザインを実装する DSOP の使用、または承認済みリファレンスデザインの実装**
  - DSOP が準拠する DevSecOps リファレンスデザインを明示すること
  - 承認済み DoD Enterprise DevSecOps Reference Designs は DoD CIO 公開ライブラリに掲載されている
- **ソフトウェア部品表（SBOM：Software Bill of Materials）** [^sbom]
  - **DSOP 自体の SBOM およびその作成方法に関する声明書を提出すること**
  - **DSOP を通過するアプリケーション／製品の SBOM 自動エクスポート機能を提供すること**
  - SBOM のフォーマットおよび生成頻度を明記すること：
    - 一般的な形式（**SPDX**、**SWID**、**CycloneDX**[^sbom-formats]）のいずれかを用いるべきである（※本書発行時点では特定形式は義務化されておらず、DISA 連邦調達規則［FAR］主導で規制策定中）
  - パイプラインを通過する製品の SBOM アーカイブを維持すること（製品の評価証跡［セキュリティテスト結果等］と同じ領域に保管可能）
  - SBOM の分析方法を説明すること。共通脆弱性識別子（**CVE®**）[^cve]システムに新たなサイバーセキュリティ脆弱性が公開された際、組織がそれを SBOM にどう照合・適用するかを説明すること
- **活動・ツールマッピング（Activities and Tools Mapping）**
  - *DevSecOps Activities and Tools Guidebook* [^act-tools] に基づき、必須（Required）および推奨（Preferred）の DevSecOps 活動と自システム実装の **マッピング表を提出すること**
  - 同ガイドブックでマッピングされた活動に付随する追加文書を含めること
  - 継続的改善を示すため、**活動・ツールマッピングの POA&M／ロードマップを提出すること**
  - 同ガイドブックに記載された各種活動の **デモンストレーション** を提供すること（実施対象は cATO 評価中に選定）
- **クラウドネイティブアプリケーション保護プラットフォーム（CNAPP）** [^cnapp] — 開発から本番にわたりクラウドネイティブアプリを保護する統合セキュリティ・コンプライアンス能力を配備すること：
  - **成果物スキャン（Artifact Scanning）**：
    - 含まれるオープンソースライブラリを検査する **ソフトウェアコンポジション分析（SCA）** [^ast]（SBOM 作成と連動させること）
    - SAST、DAST、IAST などのアプリケーションセキュリティテスト
  - **クラウド設定管理（Cloud Configuration）**：
    - クラウドの設定不備を継続的に監視・検知・修復する **CSPM（Cloud Security Posture Management）** [^cnapp]
    - 単一またはマルチクラウド環境における ID のアクセス権・権限・特権を管理する **CIEM（Cloud Infrastructure Entitlement Management）** [^cnapp]
    - 本番投入前にセキュリティ欠陥を検出する **IaC スキャン（Infrastructure as Code Scanning）** [^iac-cac]
  - **ランタイム保護（Runtime Protection）**：
    - 実行時の強制保護を提供する **CWPP（Cloud Workload Protection Platform）** [^cnapp]
    - クラウド環境向けに特化した高度な脅威検知・インシデント対応・継続監視を提供する **CDR（Cloud Detection and Response）** [^cnapp]

#### 3.2 プロセスの認可（Authorize the Process）
- 環境ドリフト（設定の乖離）を防止するための **IaC（Infrastructure as Code）および CaC（Configuration as Code）** [^iac-cac] への依拠
- **コントロールゲートおよびガードレール分析（Control Gate and Guardrail Analysis）**
  - これらプロセスは前述の「インシデント対応管理」セクションに記述されていること
  - 各コントロールゲートの内容、およびゲートを閉じる／開くトリガー条件の説明を提出すること（アラート発報トリガーおよびアラートへの対応方法を含む）
  - 各コントロールゲートの稼働を **実演（非本番環境でも可）** するか、ダッシュボードに表示されるコントロールゲート出力のスクリーンショットを提出すること
  - 各ガードレールの説明、および各ガードレールのリスク許容度を逸脱した際に実行されるプロセスを提出すること

#### 3.3 人（チーム）の認可（Authorize the People）
- **各チームメンバーの役割に応じた適切な訓練の検証**
  - **DSO チーム内の役割を示す組織図（Organization Chart）を提出すること**
  - 全要員に対して適切な **職務分離（Separation of Duties）** および **最小権限（Least Privilege）** が適用されていることを実証すること
  - チーム全体で定期的に **机上演習（Tabletop Exercises：TTX）** [^ttx] を実施し、**事後検討報告書（After Action Reports：AAR）** を作成すること。演習には以下を含めること：
    - セキュリティインシデント対応手順
    - コントロールゲートが発動した際の対応を含む DSOP の標準手順
    - セキュリティアラートへの対応方法
    - 特権昇格リクエストへの対応
  - 組織の DevSecOps 教育・認定・訓練プロセスが文書化されていること（テキスト文書である必要はなく、評価者が閲覧可能なオンライン学習管理システム［LMS］上でも可。対象分野例：アジャイル、DevSecOps、セキュアコーディング、セキュリティ自動化ツール、脆弱性スキャンレポートの解釈、cATO 手法など）
  - チームメンバーが以下の **cATO 手法** について訓練を受けていること：
    - 該当バージョンの DoD Enterprise DevSecOps Reference Design に関する訓練
    - セキュリティ自動化ツールとその使用方法に関する訓練
    - CI/CD コントロールゲート、昇格ルール、および設定済みリスク許容度に関する訓練
    - リスク許容度超過を引き起こしたセキュリティ所見の解決・裁定に関する訓練
    - 「Critical」および「Substantive（重大）」なセキュリティ所見の根本原因分析（RCA）能力
    - 許容度に対する継続的リスク監視を確保する継続的監視フィードバックループの訓練
    - DevSecOps 環境における POA&M 策定およびセキュリティダッシュボード監視の訓練
  - プロダクト／アプリチーム、DSOP チーム、セキュリティチームの各役割に応じた適切な訓練の検証
  - **DoDM 8140.03** [^dodm-8140] に準拠したサイバーセキュリティチームメンバー資格の検証
  - 部門横断チーム訓練およびシャドーイング（実務同席訓練）の文書化
- **内部脅威監視（Insider Threat Monitoring）**
  - 上級リーダーシップが議長を務める **内部脅威ワーキンググループ（Insider Threat Working Group）** が設立・稼働していることを検証すること
    - ワーキンググループがレビュー対象となる重要領域および分析閾値を特定していることを検証すること
  - 内部脅威からの保護に活用可能な概念：職務分離、ペアプログラミング、コンテナ／クラウド環境における最小権限管理
- **オンボーディング／オフボーディング（Onboarding/Offboarding）**
  - 役割に応じた新メンバー向けオンボーディング／オフボーディングプロセスが定義されていること
  - **階級や役職にかかわらず、全要員がオンボーディング／オフボーディングプロセスを経た証跡を提示すること**

---

## 用語集（Glossary・原典全項目訳）

- **認可境界（Authorization boundary）**：「認可責任者により運用認可される情報システムのすべての構成要素。接続されている別の認可済みシステムは除外される。」（NIST SP 800-37r2）
- **認可責任者（Authorizing Official：AO）**：「組織の業務（ミッション・機能・イメージ・評判を含む）、資産、個人、他組織、および国家に対する許容可能なリスク水準で、情報システムの運用または指定された共通統制群の使用を認可する（すなわち責任を引き受ける）権限を持つ上級連邦職員または幹部。」（NIST SP 800-37r2）
- **運用認可（Authorization to Operate：ATO）**：「合意されたセキュリティおよびプライバシー統制の実装に基づき、情報システムの運用を承認し、組織・資産・個人・他組織・国家に対するリスクを明示的に受容する上級連邦職員による公式の経営判断。情報システムに継承される共通統制にも適用される。」（NIST SP 800-37r2）
- **継続的運用認可（Continuous Authorization to Operate：cATO）**：システムを開発・保護・運用する組織が、従来のリスク評価および認可が冗長になるほどレジリエントなサイバーセキュリティ態勢を維持する十分な成熟度を実証した状態。当該組織は、システムのサイバー態勢に悪影響を与えることなく継続的に能力をデリバリーできるよう、堅牢な ISCM 能力、アクティブサイバー防御、およびセキュアなソフトウェアサプライチェーン要件を実装していなければならない。
- **CI/CD パイプライン（Continuous Integration/Continuous Delivery Pipeline）**：最大限の自動化を用いてソフトウェアの継続的インテグレーションおよび継続的デリバリーを実現するためのプロセスワークフローおよび関連ツール。
- **コントロールゲート（Control gate）**：ライフサイクルの次フェーズへ進むために満たすべき特定要件（終了基準：機能・セキュリティ・非機能基準を含む）が定義されたプロジェクトライフサイクル上の地点。
- **DevSecOps**：ソフトウェア開発（Dev）、セキュリティ（Sec）、運用（Ops）の統合を目指すソフトウェアエンジニアリングの文化および実践。計画・開発・ビルド・テスト・リリース・デリバリー・配備・運用・監視の全フェーズでセキュリティを自動化・監視・適用することを主たる特徴とする。
- **DevSecOps プラットフォーム（DSOP）**：ソフトウェアファクトリーを実現するツールおよび自動化機能の集合。コントロールゲート付きパイプラインを作成し、開発・テスト環境（および本番環境構成に応じて本番環境）へソフトウェアをデプロイする能力を含む。開発・デリバリー・認可を加速するため DSOP の使用が推奨される。
- **ISCM**：「組織のリスク管理判断を支援するため、情報セキュリティ、脆弱性、および脅威に対する継続的な認識を維持すること。」（NIST SP 800-137）
- **ソフトウェアファクトリー（Software Factory）**：最小限の人手介入でソフトウェア配備可能成果物を生産するため、一連のツール・プロセスワークフロー・スクリプト・環境を備えた複数パイプラインを包含するソフトウェア組立工場。開発・ビルド・テスト・リリース・デリバリー各フェーズの活動を自動化し、マルチテナンシーをサポートする。
- **システム（System）**：「特定の一連の機能を果たすため、相互作用または相互依存関係によって結合・規律されたリソースおよび手順の組織的集合体。」（NIST SP 800-37r2）

---

## 専門用語・参照脚注

[^cicd]: **CI/CD**：Continuous Integration / Continuous Delivery（継続的インテグレーション／継続的デリバリー）。
[^devsecops]: **DevSecOps**：開発・セキュリティ・運用を統合し、全工程にセキュリティを自動組み込みする開発文化・実践。参照：[DoD Enterprise DevSecOps Fundamentals v2.5](https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Fundamentals%20v2.5.pdf)
[^swf]: **SWF（Software Factory：ソフトウェアファクトリー）**：DSOP・人材・プロセス・ホスティング環境を統合し、マルチテナントで継続的にソフトウェア成果物を生産する基盤。
[^cato]: **cATO（Continuous Authorization to Operate）**：継続的監視・アクティブサイバー防御・セキュアサプライチェーンを軸とした無期限の継続的運用認可。参照：[2022年 cATO メモ](https://media.defense.gov/2022/Feb/03/2002932852/-1/-1/0/CONTINUOUS-AUTHORIZATION-TO-OPERATE.PDF)
[^ato]: **ATO（Authorization to Operate）**：NIST RMF に基づく従来型の運用認可。参照：[NIST SP 800-37 Rev.2](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
[^auth-boundary]: **認可境界（Authorization Boundary）**：AO による認可範囲を画定するシステム構成要素群の境界。
[^dso-rd]: **DoD Enterprise DevSecOps Reference Designs**：DoD CIO が承認した標準技術アーキテクチャ設計（CNCF Kubernetes 等）。参照：[DoD CIO Library](https://dodcio.defense.gov/library/)
[^conmon]: **CONMON（Continuous Monitoring）**：RMF 統制・脆弱性・構成・脅威の継続的監視。参照：[NIST SP 800-137](https://csrc.nist.gov/pubs/sp/800/137/final)
[^acd]: **ACD（Active Cyber Defense）**：CSSP・脅威インテリジェンス・自動対抗措置・第三者 PenTest 等によるリアルタイム防御能力。
[^dsop]: **DSOP（DevSecOps Platform）**：SWF を構成するパイプライン・コントロールゲート・自動化ツール群の基盤。
[^dciocs]: **DCIO(CS)（Deputy Chief Information Officer for Cybersecurity）**：DoD CIO 室内でサイバーセキュリティ政策および cATO 審査を所管する部門。
[^rmf-ks]: **RMF Knowledge Service（RMF KS）**：DoD 内部（CAC 認証必須）の公式 RMF / cATO リポジトリ（`https://rmfks.osd.mil`）。
[^p1]: **Platform One（P1）Party Bus**：米空軍が提供する DoD 共通マルチテナント型 DevSecOps プラットフォーム。参照：[Platform One](https://p1.dso.mil/)
[^mou-isa]: **MOU（Memorandum of Understanding：覚書）／ISA（Interconnection Security Agreement：相互接続セキュリティ協定）**：異なる認可境界を持つ 2 つのシステム間でデータ・成果物を受け渡す際の責任分界・技術的保護要件を定める公式合意文書。参照：[NIST SP 800-47 Rev.1](https://csrc.nist.gov/pubs/sp/800/47/r1/final)
[^iscm]: **ISCM（Information Security Continuous Monitoring）**：NIST SP 800-137 に基づく継続的監視戦略。参照：[NIST SP 800-137](https://csrc.nist.gov/pubs/sp/800/137/final)
[^shift-left-shield-right]: **Shift Security Left and Shield Right**：開発ライフサイクルの左側（設計・コーディング・ビルド）へセキュリティテストを前倒し（シフトレフト）すると同時に、右側（本番運用）をランタイム保護・CSSP/SOC による能動防御で防衛（シールドライト）する考え方。
[^cssp]: **CSSP（Cybersecurity Service Provider）**：DoDI 8530.01 に基づき認定された DoD 向けサイバー防御サービスプロバイダー。
[^cnapp]: **CNAPP（Cloud Native Application Protection Platform）**：クラウドネイティブアプリを開発から本番まで統合保護するプラットフォーム群。**CSPM**（クラウド設定態勢管理）、**CIEM**（クラウド権限管理）、**CWPP**（ランタイムワークロード保護）、**CDR**（クラウド脅威検知・対応）、成果物／IaC スキャンを統合する。
[^ciso-fn1]: **原文脚注 1（承認権限の委譲）**：本書発行時点では cATO 承認権限は **DoD レベル（DoD CISO）** にある。DevSecOps ユースケースの cATO 基準が標準化され次第、DoD CISO は承認権限を **コンポーネント CISO（陸海空軍・各機関の CISO）** または相当職へ委譲する予定とされている。
[^sca]: **SCA（Security Control Assessor：セキュリティ統制評価者）**：システムに実装されたセキュリティ統制の有効性を独立した立場から評価する担当者・組織（※§3.1 のツール分類における SCA［Software Composition Analysis］と略語が同じだが文脈が異なるため注意）。参照：[NIST SP 800-37 Rev.2](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
[^ao]: **AO（Authorizing Official）**：リスク受容と運用認可の最終権限者。
[^cnssi1253]: **CNSSI 1253（Committee on National Security Systems Instruction No. 1253）**：米国の国家安全保障システム（NSS）におけるセキュリティ分類と NIST SP 800-53 統制ベースライン・オーバーレイの選定基準を規定する指令。参照：[CNSS Issuances](https://www.cnss.gov/CNSS/issuances/Instructions.cfm)
[^nist-800-53]: **NIST SP 800-53 Rev.5**：米国連邦政府情報システムおよび組織向けの包括的なセキュリティおよびプライバシー統制カタログ。参照：[NIST SP 800-53 Rev.5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
[^dodi-8510-01]: **DoDI 8510.01**：国防総省システムにおける RMF の方針・責任・手順を定めた規程。参照：[DoDI 8510.01 PDF](https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/851001p.pdf)
[^nist-800-161]: **NIST SP 800-161 Rev.1**：システムおよび組織のためのサイバーセキュリティサプライチェーンリスク管理（C-SCRM）プラクティス。参照：[NIST SP 800-161 Rev.1](https://csrc.nist.gov/pubs/sp/800/161/r1/final)
[^disa-cpg]: **DISA Connection Process Guide（CPG）**：国防情報システム局（DISA）が定める DoDIN（国防情報ネットワーク）接続手順およびネットワーク境界図作成要件ガイド。参照：[DoD Cyber Exchange – CPG](https://public.cyber.mil/)
[^dodm-8140]: **DoDM 8140.03**：国防総省サイバー空間人材の資格・認定・管理プログラム（従来の DoD 8570.01-M の後継規程）。参照：[DoD CIO Cyber Workforce](https://dodcio.defense.gov/library/)
[^cmrs]: **CMRS（Continuous Monitoring & Risk Scoring）**：DoD 全体でシステムのコンプライアンスおよび継続的監視データを集約・スコア化する公式記録システム（System of Record）。
[^rmf-docs]: **RMF 認可パッケージ主要文書**：**SSP**（System Security Plan：システムセキュリティ計画）、**SAP**（Security Assessment Plan：セキュリティ評価計画）、**SAR**（Security Assessment Report：セキュリティ評価報告書）、**RAR**（Risk Assessment Report：リスク評価報告書）、**POA&M**（Plan of Action and Milestones：改善行動計画）。参照：[NIST SP 800-37 Rev.2](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
[^ast]: **アプリケーションセキュリティテスト群（SAST / DAST / IAST / SCA）**：**SAST**（ソースコードの静的解析）、**DAST**（稼働中アプリへの動的脆弱性検査）、**IAST**（実行時エージェントによる対話型解析）、**SCA**（Software Composition Analysis：OSS・サードパーティ依存ライブラリの脆弱性・ライセンス解析）。
[^coop-drp]: **COOP（Continuity of Operations Plan：業務継続計画）／DRP（Disaster Recovery Plan：災害復旧計画）**：大規模障害やサイバー攻撃発生時に重要任務を継続・復旧するための計画および演習体制。参照：[NIST SP 800-34 Rev.1](https://csrc.nist.gov/pubs/sp/800/34/r1/final)
[^ttx]: **机上演習（Tabletop Exercise：TTX）／AAR（After Action Report）**：インシデントや異常事態のシナリオに基づき、関係者が対応手順・判断・役割分担を議論検証する演習（TTX）と、その課題・改善点を記録する事後検討報告書（AAR）。参照：[NIST SP 800-84](https://csrc.nist.gov/pubs/sp/800/84/final)
[^dodi-8530]: **DoDI 8530.01**：DoD におけるサイバーセキュリティ活動および CSSP の認定・評価基準・脆弱性スキャン手順を定める規程。参照：[DoD CIO Library](https://dodcio.defense.gov/library/)
[^omb-m21-31]: **OMB Memorandum M-21-31**：米行政管理予算局（OMB）が 2021年8月に発出した連邦政府のイベントログ収集・分析・保持成熟度モデル（EL0〜EL3）に関するメモ。参照：[OMB M-21-31 PDF](https://www.whitehouse.gov/wp-content/uploads/2021/08/M-21-31-Improving-the-Federal-Governments-Investigative-and-Remediation-Capabilities-Related-to-Cybersecurity-Incidents.pdf)
[^cora]: **CORA（Cyber Operations Rapid Assessment）**：従来の CCRI（Command Cyber Readiness Inspection）に代わって導入された、脅威ベースで実戦的な DoD サイバー作戦即応評価。
[^dodi-8531]: **DoDI 8531.01**：DoD 情報ネットワーク（DoDIN）の脆弱性管理および境界テスト等に関する規程。
[^sbom]: **SBOM（Software Bill of Materials）**：ソフトウェアに含まれる全コンポーネント・依存関係の機械可読リスト。参照：[CISA SBOM](https://www.cisa.gov/sbom)
[^sbom-formats]: **SBOM 標準フォーマット**：**SPDX**（Linux Foundation 主導、ISO/IEC 5962：[spdx.dev](https://spdx.dev/)）、**CycloneDX**（OWASP 主導、ECMA-424：[cyclonedx.org](https://cyclonedx.org/)）、**SWID**（ISO/IEC 19770-2 ソフトウェア識別タグ）。
[^cve]: **CVE®（Common Vulnerabilities and Exposures）**：公開された情報セキュリティ脆弱性に一意の識別番号を付与する国際標準カタログ（MITRE 運営）。参照：[CVE.org](https://www.cve.org/)
[^act-tools]: **DevSecOps Activities and Tools Guidebook**：DoD Enterprise DevSecOps の 10 フェーズごとに Required / Preferred な活動とツールを定義したガイドブック。参照：[Activities & Tools Guidebook PDF](https://dodcio.defense.gov/Portals/0/Documents/Library/DevSecOpsTools-ActivitiesGuidebook.pdf)
[^iac-cac]: **IaC（Infrastructure as Code）／CaC（Configuration as Code）**：インフラ構成およびシステム・セキュリティ設定をコード（テキストファイル）としてバージョン管理し、自動化により再現性高く適用することで手動変更による環境ドリフトを防ぐ手法。
