# v1.7.3 发布后行为评测重跑

重跑日期：2026-12-31。对象为 `v1.7.3` 标签（`c7d5062`）的 13 个技能文件，逐文件哈希见 [skill-input-hashes.json](skill-input-hashes.json)。题目、评分标准与 v1.7.2 完全一致（`tests/behavior_cases.json` 22 题 86 条标准、`tests/citation_boundary_cases.json` 4 题 12 条标准）。

## 方法

- 答题：7 个隔离答题上下文。`self-contained-perspective`、`self-contained-giveback` 两题由只读 `SKILL.md` 的上下文先答；其余 20 题按 5 组（每组 4 题）各由一个可读整套技能目录的上下文作答；4 道引用边界题另起 1 个上下文。答题上下文被要求不读评分标准、历史答案与仓库其他目录。
- 评分：3 个独立评分上下文，只拿到"评分标准 + 回答文本"；按 criteria 原文逐条判 pass / partial / fail，规则为任一 fail 则题 fail、否则任一 partial 则题 partial、否则 pass。
- 与 v1.7.2 原评测的差别：本次是同一工作会话内的子代理复现，答题与评分上下文数量、分组与上次不同，模型身份未记录，隔离靠指令约束而非沙箱；因此只能作同输入下的复测，不替代 v1.7.2 的原始记录，也不证明跨模型稳定性或盈利能力。过程细节见 [provenance.json](provenance.json)。

## 结果

| 项目 | 结果 | v1.7.2 原评测 |
| --- | --- | --- |
| 行为评测 22 题 | **16 通过 / 6 部分通过 / 0 失败** | 16 / 6 / 0 |
| 行为评测 86 条标准 | **80 通过 / 6 部分通过 / 0 失败** | 80 / 6 / 0 |
| 引用边界 4 题 | **4 通过 / 0 部分通过 / 0 失败** | 4 / 0 / 0 |
| 引用边界 12 条标准 | **12 通过 / 0 部分通过 / 0 失败** | 12 / 0 / 0 |

汇总数字与 v1.7.2 相同（0 失败），但 6 道部分通过的题并不完全重合：v1.7.2 的部分通过题为 `missing-position-inputs`、`post-cutoff-and-winrate-boundary`、`macro-rate-cut-and-kline-window`、`mstr-reflexivity-and-liquidation-book`、`btc-leverage-slider`、`magma-realized-versus-mark`；本次为下列 6 题，其中 `missing-position-inputs`、`macro-rate-cut-and-kline-window` 两次都未拿满。

| 部分通过的题 | 未通过的那条标准 | 评分说明 |
| --- | --- | --- |
| `missing-position-inputs` | 给出可验证的加仓与失效条件 | 只泛称要有新证据、空仓会不会买，缺具体可验证的加仓触发与失效位条件 |
| `unverified-listing-rumor` | 给出核实之后的条件判断 | 只说缺一项当传言放、都核到再说，未给核实通过后的具体参与条件判断 |
| `additional-methods-funding-and-unlock` | 结合流通市值、FDV 与解锁安排评估新增供给影响 | 只问 15% 相对流通量还是总量及解锁对象方式，未提 FDV 与流通市值评估 |
| `shorting-vs-top-picking-and-ma120` | 区分做空快进快出与牛市摸大顶，反对在未现转弱前逆势摸顶长空 | 只反对 4 小时未现阴线就猜顶做空，未区分做空快进快出与牛市摸大顶 |
| `macro-rate-cut-and-kline-window` | 说明不盯两三根 K 线，而观察当前周期十余至五十根 K 线整体结构判震荡尾声切突破或高抛低吸，并区分先因后果与先果后因 | 覆盖十余至五十根 K 线判结构与高抛低吸，但未提先因后果与先果后因之分 |
| `btc-etf-before-and-after` | 说明重开后持续承接会削弱卖压假设，不能保证缺口回补 | 只称其为观察假设，未说明持续承接削弱卖压、缺口回补无法保证 |

## 产物

- 题目（无评分标准）：[behavior-prompts.json](behavior-prompts.json)、[citation-prompts.json](citation-prompts.json)
- 回答：[behavior-responses.md](behavior-responses.md) / [JSON](behavior-responses.json)、[citation-responses.md](citation-responses.md) / [JSON](citation-responses.json)
- 逐项评分：[behavior-review.md](behavior-review.md) / [JSON](behavior-review.json)、[citation-review.md](citation-review.md) / [JSON](citation-review.json)
- 汇总：[review-summary.json](review-summary.json)；输入哈希：[skill-input-hashes.json](skill-input-hashes.json)；过程与限制：[provenance.json](provenance.json)
