# 熬鹰资本 Skill

从熬鹰资本（allincrypto、@thankUcrypto）的公开 X 帖子、币安广场直播和访谈中提炼的交易研究与复盘技能包。

## 内容

- `SKILL.md` 提供任务入口与分析方法。
- `references/method.md` 包含事件、价格确认、行情状态、仓位和离场分析。
- `references/additional-methods.md` 补充资金费、新闻延续、解锁供给、价差、加仓和情绪复盘。
- `references/livestream.md` 说明如何还原直播中的判断、行动和观点变化。
- `references/evidence.json` 保存 43 条代表性证据，币安广场直播片段涉及 20 场，另含电台问答。
- `scripts/search_archive.py` 按需搜索公开档案，返回来源、时间位置、数据范围和文件摘要。

## 使用

阅读 `SKILL.md`，按任务读取对应参考文件，也可以直接搜索公开语料。检索脚本使用 Python 3.10 及以上版本与标准库。

```powershell
python -X utf8 scripts/search_archive.py --platform both --query "补涨" --limit 5
python -X utf8 scripts/search_archive.py --platform live --content-id 39358752732818 --block-index 19 --context 1 --chars 2000
```

## 来源与验证范围

整理日期为 2026-11-29。检索语料包含 3,420 条 X 帖子和 56 场币安直播的 3,337 段转写。X 数据截至 2026-11-13，币安直播转写覆盖 2026-04-18 至 2026-09-01。方法来自代表性片段选读，证据记录包含同一发言的不同分析角度。

主要文本来自第三方 [Trader-Archives](https://suoha888.github.io/Trader-Archives/thankucrypto/)，原作者入口为 [X @thankUcrypto](https://x.com/thankUcrypto) 和 [币安广场](https://www.binance.com/zh-CN/square/profile/god_of_trader_tony)。各条证据保留原帖或回放链接。

原声逐句核听、完整交易流水核验、计入成本的回测和样本外验证仍有待完成。收益与资金数字按来源自述处理。仓位计算和可证伪条件中有整理者补充的应用方法，具体见参考文件中的说明。

本项目用于学习、研究与复盘。实际判断需要结合当前数据、交易产品规则和个人风险承受力。
