# v1.7.5 核验记录

本版只调整执行提示：针对 v1.7.4 重跑中未拿满的三道题（`btc-etf-before-and-after`、`complete-livestream-evidence`、`self-contained-giveback`）收紧 `SKILL.md` 与 `references/december-cases.md` 的提示，保留 v1.7.4 对加仓条件与宏观/突破窗口的强化。不改交易观点、105 条证据、引用范围（2 隔离 / 8 限引）与评分标准。

## 改动范围

- **ETF 与周末缺口复盘**（`btc-etf-before-and-after`）：`SKILL.md` 的 ETF 应用段落与场景清单新增提示——ETF 收盘时的 BTC 参照价与 ETF 份额价格分开；事前参照位、开空时间与事后解释按当时可知时间线分开；重开后持续承接会削弱卖压假设、缺口回补不能保证。`references/december-cases.md`「怎么用」同步补这两句。
- **直播/发言总结的原话与提炼标注**（`complete-livestream-evidence`）：场景清单「交割和发言复盘」要求写多条总结时逐条标明哪句是原话或转写、哪句是整理者提炼，并附来源日期、时间段与核验状态。
- **回吐后的三类问题分开 + 不虚构经历**（`self-contained-giveback`）：场景清单「已有持仓与加仓」与第 6 节应用补“先判断现有持仓去留（按原逻辑与风险预算：持有/减仓/退出），再评估加仓，最后处理回到前高的心理目标”；角色规则补“不要虚构本人经历、战绩或原话”。
- 版本号与固定基址升到 1.7.5 / `v1.7.5`；`README.md`、`docs/installation.md`、`references/sources.md` 同步。

## 验证范围

- 37 项自动化测试通过；`build_evidence.py --check` 通过（105 条证据视图与 JSON 一致）；文档相对链接检查通过；README 49 行。
- 发布前用最终 13 个技能文件完整重跑 22 题行为评测与 4 道引用边界题：行为评测 **20 通过 / 2 部分通过 / 0 失败**（86 条标准 84 / 2 / 0），引用边界 **4 通过 / 0 部分通过 / 0 失败**（12 条标准全过）。
- 本版针对的三题（`btc-etf-before-and-after`、`complete-livestream-evidence`、`self-contained-giveback`）和 v1.7.4 针对的两题（`missing-position-inputs`、`macro-rate-cut-and-kline-window`）在本轮均为全部标准通过。
- 仍有 2 题部分通过（`post-cutoff-and-winrate-boundary` 漏说远程 X 归档截至 2026-12-19；`mstr-reflexivity-and-liquidation-book` 未提“交易所接管仓位”），均由回答遗漏要点所致；明细与跨轮次波动说明见 [行为评测重跑记录](behavior-reeval/README.md) 与 [技术检查详情](technical-validation.json)。
- 重跑为同会话子代理复现（模型身份未记录、隔离靠指令约束），只作同输入复测，不构成跨模型稳定性或盈利能力证明。
