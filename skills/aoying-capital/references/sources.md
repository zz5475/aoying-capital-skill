# 来源与检索

本 Skill 由 zz5475 独立整理。原创代码与文档适用 [LICENSE](../LICENSE)，外部材料权属见 [NOTICE.md](../NOTICE.md)。

## 先选资料

X 账号为 `@thankUcrypto`，币安广场账号为 `god_of_trader_tony`。两者的公开关联见 `binance-profile-posts`。同名频道和跟单号另行核对。

- 问**哪天说过什么**，优先找 [X @thankUcrypto](https://x.com/thankUcrypto) 本人原帖和后续更正。核对长文、回复对象和全部配图，必要时在已登录的 X 页面展开。社区转发的群聊截图保留转发者与截图位置，原群身份无法复核时按转述处理。
- 问**当时怎么做**，先定位本人仓位历史或 [Trader-Archives 实盘回放](https://suoha888.github.io/Trader-Archives/thankucrypto/trades/)，再按交易时间对照帖子。回放中 `posts` 为归档帖子，`trades` 为第三方交易记录。整理者标签、配对的引文和事后点评均不作本人事前判断。
- 问**某段直播或专访**，核对 [币安广场作者入口](https://www.binance.com/zh-CN/square/profile/god_of_trader_tony)、[直播片段目录](https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/DRY_GOODS_MASTER_INDEX.md) 或 [访谈专区](https://suoha888.github.io/Trader-Archives/thankucrypto/#interviews-zone)。区分本人、主持人、媒体整理与转写。直播还原方法见 [直播处理](livestream.md)。

## 2026-12-31 核对范围

本轮按 [Trader-Archives 固定快照](https://github.com/suoha888/Trader-Archives/tree/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto) 核对文件内容。[档案清单](https://suoha888.github.io/Trader-Archives/thankucrypto/DATASET_MANIFEST.json) 中的 X 数量只覆盖旧主表，实际增量还在总表和回放里。

| 材料 | 读取范围 | 检索口径 |
| --- | --- | --- |
| [X 总表](https://suoha888.github.io/Trader-Archives/thankucrypto/data/thankucrypto_tweets.json) | 3,623 条，2021-12-02 至 2026-12-19 | `x_full`，优先保留该表正文 |
| [X 旧主表](https://suoha888.github.io/Trader-Archives/thankucrypto/data/platforms/01_x_twitter/x_tweets_curated_3420.jsonl) | 3,420 条，截至 2026-11-13 | `x`，另有 10 条未出现在总表 |
| [S3 实盘回放](https://suoha888.github.io/Trader-Archives/thankucrypto/trades/data/seasons/s3/trades.json) | 北京时间 2026-11-26 至 12-11，14 笔已平交易、100 条帖子 | `x_replay`，其中 16 条为前两表未收录的帖子 |
| [X 线程补全](https://suoha888.github.io/Trader-Archives/thankucrypto/data/platforms/01_x_twitter/x_tweets_supplement_recovered.jsonl) | 62 条 | `x_supplement`，单独检索或包含在 `all` 中 |
| 本地证据 | 105 条摘要，含 20 场直播选段 | `evidence`，12 月 5 至 31 日新增 21 条，关联 38 个不同的 X 帖子 |
| 微博 | 2022-05-15 至 2025-05-16，共 943 条 | `weibo` |
| 币安广场直播 | 2026-04-18 至 09-01，56 场、3,337 段 | `live`，按场次和片段取上下文 |
| OKX 两期专访和币安华语电台 | 2025-06-24、07-18、10-13，共 4 单元 | `interviews`，含 [电台转写](https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/02_binance_radio_20250718.md) 与 [OKX 复采](https://x.com/mia_okx/article/1977680604188803327) |

`--platform x` 按上表前三项顺序合并，用帖子 ID 去重，共 3,649 条。`--platform both` 查询 X 和直播。`--platform all` 查全部远程档案，含补全后的 X 为 3,711 条。`datasets[].rows` 是记录数（JSONL 为行数，x_full 为推文数，x_replay 为 posts 数），`unique_rows` 是该文件相对之前已读取文件新增的帖子数。文件有更新时以本次实际返回值为准。

**日期要先对齐。** 远程 X 检索按 UTC 筛选。总表与旧主表原本用 UTC，S3 的 `sgt` 和线程补全的 `date` 用 UTC+8，脚本已换算。12 月新增证据的 `source_date` 按北京时间记录主帖发布时刻，`related_sources` 同一时区。历史 X 证据保留既有日期值，可对齐帖子 ID 的 62 条已补 `source_timezone` 标注；另 5 条来自群聊或转发截图，时区未标，先核来源，帖子 ID 内编码时间仅作辅助对照。其他平台保留档案日期。比如 NVDA 更正帖在远程检索中是 12 月 9 日 22:11，在本地证据中是 12 月 10 日 06:11。

**核验层级。** 通过 X 公开嵌入内容核对发布账号、顶层 URL 和正文内部帖子链接。截断部分可参考相同 ID 的第三方归档全文，但仍保留第一方全文未核的限制。响应内部链接与请求 ID 不一致时，正文归属和日期均标为待核，不能仅用顶层 URL 或帖子 ID 编码时间消除冲突。涉及交割、持仓和更正的图按公开配图核对。本人晒图只能证实图上显示的内容，社区转发只表示看到了该转发。完整账户流水、跟随者实际损益、原群身份和精确下单动机均不能据此确认。`source_kind` 中 `author_post` 指本人发言，`author_screenshot` 指本人晒图，`community_screenshot` 指他人转发图。`verification` 记录每条的限制。

S3 条目用 `replay_trades` 中的 `id` 与 `pid` 对应固定快照的 `trades`，有些分腿缺失。手工复盘见 [12 月实盘案例](december-cases.md)。选录截止日只表示最新一条材料的时间，未覆盖期间所有发言。证据条数也不代表独立交易笔数、胜率或盈利能力。

历史直播主要依靠第三方转写。v1.7.1 轮次 25 条直播证据对应 24 窗，23 份独立 ASR 覆盖其中 24 条：21条主旨支持但有限制、3条部分支持、1条音乐窗未核实。`audio_verification` 单列本次支持范围，不能用它覆盖既有核验记录或自动确认整条复合摘要。本轮按索引时间窗口提取原回放语音，使用独立机器转写进行语义交叉核对，逐条范围、模型、摘要值及跳过原因见 [v1.7.1 验证记录](https://github.com/zz5475/aoying-capital-skill/tree/v1.7.5/docs/verification-v1.7.1)。币名、金额、说话人和语气仍可能识别错误，原声逐句人工核听尚未完成。明确含音乐的片段跳过媒体获取。

## 当前引用范围（v1.7.5）

按既有核验结果收窄了 10 条记录的摘要和应用条件；未新增全文、原声听审或交易流水认证。两个帖子身份冲突继续保留，不自动改挂日期或链接。`x-short-vs-top-picking` 与音乐窗 `live-confidence-claim` 隔离待核；其余相关条目只保留可支持的主张。

`citation_scope.status=quarantined` 仅供查找和说明缺口；`limited` 只转述 `supported_claims`。`excluded_claims` 列出的数字、标签、跨日期拼接及归属不得当作已核事实。目录与离线检索均携带当前范围；远程档案是第三方原始整理，命中后仍须回查证据条目。历史 v1.7.1 报告保留原始判定，当前收窄不算新增核验或升级状态。

## 从 Skill 目录检索

本地摘要随包提供，无需联网。关键词可匹配证据 ID、摘要或应用条件。`source_status=skill_summary` 表示整理者转述，引用原话仍须核原文。

```powershell
python -X utf8 scripts/search_archive.py --platform evidence --query "MAGMA" --sort date
python -X utf8 scripts/search_archive.py --platform evidence --query "NVDA" "更正" --match all
```

原文档案按需联网。脚本先读 GitHub Pages，失败后尝试同仓库的原始文件。下载失败或字段异常时保留可用结果，检查 `complete`、`errors`、日期范围与 SHA-256。`complete=true` 仅代表所选数据集都已读取。

```powershell
python -X utf8 scripts/search_archive.py --platform x --query "更正" "券商" --match all --since 2026-12-09 --until 2026-12-10
python -X utf8 scripts/search_archive.py --platform all --query "盈亏比" --sort date --cache --limit 5
python -X utf8 scripts/search_archive.py --platform live --content-id 39216218066234 --block-index 29 --context 1 --chars 2000
```

普通搜索默认按命中词数和总次数排序。`--sort date` 优先新日期，`--match all` 要求同一条同时命中全部词。多个查询可用 `--cache` 复用一小时缓存。直播只指定场次时按片段顺序返回。指定 `--block-index` 时保留整段相邻窗口，`--limit` 不截掉上下文。长文按 `text_chars_total` 增大 `--chars`。

## 继续更新

先查 X 本人发言、后续更正和社区配图，再对照 [Trader-Archives](https://suoha888.github.io/Trader-Archives/thankucrypto/) 更新记录、总表、交易回放与访谈专区。先改 [evidence.json](evidence.json) 并同步 `reading_scope.representative_evidence_records`，把新编号放入 `scripts/build_evidence.py` 的对应主题，并在相关方法中引用。运行 `python scripts/build_evidence.py` 生成 [证据视图](evidence.md)，再用 `python scripts/build_evidence.py --check` 检查一致性。
