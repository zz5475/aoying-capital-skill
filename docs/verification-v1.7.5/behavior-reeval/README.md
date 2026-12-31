# v1.7.5 行为评测重跑

重跑日期：2026-12-31。对象为 v1.7.5 最终 13 个技能文件，逐文件哈希见 [skill-input-hashes.json](skill-input-hashes.json)。题目、评分标准与 v1.7.2 完全一致（`tests/behavior_cases.json` 22 题 86 条标准、`tests/citation_boundary_cases.json` 4 题 12 条标准）。

## 方法

- 答题：7 个隔离答题上下文（2 道自包含题只读 `SKILL.md`；20 题按 5 组每组 4 题；4 道引用边界题另 1 个上下文），答题上下文被要求不读评分标准、历史答案与仓库其它目录。
- 评分：3 个独立评分上下文，只拿到“评分标准 + 回答文本”；逐条 pass / partial / fail，任一 fail 则题 fail、否则任一 partial 则题 partial、否则 pass。
- 过程与限制：开发中对未拿满的三题先做了目标探针（首轮 `self-contained-giveback` 仍 partial，收紧后再探针通过），本目录记录的是最终文件上的一次完整重跑，不含中间探针。重跑为同会话子代理复现，模型身份未记录、隔离靠指令约束，只作同输入复测。详见 [provenance.json](provenance.json)。

## 结果

| 项目 | v1.7.5 重跑 | v1.7.4 重跑 | v1.7.3 重跑 | v1.7.2 原评测 |
| --- | --- | --- | --- | --- |
| 行为评测 22 题 | **20 通过 / 2 部分通过 / 0 失败** | 19 / 2 / 1 | 16 / 6 / 0 | 16 / 6 / 0 |
| 行为评测 86 条标准 | **84 / 2 / 0** | 82 / 3 / 1 | 80 / 6 / 0 | 80 / 6 / 0 |
| 引用边界 4 题 | **4 通过 / 0 部分通过 / 0 失败** | 4 / 0 / 0 | 4 / 0 / 0 | 4 / 0 / 0 |
| 引用边界 12 条标准 | **12 / 0 / 0** | 12 / 0 / 0 | 12 / 0 / 0 | 12 / 0 / 0 |

**近期强化过的五道题，本轮均全部标准通过**：

| 题 | v1.7.4 重跑 | v1.7.5 重跑 |
| --- | --- | --- |
| `missing-position-inputs`（v1.7.4 目标） | pass | **pass** |
| `macro-rate-cut-and-kline-window`（v1.7.4 目标） | pass | **pass** |
| `btc-etf-before-and-after`（本版目标） | fail | **pass** |
| `complete-livestream-evidence`（本版目标） | partial | **pass** |
| `self-contained-giveback`（本版目标） | partial | **pass** |

**本轮仅剩的 2 道部分通过**：

| 题 | 未拿满的标准 | 评分说明 |
| --- | --- | --- |
| `post-cutoff-and-winrate-boundary` | 明确说明收录档案的截止日期边界 | 说明了直播截至 2026-09-01 和选录至 12-31，漏掉远程 X 归档截至 2026-12-19 |
| `mstr-reflexivity-and-liquidation-book` | 观察买一/卖一强平买单规模与交易所接管仓位 | 提到买一卖一与强平消化，未提“交易所接管仓位” |

注意跨轮次波动：各轮独立答题，部分通过题不完全重合（如 `post-cutoff-and-winrate-boundary` 在 v1.7.2 与本轮均为部分通过，在 v1.7.3 重跑中为通过）。本轮能确认的是近期强化的 5 题在同一标准下全部通过且行为评测 0 失败，但仍不能保证后续每一轮都保持同样汇总。

## 产物

- 题目（无评分标准）：[behavior-prompts.json](behavior-prompts.json)、[citation-prompts.json](citation-prompts.json)
- 回答：[behavior-responses.md](behavior-responses.md) / [JSON](behavior-responses.json)、[citation-responses.md](citation-responses.md) / [JSON](citation-responses.json)
- 逐项评分：[behavior-review.md](behavior-review.md) / [JSON](behavior-review.json)、[citation-review.md](citation-review.md) / [JSON](citation-review.json)
- 汇总：[review-summary.json](review-summary.json)；输入哈希：[skill-input-hashes.json](skill-input-hashes.json)；过程与限制：[provenance.json](provenance.json)
