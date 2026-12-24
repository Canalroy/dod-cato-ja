# 【日本語訳】継続的運用認可（cATO）に関する公式メモ

> [!NOTE]
> **原典情報**
> - **原題**：*MEMORANDUM FOR SENIOR PENTAGON LEADERSHIP, DEFENSE AGENCY AND DOD FIELD ACTIVITY DIRECTORS — SUBJECT: Continuous Authorization To Operate (cATO)*
> - **発行元**：米国防総省長官室（Office of the Secretary of Defense）／国防総省上級情報セキュリティ責任者（DoD SISO：David W. McKeown）
> - **公開日**：2022年2月3日（全3頁）
> - **原文PDF**：[CONTINUOUS-AUTHORIZATION-TO-OPERATE.PDF](https://media.defense.gov/2022/Feb/03/2002932852/-1/-1/0/CONTINUOUS-AUTHORIZATION-TO-OPERATE.PDF)
> - **注記**：本訳文は理解の正確性を期すため、原文の構成・段落に忠実に翻訳し、専門用語・略語・参照規程には脚注で解説と公式参照先を付しています。
> - **AI による作成・補助**：この文書は **AI または AI の補助を用いて作成・翻訳しています**。
> - **免責事項**：本書は非公式の日本語訳であり、米国防総省（DoD/DoW）または米国政府の公式見解・承認ではありません。正確性が必要な場合は必ず上記原文 PDF をご参照ください。

---

**米国防総省長官室（OFFICE OF THE SECRETARY OF DEFENSE）**
1000 DEFENSE PENTAGON, WASHINGTON, DC 20301-1000

**宛先**：ペンタゴン上級指導部、国防機関および国防総省フィールド活動長官（MEMORANDUM FOR SENIOR PENTAGON LEADERSHIP, DEFENSE AGENCY AND DOD FIELD ACTIVITY DIRECTORS）
**件名**：継続的運用認可（cATO：Continuous Authorization To Operate）[^cato]

リスク管理フレームワーク（RMF）[^rmf]は、システムのサイバーセキュリティリスクを継続的に管理することを定めている。現行の RMF 運用は、システム認可（ATO）[^ato]を取得することに重点が置かれているものの、いったん認可を取得した後のリスクの継続的監視（Continuous Monitoring）の実装においては不十分な点が残っている。国防総省内の各種取り組みでは、継続的認可（cATO）を可能にするため、RMF における継続的監視ステップを重視する方向へ移行しつつある。今日のサイバー脅威と戦い、係争空間（contested spaces）において作戦を遂行するために必要なサイバーセキュリティ水準を達成するには、セキュリティイベントを報告するためのリアルタイムまたはニアリアルタイムのデータ分析が不可欠である。本メモの目的は、システムが cATO 状態で運用できるようにするために必要なステップについて、具体的な指針を提供することにある。

cATO は、拡大し続けるサイバーセキュリティ脅威を上回る速度でイノベーションを加速させるために、困難ではあるが不可欠なサイバーリスク管理アプローチの高度化を意味する。cATO を達成するためには、認可責任者（AO）[^ao]は以下の **3つの主要コンピテンシー** を実証できなければならない。

1. 堅牢な RMF 統制の継続的監視により、システム境界[^auth-boundary]内の主要なサイバーセキュリティ活動を継続的に可視化すること
2. サイバー脅威にリアルタイムで対応するため、アクティブサイバー防御（Active Cyber Defense）[^acd]を実施する能力を有すること
3. 承認済みの DevSecOps リファレンスデザイン（DevSecOps Reference Design）[^dso-rd]を採用・使用すること

---

## 継続的監視（Continuous Monitoring：CONMON）[^conmon]

RMF は、各システムに対して CONMON 戦略の策定を求めている。この戦略では、システムオーナー（System Owner）がサービスプロバイダーと連携し、共通統制（Common Controls）[^common-controls]を含む情報システムのセキュリティベースライン内のすべてのセキュリティ統制を、どのように継続的に監視・評価するかを記述する。具体的な計画は、各コンポーネントの監視インフラストラクチャ、システムで使用される固有の技術、およびシステムの用途に応じて異なる。自動化された監視は、実現可能な限りニアリアルタイムであるべきである。手動統制（Manual Controls）については異なるタイムラインが設定されることになるが、全体の監視戦略に含めなければならない。cATO ステータスへ移行する前に、システムオーナーはサービスプロバイダーと連携し、すべてのセキュリティ統制の自動化と監視を効果的に統合する能力を実証することが極めて重要である。

システムが単一の独立したシステムとして開発・配備されることは稀であり、通常は「システム・オブ・システムズ（System of Systems）」として運用される。cATO の目標は、これらのシステム・オブ・システムズ間の接続を公式化・監視し、作戦上意味のあるスピード（speed of relevance）でサイバーレジリエントな能力を戦闘員（warfighters）に提供することである。CONMON では、リアルタイムのリスク判断を行えるよう、AO が自身の責任領域（AOR：Area of Responsibility）[^aor]全体にまたがる累積的なセキュリティ統制群を監視できる能力が求められる。AO は、すべてのアプリケーションに対する組織の CONMON 計画を承認、支援、管理しなければならない。

cATO においては、すべてのセキュリティ統制の状況をシステムレベルのダッシュボードビューに連携させ、AO が環境を把握するためのリアルタイムかつ堅牢な仕組みを提供する必要がある。この情報を用いることで、AO はシステムが直面している脅威レベルについて、リアルタイムかつ情報に基づいたリスク判断をより的確に行えるようになる。また、この可視化ビューにより、防御的サイバー作戦（DCO：Defensive Cyber Operations）[^dco]部門が現在のシステム態勢に基づいて対応措置を実施することも可能になる。

---

## アクティブサイバー防御（Active Cyber Defense：ACD）[^acd]

アクティブサイバー防御とは、リアルタイムまたはニアリアルタイムでサイバー脅威に対応する能力である。国防総省がデータ中心モデル（data centric model）を採用するにつれ、サイバー防御も同様に移行しなければならない。重点を置くべきは、脅威駆動型のダッシュボードとメトリクスを用いてパターンを確立し、脅威が DoD ドメインに甚大な被害をもたらす前に兆候を識別することである。

**単にスキャンとパッチ適用を実施するだけでは、アクティブサイバー防御の基準を満たさない。** システムは、サイバー攻撃者を阻止するために適切な対抗措置をリアルタイムまたはニアリアルタイムで展開できる能力を実証しなければならない。AO および AO 指定代理人（AODR：Authorizing Official Designated Representative）[^aodr]は、サイバーセキュリティサービスプロバイダー（CSSP）[^cssp]、各コンポーネントのサイバー作戦部隊、統合軍司令部-国防情報ネットワーク（JFHQ-DoDIN）[^jfhq-dodin]、および米国サイバー軍（USCYBERCOM）[^uscybercom]を含む各種サイバー作戦部門と常時連携していなければならない。これらの連携チャネルは、各システム境界内の運用部門がサイバー脅威インテリジェンスを迅速に取り込み、適切な措置を講じるために不可欠である。また、これらの連携は、他の DoD 環境における侵入を防止するための指標（インディケータ）を共有する役割も果たす。

---

## セキュアなソフトウェアサプライチェーン（Secure Software Supply Chain：SSSC）[^sssc]

現代のシステムを構築、配備、運用、保護するために必要なコンポーネント数は急速に増加しており、基盤となるソフトウェアアーキテクチャや配備トポロジーは、物理メディアからインストールされる単一バイナリの時代を大きく超えている。こうした高度化の多くはエンドユーザーからは見えず、現代のソフトウェアアプリケーションは、リモート設定更新、高度な分析機能、サイバー防御システムを自動更新する人工知能（AI）駆動型ルールセットなど、多数のネットワークサービスによって支えられている。国防総省の作戦がますますソフトウェアに依存するようになる中、ソフトウェアが設計どおりに機能するという信頼をユーザー基盤に与えるため、安全で保護され統制された環境でソフトウェアが作成されることを保証しなければならない。人為的ミス、サプライチェーンへの介入（改ざん等）、意図しないコードの混入を防ぎ、ソフトウェア部品表（SBOM：Software Bill of Materials）[^sbom]の作成を支援するためには、承認済みのソフトウェアプラットフォームおよび開発パイプラインの採用が不可欠である。

cATO を達成するためには、システムは **DoD Enterprise DevSecOps Strategy**[^dso-strategy] を採用し、承認済みの **DevSecOps Reference Design**[^dso-rd] に準拠しなければならない。この戦略は、従来は分断されていた各専門分野の間で完全かつオープンなアジャイル協働を実現する文化変革をもたらすものである。開発（Dev）、セキュリティ（Sec）、運用（Ops）を統合することで、ソフトウェアサプライチェーン全体にわたる組み込み型（baked-in）の保護機能と監視機能によってギャップを埋めることができる。現行の DoD Enterprise DevSecOps Strategy および承認済みリファレンスデザインの詳細は、`https://DoDcio.defense.gov/Library/` で確認できる。なお、DevSecOps 戦略は、新たなアーキテクチャを評価に提出できる「リファレンスデザインへの経路（Pathway to a Reference Design）」も支援している。

---

## cATO の発行（cATO Issuance）

AO が自身のシステムについて cATO を達成するために必要なリアルタイムのリスク態勢を備えていると判断した場合、AO はそのシステムを cATO ステータスへ移行させる意向をコンポーネント CISO（Component CISO）[^ciso]に通知する。AO とコンポーネント CISO は共同で、この申請と裏付けとなる証跡一式（supporting body of evidence）を **国防総省 CISO（DoD CISO）** へ提出し、審査を受ける。従来型 ATO モデルから cATO モデルへの移行を希望するシステムは、以下の3点を実証しなければならない。

1. 堅牢な RMF 統制の継続的監視を伴う、AO 境界内活動の完全な把握
2. サイバー脅威にリアルタイムで対応するためのアクティブサイバー防御の実施能力
3. 特定の DoD Enterprise DevSecOps Reference Design の採用および使用

**DoD CISO により承認された cATO には有効期限がなく、求められるリアルタイムのリスク態勢が維持される限り有効であり続ける。** cATO の決定は、基盤となるシステム ATO 自体を変更するものではなく、そのシステム ATO の再認可要件を変更するものである。cATO は特権（privilege）であり、システムのサイバーセキュリティリスク管理におけるゴールドスタンダード（gold standard）を意味する。また、システムのリスク監視と管理の水準を引き上げる（raise the bar）取り組みである。

本メモの発出後まもなく、DoD CIO-CS[^dod-cio-cs] は調整の上、cATO 状態の実装および評価に関するガイダンスを公開する予定である（※訳注：2024年4月の実装ガイドおよび同年5月の評価基準書として公開済み）。公開される cATO ガイダンスは脅威の成熟に合わせてアジャイルに更新されることを意図しており、直面する脅威を上回るために cATO 評価基準も継続的に改訂される。DoD CIO はコミュニティと連携し、ガイダンスが常に最新であり、サイバーセキュリティのベストプラクティスに見合ったものとなるよう反復改善していく。

---

## 維持管理と剥奪（Maintenance）

cATO の承認は、システムがその状態にとどまり続けることを保証するものではない。cATO の下で運用許可を得たシステムであっても、複数の理由により cATO が剥奪（revoked）される場合がある。これには、継続的監視や外部評価で特定されたサイバーセキュリティ態勢の悪化、リスク許容度の変更、またはサイバーセキュリティ実践の不徹底に起因するサイバーセキュリティインシデントなどが含まれるが、これらに限定されない。**システムは、既存の ATO を失うことなく、一時的に cATO 特権のみを喪失する場合がある。**

進化し続けるガイダンスおよび関連リソースは、RMF Knowledge Service（`https://rmfks.osd.mil`）[^rmf-ks]にて公開される。本件に関する DoD CIO の連絡担当者は Tyler Gesling または McKay Tolboe である。

**David W. McKeown**
国防総省上級情報セキュリティ責任者（DoD Senior Information Security Officer：SISO）

---

## 専門用語・参照脚注

[^cato]: **cATO（Continuous Authorization to Operate：継続的運用認可）**：継続的監視（CONMON）、アクティブサイバー防御（ACD）、セキュアなソフトウェアサプライチェーン（SSSC）を統合し、静的な特定時点審査からリアルタイムのリスク管理・継続認可へ移行した状態。参照：[DoD CIO Library](https://dodcio.defense.gov/library/) / [DevSecOps Continuous Authorization Implementation Guide](https://dodcio.defense.gov/Portals/0/Documents/Library/DoDCIO-ContinuousAuthorizationImplementationGuide.pdf)
[^rmf]: **RMF（Risk Management Framework：リスク管理フレームワーク）**：米国連邦政府の情報システムにおけるセキュリティおよびプライバシーリスクをライフサイクル全体で管理するための7ステップ（Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor）の枠組み。参照：[NIST SP 800-37 Rev.2](https://csrc.nist.gov/pubs/sp/800/37/r2/final) / [DoDI 8510.01](https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/851001p.pdf)
[^ato]: **ATO（Authorization to Operate：運用認可）**：合意されたセキュリティおよびプライバシー統制の実装に基づき、上級連邦職員（AO）が情報システムの運用を承認し、組織・任務・国家に対する残留リスクを明示的に受容する公式の経営判断。参照：[NIST SP 800-37 Rev.2 Glossary](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
[^ao]: **AO（Authorizing Official：認可責任者）**：情報システムの運用、または指定された共通統制群の使用について、許容可能なリスク水準で認可（すなわち責任を引き受ける）権限を有する上級連邦職員・幹部。参照：[NIST SP 800-37 Rev.2](https://csrc.nist.gov/pubs/sp/800/37/r2/final) / [DoDI 8510.01](https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/851001p.pdf)
[^auth-boundary]: **システム境界／認可境界（Authorization Boundary）**：認可責任者（AO）によって運用認可される対象となる情報システムのすべての構成要素。接続されている別の認可済みシステムは除外される。参照：[NIST SP 800-37 Rev.2](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
[^acd]: **ACD（Active Cyber Defense：アクティブサイバー防御）**：脅威駆動型の監視・分析、CSSP 連携、脅威インテリジェンス共有、リアルタイム対抗措置、継続的ペネトレーションテスト等を通じて、サイバー攻撃をリアルタイム／ニアリアルタイムで検知・阻止・無力化する能動的防御能力。参照：[cATO Evaluation Criteria §2.0](https://dodcio.defense.gov/Portals/0/Documents/Library/cATO-EvaluationCriteria.pdf)
[^dso-rd]: **DoD Enterprise DevSecOps Reference Design（DevSecOps リファレンスデザイン）**：DoD CIO が承認したソフトウェアファクトリー／DSOP の標準技術設計（CNCF Kubernetes 版、Multi-Cluster Kubernetes 版、AWS Managed Services 版等）。参照：[DoD Enterprise DevSecOps Reference Design: CNCF Kubernetes](https://dodcio.defense.gov/Portals/0/Documents/Library/DoD%20Enterprise%20DevSecOps%20Reference%20Design%20-%20CNCF%20Kubernetes%20w-DD1910_cleared_20211022.pdf)
[^conmon]: **CONMON（Continuous Monitoring：継続的監視）／ISCM（Information Security Continuous Monitoring）**：組織のリスク管理判断を支援するため、情報セキュリティ、脆弱性、脅威に対する継続的な認識を維持すること。参照：[NIST SP 800-137](https://csrc.nist.gov/pubs/sp/800/137/final)
[^common-controls]: **共通統制（Common Controls）**：組織内の複数の情報システムによって継承（inherit）可能なセキュリティまたはプライバシー統制（例：クラウド基盤や DSOP が提供する基盤統制）。参照：[NIST SP 800-37 Rev.2](https://csrc.nist.gov/pubs/sp/800/37/r2/final) / [NIST SP 800-53 Rev.5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
[^aor]: **AOR（Area of Responsibility：責任領域）**：認可責任者（AO）がリスク受容と監視の責任を負う対象システム群・組織範囲。
[^dco]: **DCO（Defensive Cyber Operations：防御的サイバー作戦）**：DoD の情報ネットワークやミッション重要資産に対する敵対的サイバー活動を検知・分析・対処・無力化するための軍事的・組織的サイバー防御活動。参照：[Joint Publication 3-12 (Cyberspace Operations)](https://www.jcs.mil/Doctrine/)
[^aodr]: **AODR（Authorizing Official Designated Representative：認可責任者指定代理人）**：AO の代理として RMF の日常的な調整・評価確認・リスク審査業務を遂行する権限を与えられた組織担当者（ただし最終的なリスク受容の署名権限自体は AO に帰属）。参照：[DoDI 8510.01](https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/851001p.pdf)
[^cssp]: **CSSP（Cybersecurity Service Provider：サイバーセキュリティサービスプロバイダー）**：DoD ネットワークおよびシステムに対して監視・検知・分析・インシデント対応等の防御サービスを提供する、DoDI 8530.01 に基づき認定（Certified）された組織。参照：[DoDI 8530.01](https://dodcio.defense.gov/library/)
[^jfhq-dodin]: **JFHQ-DoDIN（Joint Force Headquarters – Department of Defense Information Network）**：国防総省情報ネットワーク（DoDIN）全体の運用・防御を指揮統制する米国サイバー軍配下の統合司令部。参照：[JFHQ-DoDIN Official](https://www.jfhq-dodin.mil/)
[^uscybercom]: **USCYBERCOM（United States Cyber Command：米国サイバー軍）**：米国のサイバー空間作戦を統括する統合軍司令部。参照：[U.S. Cyber Command](https://www.cybercom.mil/)
[^sssc]: **SSSC（Secure Software Supply Chain：セキュアなソフトウェアサプライチェーン）**：ソフトウェア成果物の作成・変換・品質およびポリシー適合評価を行う一連の工程（NIST SP 800-204D / SP 800-161r1 / SP 800-218 SSDF）全体において、改ざん・脆弱性・不正混入を防止する仕組み。参照：[NIST SP 800-161 Rev.1](https://csrc.nist.gov/pubs/sp/800/161/r1/final) / [NIST SP 800-218 (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final)
[^sbom]: **SBOM（Software Bill of Materials：ソフトウェア部品表）**：ソフトウェアを構成する各種コンポーネント、オープンソースライブラリ、依存関係およびその来歴を機械可読形式（SPDX、CycloneDX、SWID 等）で一覧化した構成表。参照：[CISA SBOM Resources](https://www.cisa.gov/sbom)
[^dso-strategy]: **DoD Enterprise DevSecOps Strategy**：DoD 全体でアジャイルおよび DevSecOps の文化・技術基盤・エンタープライズサービスを普及させるための戦略指針。参照：[DoD Enterprise DevSecOps Strategy Guide](https://dodcio.defense.gov/Portals/0/Documents/Library/DoDEnterpriseDevSecOpsStrategyGuide.pdf)
[^ciso]: **Component CISO / DoD CISO（コンポーネント CISO／国防総省 CISO）**：陸海空軍・国防機関等（DoD Components）の最高情報セキュリティ責任者（Component CISO）および国防総省全体の CISO（DoD CISO）。2022年メモ時点では cATO の最終承認権は DoD CISO に留保されている。
[^dod-cio-cs]: **DoD CIO-CS / DCIO(CS)（Deputy Chief Information Officer for Cybersecurity）**：国防総省 CIO 室内でサイバーセキュリティ政策・RMF・cATO 基準を所管するサイバーセキュリティ担当次席 CIO 部門。参照：[DoD CIO Organization](https://dodcio.defense.gov/About-DoD-CIO/Organization/)
[^rmf-ks]: **RMF Knowledge Service（RMF KS）**：DoD 内部（CAC 認証が必要）で最新の RMF / cATO ガイダンス、承認メモテンプレート、評価手法を提供する公式ナレッジポータル（`https://rmfks.osd.mil`）。
