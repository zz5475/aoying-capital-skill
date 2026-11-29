# 熬鹰资本 Skill

用熬鹰资本的交易思路，分析你眼前的新闻、行情和持仓。

从熬鹰资本（allincrypto、@thankUcrypto）的公开 X 发言、币安直播转写与访谈中，提炼事件预期、价格确认、强弱选择、仓位和操作节奏。核心判断框架直接包含在 SKILL.md 中，安装后即可围绕你提供的材料讨论。

**6 个核心模型 · 8 条判断规则 · 46 条代表性证据**

[查看核心 Skill](skills/aoying-capital/SKILL.md) · [下载 v1.1.0](https://github.com/zz5475/aoying-capital-skill/releases/tag/v1.1.0) · [更多提问示例](docs/examples.md) · [来源与核验范围](skills/aoying-capital/references/sources.md)

## 效果示例

以下对话由整理者编写，用于展示应用方式。情境均为假设，回答属于方法应用，原话与历史案例可另查证据索引。

### 消息出来了，还能追吗

**你**　某币出了利好，已经拉了一波，现在追是不是晚了？我只打算做日内，还没查新闻和行情。

**熬鹰视角**　先把这条消息的发布时间和原始出处找出来，再看第一波之后还有没有资金接。你现在只知道它涨过，这还判断不了下一段。

日内就看日内的证据。消息改变了什么预期，当前还有谁会继续买，回落后有没有承接。如果价格把消息带来的涨幅都吃回去了，原来的延续判断就要重新检查。

先把新闻链接、币种和带时间的图发来，参与条件才能落到具体盘面上。

### 龙头已经涨了，买没涨的行不行

**你**　假设板块龙头持续上涨，另外一个币还没动。我想买它等补涨。

**熬鹰视角**　先找它启动的理由。它跟这次事件有什么直接关系，资金有没有流过来，成交和承接有没有变化？光是落后，证据还少一层。

熬鹰早期谈过 ETH 强势后的补涨，后来也总结过补涨失败、转向独立逻辑和最强标的的经验。应用到这笔交易，就要同时检查龙头是否保持强势、候选币是否真正启动、你的位置还有多少可接受的风险。

候选币没有反应时，可以等它给证据。板块开始走弱时，补涨的前提也要重审。

### 浮盈回吐，想加一笔赚回来

**你**　假设我刚把一大段浮盈吐回去，现在特别想加仓做回来。

**熬鹰视角**　先停下来检查这笔加仓的理由。你新看到了什么，原来的判断哪里得到加强？账户之前赚到过多少，单独放进复盘里看。

现有持仓能不能继续拿，新增仓位值不值得开，要各自说清楚。把当前权益、持仓、准备退出的位置和剩余能承受的亏损摆出来，再算加仓后的总风险。

如果眼下能说清的只有想回到账户前高，就先等一个能解释的新机会。

## 安装与使用

在提供 Node.js 与 npx 的终端中运行下面的命令，按提示选择你使用的 AI 工具。

```bash
npx skills add zz5475/aoying-capital-skill --skill aoying-capital
```

安装完成后，在支持技能调用的聊天中发送下面任意一种表达，随后提供材料。实际技能选择方式以所用工具为准。

```text
按熬鹰资本的思路分析这条消息
用熬鹰的方法看看我这笔持仓
从熬鹰视角比较龙头和补涨
按熬鹰思路复盘这场币安直播
```

已有本地仓库时，也可以直接要求 AI 读取 `skills/aoying-capital/SKILL.md`。普通聊天工具支持附件时，可以上传 SKILL.md 和本次分析需要的参考材料。

手动安装可下载发行页的 ZIP，解压得到 `aoying-capital` 文件夹，放入所用工具支持的技能目录。包内 README 和示例按解压目录编写。

## 蒸馏了什么

| 核心模型 | 应用时检查什么 |
| --- | --- |
| 事件与预期 | 事件改变了什么，谁会因此买卖，预期何时兑现或消退 |
| 价格确认与修正 | 盘面有没有响应，预期落空后如何修正持仓 |
| 行情状态与时效 | 趋势、震荡或过渡分别允许什么节奏，机会还能持续多久 |
| 强势标的与可成交性 | 独立驱动、相对强度、资金外溢、深度与交易容量 |
| 风险预算与动态离场 | 这笔交易能承受多少损失，什么证据要求减仓或退出 |
| 情绪与操作节奏 | 下一次操作有何新增依据，浮盈回吐和追单冲动如何影响执行 |

8 条判断规则将这些模型落实到分析中，包括直接关联事件、验证延续、检查补涨条件、独立判断反手、重算加仓风险和等待新的交易理由。完整规则、适用条件、观点差异与表达方式见 [SKILL.md](skills/aoying-capital/SKILL.md)。

表达上采用直接、口语化、先判断再解释的方式，围绕眼前材料说明条件，允许承认未知和修正判断。涉及历史发言时使用来源归因，示例回答标明整理者的应用。

## 适合问什么

| 场景 | 可以直接问 |
| --- | --- |
| 新闻与事件 | 这条消息改变了什么预期，当前还有什么参与条件 |
| 选币与轮动 | 龙头和补涨各自的证据够不够，哪个更容易实际成交 |
| 已有持仓 | 入场理由还成立吗，加仓需要什么新增证据 |
| 风险计算 | 按我给的权益、止损和最大亏损，计算头寸上限 |
| 操作复盘 | 我为什么在浮盈回吐后连续下单，哪些步骤该调整 |
| 直播与原话 | 这一段当时知道什么，后来为什么改判断，出处在哪里 |

看盘时提供币种、交易场所、现货或合约、交易周期和资料时间。持仓分析加上方向、数量、成本与原入场理由。计算仓位需要当前权益、入场与退出价格、最大可接受亏损、费用和预计滑点。信息不足时先给条件分析，数值保留待核实。

## 可选的原文检索

查询历史原话、比较观点变化或复盘指定直播时，可按需读取[来源说明](skills/aoying-capital/references/sources.md)和[完整证据视图](skills/aoying-capital/references/evidence.md)。只有网页读取能力的环境，可使用 SKILL.md 中的固定版本参考地址。

支持 Python 3.10 及以上版本与网络访问时，可在仓库根目录运行标准库脚本。

```powershell
python -X utf8 skills/aoying-capital/scripts/search_archive.py --platform both --query "补涨" --limit 5

python -X utf8 skills/aoying-capital/scripts/search_archive.py --platform live --content-id 39358752732818 --block-index 19 --context 1 --chars 2000
```

结果带日期、原链接、直播时间位置与数据集范围。`complete` 为 `false` 时查看 `errors`，按实际成功读取的范围解释结果。Windows 使用 `py` 启动器时，将 `python` 换成 `py -3`。

## 素材与核验范围

**v1.1.0，整理于 2026-11-30。** 检索档案包含 3,420 条 X 帖子、56 场币安直播的 3,337 段转写。X 覆盖至 2026-11-13，直播转写覆盖 2026-04-18 至 2026-09-01。当前 46 条代表性证据涉及 20 场直播，另含 X 与币安华语电台材料。选读范围和档案总量分别记录。

主要文本档案来自 [Trader-Archives](https://suoha888.github.io/Trader-Archives/thankucrypto/)，原作者入口为 [X @thankUcrypto](https://x.com/thankUcrypto) 和[币安广场](https://www.binance.com/zh-CN/square/profile/god_of_trader_tony)。证据保留来源日期、原链接、发言时间位置与核验状态。

直播材料主要采用第三方转写。已有一个 90 秒片段完成独立机器转写交叉对照，原声逐句人工核听仍待补充。币名、数字、否定词及说话人归属需要结合上下文核对。

历史收益和资金规模按来源自述处理。完整交易流水核验、计入成本的回测及样本外验证仍待补充。风险计算公式与部分执行条件属于整理者补充，具体行情判断需要当时的数据和个人风险参数。本人最新观点须另查公开来源。

## 仓库结构

```text
aoying-capital-skill/
├── README.md
├── LICENSE
├── NOTICE.md
├── docs/examples.md
├── tests/
│   ├── test_search_archive.py
│   └── behavior_cases.json
└── skills/aoying-capital/
    ├── SKILL.md
    ├── LICENSE
    ├── NOTICE.md
    ├── agents/openai.yaml
    ├── references/
    │   ├── method.md
    │   ├── additional-methods.md
    │   ├── livestream.md
    │   ├── sources.md
    │   ├── evidence.json
    │   └── evidence.md
    └── scripts/
        ├── search_archive.py
        └── build_evidence.py
```

## 更新与开发检查

通过 skills CLI 安装后，可运行 `npx skills update aoying-capital` 更新，或用 `npx skills remove aoying-capital` 按提示卸载。克隆仓库可运行 `git pull --ff-only`，手动安装可用新版 ZIP 更新文件。

```powershell
python -B -m unittest discover -s tests -v
python -B skills/aoying-capital/scripts/build_evidence.py --check
gh skill publish --dry-run
```

回归测试检查检索上下文、字段校验、镜像回退、证据索引和文档链接。实际回答的评估场景与检查标准见 `tests/behavior_cases.json`，需结合模型输出核对判断与引用。

## 致谢与许可

公开内容索引感谢 Trader-Archives 整理者。展示与组织方式参考 [maoxuan-skill](https://github.com/leezythu/maoxuan-skill) 和 [tong-jincheng-skill](https://github.com/hotcoffeeshake/tong-jincheng-skill)，本仓库的模型与案例根据熬鹰资本材料独立整理。

原创代码与整理文档采用 MIT 许可，署名为 GitHub 账号 `zz5475`。第三方内容的权利与归属见 [NOTICE.md](NOTICE.md)。
