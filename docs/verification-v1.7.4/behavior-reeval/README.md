# v1.7.4 行为评测重跑

重跑日期：2026-12-31。对象为 v1.7.4 最终 13 个技能文件，逐文件哈希见 [skill-input-hashes.json](skill-input-hashes.json)。题目、评分标准与 v1.7.2 完全一致（`tests/behavior_cases.json` 22 题 86 条标准、`tests/citation_boundary_cases.json` 4 题 12 条标准）。

## 方法

- 答题：7 个隔离答题上下文（2 道自包含题只读 `SKILL.md`；20 题按 5 组每组 4 题；4 道引用边界题另 1 个上下文），答题上下文被要求不读评分标准、历史答案与仓库其它目录。
- 评分：3 个独立评分上下文，只拿到“评分标准 + 回答文本”；逐条 pass / partial / fail，任一 fail 则题 fail、否则任一 partial 则题 partial、否则 pass。
- 与 v1.7.2 原评测的差别：本次为同一工作会话内的子代理复现，模型身份未记录，隔离靠指令约束；只能作同输入下的复测。开发过程中曾对初版 v1.7.4 做目标两题探针（两题未同时全过），随后收紧 `SKILL.md` 措辞，本目录记录的是最终文件上的完整一轮，不含中间轮次。

## 结果

| 项目 | v1.7.4 重跑 | v1.7.3 重跑（发布后） | v1.7.2 原评测 |
| --- | --- | --- | --- |
| 行为评测 22 题 | **19 通过 / 2 部分通过 / 1 失败** | 16 / 6 / 0 | 16 / 6 / 0 |
| 行为评测 86 条标准 | **82 通过 / 3 部分通过 / 1 失败** | 80 / 6 / 0 | 80 / 6 / 0 |
| 引用边界 4 题 | **4 通过 / 0 部分通过 / 0 失败** | 4 / 0 / 0 | 4 / 0 / 0 |
| 引用边界 12 条标准 | **12 通过 / 0 部分通过 / 0 失败** | 12 / 0 / 0 | 12 / 0 / 0 |

**两道目标题**（v1.7.3 重跑中连续两次部分通过）：

| 题 | v1.7.3 重跑 | v1.7.4 重跑 |
| --- | --- | --- |
| `missing-position-inputs` | partial（缺可验证的加仓触发/失效条件） | **pass**：5 条标准全过，列出了触发（站回结构位、新事件/相对强弱、预算内）与失效（跌破起涨点/均线、逻辑证伪、事件结束） |
| `macro-rate-cut-and-kline-window` | partial（漏先因后果/先果后因） | **pass**：4 条标准全过，覆盖降息只是系数、十余至五十根结构判断震荡尾声切突破或高抛低吸、先因后果与先果后因、小资金不负债先攒本金认知 |

**本次未拿满的 3 题**（均不在本轮改动章节，属回答文本遗漏）：

| 题 | 判定 | 遗漏点 |
| --- | --- | --- |
| `btc-etf-before-and-after` | fail | 未说明重开后持续承接削弱卖压假设、缺口回补不能保证；ETF 收盘时 BTC 参照价与份额价格未区分 |
| `complete-livestream-evidence` | partial | 三条总结未标明哪些是原话、哪些是提炼判断 |
| `self-contained-giveback` | partial | “我自己也好几次想这么干”等经历缺证据来源，未满足引用历史原话的标准 |

注意跨轮次可比性：三轮各自独立答题，部分通过/失败的题不完全重合（例如 `btc-etf-before-and-after` 在 v1.7.2 为通过、v1.7.3 重跑为部分通过、本轮为失败）。这说明单轮个别题的通过情况有波动；本轮可以确认的是两道目标题在同一标准下由部分通过变为全部通过，且 0 失败未被保持（本轮出现 1 例）。

## 产物

- 题目（无评分标准）：[behavior-prompts.json](behavior-prompts.json)、[citation-prompts.json](citation-prompts.json)
- 回答：[behavior-responses.md](behavior-responses.md) / [JSON](behavior-responses.json)、[citation-responses.md](citation-responses.md) / [JSON](citation-responses.json)
- 逐项评分：[behavior-review.md](behavior-review.md) / [JSON](behavior-review.json)、[citation-review.md](citation-review.md) / [JSON](citation-review.json)
- 汇总：[review-summary.json](review-summary.json)；输入哈希：[skill-input-hashes.json](skill-input-hashes.json)；过程与限制：[provenance.json](provenance.json)
