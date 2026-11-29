# 熬鹰资本 Skill

基于熬鹰资本（allincrypto、@thankUcrypto）公开内容整理的中文交易研究与复盘 Skill，适合分析事件、市场反应、行情切换、仓位和离场条件。

当前版本为 **v1.0.2**，整理日期为 **2026-11-30**。采用 [Agent Skills](https://agentskills.io/specification) 目录格式，包含方法、来源证据和公开档案检索脚本。

[下载版本包](https://github.com/zz5475/aoying-capital-skill/releases/latest) · [直接查看技能](skills/aoying-capital/SKILL.md) · [调用示例](docs/examples.md) · [来源与验证范围](skills/aoying-capital/references/sources.md)

## tg-agent 使用

在控制台打开“技能”，选择“GitHub 导入”，填写 `zz5475/aoying-capital-skill`，读取清单后勾选 `aoying-capital` 并安装启用。Telegram 或微信中发送“先读取 aoying-capital，按熬鹰资本的方法分析我接下来发的材料”，随后发送新闻、行情图、持仓信息或直播转写。具体按钮、更新方式与聊天示例见 [tg-agent 使用说明](docs/tg-agent.md)。

技能支持通过网页工具读取公开参考文件，完整档案检索脚本可在有 Python 执行能力的环境使用。

## 能做什么

| 场景 | 提供的分析 |
| --- | --- |
| 事件交易 | 事件改变的预期、直接受影响标的、价格是否响应、机会何时失效 |
| 看盘与持仓 | 趋势或震荡、追突破或等待、当前成本下的退出条件 |
| 选币与轮动 | 龙头和补涨的条件、新闻延续、流通与解锁、深度与容量 |
| 风险计算 | 用给定风险预算估算头寸，计入费用和止损距离 |
| 直播复盘 | 发言前后条件、观点变化、操作顺序和可核对的时间位置 |
| 查原话 | 搜索 X 原帖与币安直播字幕，返回原链接及上下文 |

## 最快开始

### 临时使用

把仓库下载到普通项目目录，然后在能读取本地文件的 AI 工具中打开该目录。

```powershell
git clone https://github.com/zz5475/aoying-capital-skill.git
cd aoying-capital-skill
```

发送下面这段话即可开始。这样可以按本次任务读取技能文件。

```text
请阅读 skills/aoying-capital/SKILL.md，按其中的方法分析我接下来提供的材料，并按需读取 references。
先核对资料的时间和交易周期，把事实、推断、触发条件、失效条件和未知信息写清。
```

随后可以问“按熬鹰思路复盘这场直播”“这笔持仓的逻辑有没有失效”，或直接使用[完整示例](docs/examples.md)。

### 作为常用技能安装

下面的命令适用于提供 `gh skill` 子命令的 GitHub CLI，可先运行 `gh skill --help` 确认。安装动作由使用者选择执行。

```powershell
# 先预览内容
gh skill preview zz5475/aoying-capital-skill aoying-capital

# 为 Claude Code 安装到个人范围
gh skill install zz5475/aoying-capital-skill aoying-capital --agent claude-code --scope user

# 或为 Codex 安装到个人范围
gh skill install zz5475/aoying-capital-skill aoying-capital --agent codex --scope user
```

| 工具 | 安装后的显式调用 |
| --- | --- |
| Claude Code | `/aoying-capital 分析这笔交易的事件逻辑与失效条件` |
| Codex | `$aoying-capital 分析这笔交易的事件逻辑与失效条件` |

需要固定版本时，将技能名写为 `aoying-capital@v1.0.2`。默认安装范围由上面的 `--scope user` 明确指定，当前项目范围可改用 `--scope project`。

手动安装可从 [Releases](https://github.com/zz5475/aoying-capital-skill/releases/latest) 下载 ZIP，解压得到 `aoying-capital` 目录，然后按所用工具的技能文档放置。技能目录内直接包含 `SKILL.md`、独立使用说明 `README.md` 和调用示例，说明中的链接与命令从解压目录使用。

官方说明分别见 [Codex Skills](https://developers.openai.com/codex/skills/) 和 [Claude Code Skills](https://code.claude.com/docs/en/skills)。

### 在普通聊天工具中使用

下载版本包，将 `SKILL.md`、相关方法文件和 `references/evidence.json` 作为附件，要求模型按文件分析。具体附件能力以工具支持为准。文件读取、网络检索和脚本执行取决于当前工具权限，缺少实时数据时提供你自己的行情或新闻材料。

## 建议提供哪些信息

看盘或评估持仓时，提供币种、交易场所、现货或合约、计划周期和材料时间。计算仓位还需要账户权益、入场价、失效或止损价、最大可接受亏损，以及预计费用。已有持仓加上方向、数量和成本。

直播复盘时，提供回放链接或日期、关注的时间段，以及想检查的操作。相关资料不足时，结果应说明缺口并给出条件判断。

## 单独检索公开语料

需要 **Python 3.10 及以上版本**和网络连接。脚本只使用 Python 标准库。以下命令从仓库根目录执行，每条命令单独运行。

```powershell
# 同时检索 X 和币安直播
python -X utf8 skills/aoying-capital/scripts/search_archive.py --platform both --query "补涨" --limit 5

# 从指定日期开始搜索
python -X utf8 skills/aoying-capital/scripts/search_archive.py --platform x --query "止损" --since 2025-01-01 --limit 5

# 读取某段直播及其前后一段
python -X utf8 skills/aoying-capital/scripts/search_archive.py --platform live --content-id 39358752732818 --block-index 19 --context 1 --chars 2000
```

Windows 使用 `py` 启动器时，将命令开头的 `python` 换成 `py -3`。

返回的 JSON 包含来源链接、日期、直播时间位置、摘录、数据集实际范围和 SHA-256。`complete` 为 `false` 时，查看 `errors` 了解缺失来源。`chars` 控制每段摘录长度，完整阅读时参考 `text_chars_total`。

## 文件结构

```text
aoying-capital-skill/
├── README.md
├── LICENSE
├── NOTICE.md
├── docs/
│   ├── examples.md
│   └── tg-agent.md
├── tests/
│   ├── test_search_archive.py
│   └── behavior_cases.json
└── skills/
    └── aoying-capital/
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

## 更新与卸载

克隆方式可在仓库目录运行 `git pull --ff-only`。通过 GitHub CLI 安装的技能，可用 `gh skill update` 按交互提示更新。

卸载时先定位安装工具显示的技能路径，再移除其中的 `aoying-capital` 目录。临时使用时结束对应任务即可，手动安装的位置按使用者所选目录处理。

## 验证

```powershell
# 标准格式检查，需要 GitHub CLI 的 skill 子命令
gh skill publish --dry-run

# 检索行为回归，无需联网
python -B -m unittest discover -s tests -v
```

已检查技能目录与名称、引用和相对链接，并验证检索上下文、数据源失败处理与镜像回退。

真实回答评估场景保存在 `tests/behavior_cases.json`，覆盖旧消息、持仓参数缺失、历史杠杆观点差异、上币传言和完整直播证据读取。运行实际模型后，按文件中的语义标准检查回答、工具调用和出处。

## 来源、覆盖与限制

本版检索语料含 **3,420 条 X 帖子**和 **56 场币安直播的 3,337 段转写**。X 数据截至 **2026-11-13**，直播转写覆盖 **2026-04-18 至 2026-09-01**。本版提炼了 **46 条代表性证据**，涉及 **20 场币安直播**，另含币安华语电台问答。

主要语料来自第三方 [Trader-Archives](https://suoha888.github.io/Trader-Archives/thankucrypto/)，原作者入口为 [X @thankUcrypto](https://x.com/thankUcrypto) 和 [币安广场](https://www.binance.com/zh-CN/square/profile/god_of_trader_tony)。证据索引保存原帖或回放链接，直播条目附时间位置与核验状态。

原声逐句核听、完整交易流水核验、计入成本的回测和样本外验证仍有待完成。同一片段可能提供多个证据角度，证据条数需要结合独立交易数量理解。金额、收益和历史经验按来源自述处理，仓位计算和部分应用条件由整理者补充。

本项目用于学习、研究与复盘。当前分析需结合即时数据、具体产品规则和个人风险承受力。

## 许可

本仓库原创代码与整理文档采用 MIT 许可，作者署名为 GitHub 账号 `zz5475`。引用的公开内容、人物名称和外部数据的权利归相应权利人，具体见 [NOTICE.md](NOTICE.md)。
