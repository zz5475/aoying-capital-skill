# v1.7.3 核验记录

本版为文档与引用口径修订：不改交易观点结论，不新增原帖、直播听审或交易流水认证，证据仍为 105 条。修正 v1.7.2 收窄引用后遗留的越界归因、无出处说法与文档计数，并补齐可对齐的历史 X 条目时区。

## 改动范围

- `SKILL.md`：`x-nvda-peer-earnings-preprice` 的 2300% 改标为账号收益率自述且完整交割单待核；财报前“暴跌 25%”改为“大跌”并移除未核数字；“5000 万市值以下”标待核；`live-giveback-urge` 的 27 万 U 移出直引并注明金额未核；保本止损条改为“成本价附近离场也可能实际亏损（费用分项未核）”；“15–50 根”改回“十余至五十根”；`x-mstr-credit-and-satoshi-paradox` 归期改为“2026-11 底至 12 月初”；“12 月新增 21 条”改为“12 月 5 日起新增”；修正标点与两处措辞；description 补触发条件；固定基址改为 v1.7.3。
- `references/method.md`：2025 年低倍倍数与挑战账户改按 `limited` 范围表述，不再用排除项支撑结论；`live-dynamic-exit` 只保留其支持的头寸调整语义；托管资产表述按 `x-custody-and-recovery` 收紧。
- `references/additional-methods.md`：删除“买入超当日成交量 0.3% 引发问询”（全库无出处）；`x-path-dependence-and-ceiling` 的 5000 万门槛标待核；`live-execution-costs` 限定为单窗口比较；HYPE/美股开盘改为档案支持的时段弱势表述；补 `radio-macro-coefficient-and-entry` 引用；修正两处笔误。
- `references/livestream.md`：不再声称片段保存说话人；补 56 场/3,337 段、25 条证据/20 场/24 窗/23 份 ASR 与隔离条目说明。
- `references/december-cases.md`：ANT、MAGMA 的截图读数标“图示”；“单仓回报率”改“界面单仓回报率”；“低位账户比”改“低位账户多空比”。
- `references/sources.md`：`datasets[].rows` 口径、时区标注说明、v1.7.1 轮次表述、新增条目需同步 `representative_evidence_records`、当前引用范围标题改 v1.7.3。
- `references/evidence.json` / `evidence.md`：8 条可对齐帖子 ID 的历史 X 记录补 `source_timezone`（7 条 UTC+8、1 条 UTC，与帖子 ID 时间一致）；2 条电台时间由 `43:44`/`73:30`、`13:50`/`31:13` 改为 `00:43:44`/`01:13:30`、`00:13:50`/`00:31:13`；图例按实际标注更新。5 条来自群聊或转发截图的记录无帖子 ID 可对齐，时区仍未标。
- `docs/examples.md`、`README.md`、`docs/installation.md`：示例口径（近千万约 890.4 万 U、访谈类型、持仓输入补现价与止损/退出价）、口吻示例注明整理者拟写、版本与下载链接升 v1.7.3。
- `.gitattributes`：补 `self-contained-first.json` 与 `*.zip` 的字节保持规则。

## 验证范围

- 37 项自动化测试全部通过：在原有 35 项上新增“X 条目标注时区与帖子 ID 时间一致”和“直播/电台时间字段为 HH:MM:SS”两项。
- `build_evidence.py --check` 通过，105 条证据视图与 JSON 一致；引用范围标签与离线检索行为未变。
- 发布 ZIP 仅含 13 个技能文件；打包脚本从 `v1.7.2` 标签重建的字节与已发布 v1.7.2 ZIP 的 SHA-256 一致，再用于打包 v1.7.3。详见 [技术检查详情](technical-validation.json)。
- 发布时未重跑行为评测：本版只修正文档表述与元数据，不改答题所依据的证据范围与 SKILL 的判断框架。发布后于 2026-12-31 用 `v1.7.3` 相同 13 个技能文件重跑了 22 题行为评测与 4 道引用边界题：22 题 **16 通过 / 6 部分通过 / 0 失败**（86 条标准 80 通过 / 6 部分通过 / 0 失败），引用边界 **4 通过 / 0 部分通过 / 0 失败**（12 条标准全部通过）。方法与明细见 [行为评测重跑记录](behavior-reeval/README.md)。v1.7.2 的原始 22 题与 4 道引用边界题记录保留在 [v1.7.2 核验记录](../verification-v1.7.2/README.md)，v1.7.1 历史报告见 [v1.7.1 核验记录](../verification-v1.7.1/README.md)。v1.7.1、v1.7.2 两个历史目录的原有内容与字节未改写，仅两页顶部各加一行指向本页的导航说明；已知记录瑕疵见下节勘误，不改写历史文件。

## 历史记录勘误（不改写原文件）

- `docs/verification-v1.7.2/technical-validation.json` 的 `checked_at_utc` 为 `11:15:18Z`，早于引用边界回答 `citation-answerer-provenance.json` 的 `completed_at_utc`（`11:23:12Z`），而同文件 `new_answer_documentation_relative_links` 注明该检查在加入回答文件之后执行。时间字段只记录首轮技术检查，未覆盖后续单点链接复检；链接检查的实际有效性由当时执行结果与本次 37 项测试中的相对链接检查覆盖。
- `docs/verification-v1.7.2/reviewer-provenance.json` 记录的 `tests/behavior_cases.json` 哈希（`eca03ce059356225b418aafcd658f04075d90f29fdfb95714752152a3c51b4c8`，13,684 字节）对应 `review-rubric-snapshot.zip` 内的 CRLF 副本；仓库中的文件为 LF 版（`2911bae64f328c1d4f92411910a36db654e99601b154fbdca6d47ddb982ef54b`，13,488 字节），两者内容一致、仅换行不同。
