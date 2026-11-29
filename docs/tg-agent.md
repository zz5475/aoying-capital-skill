# 在 tg-agent 中使用

适用于提供 GitHub 导入、`load_skill` 和 `http_get` 工具的 tg-agent。当前技能名为 `aoying-capital`，版本为 v1.0.2。

## 从控制台导入

1. 打开 tg-agent 控制台并登录，进入“技能”页面。
2. 选择“GitHub 导入”。部分界面版本将这个入口放在“更多”菜单中。
3. 在技能来源输入下面的仓库简写。

   ```text
   zz5475/aoying-capital-skill
   ```

4. 点击“读取清单”，勾选 `aoying-capital`，点击“安装选中的 1 个”。
5. 回到已安装列表，确认技能处于启用状态。

完整仓库或技能子目录地址都可以作为来源。子目录地址如下。

```text
https://github.com/zz5475/aoying-capital-skill/tree/main/skills/aoying-capital
```

导入仓库或子目录会带上参考文件与脚本，并记录 GitHub 来源以支持更新。单个 SKILL.md 的 raw 或 blob 链接会导入该文件，完整参考内容也可按正文中的公开地址读取。

使用固定版本包时，可从 [v1.0.2 发行页](https://github.com/zz5475/aoying-capital-skill/releases/tag/v1.0.2)下载 ZIP，在技能页面选择“上传技能包”，读取清单后选择安装。通过 GitHub 导入的来源可用“检查更新”跟踪，上传 ZIP 的版本更新需要再次上传。

## Telegram 和微信里怎么问

先单独发送“技能”或“技能列表”，查看已启用的技能清单。调用时使用自然语言，明确要求读取 `aoying-capital`，随后说明分析对象与周期。

tg-agent 的首轮路由支持“按熬鹰思路复盘”“熬鹰直播复盘”“熬鹰关于补涨的观点”等明确请求，技能启用时会优先读取。明确要求不用该方法时遵从本轮要求，通用行情或投资问题继续按原有专项技能处理。

### 新闻与事件

```text
先读取 aoying-capital，按熬鹰资本的方法分析下面这条消息。
标的是 DOGE，交易场所为币安 USDT 永续，观察周期为未来 1—4 小时。
核对消息来源和时间，说明预期变化、价格反应、参与条件和逻辑失效条件。
我会接着发新闻链接和行情截图。
```

### 持仓检查

```text
先读取 aoying-capital，检查我这笔 ETH 多单的逻辑是否仍成立。
我会提供开仓理由、开仓时间、数量、成本、账户权益和最新图表。
分别评估继续持有、减仓、退出和加仓的条件，优先指出可能推翻原判断的证据。
```

### 币安直播复盘

```text
先读取 aoying-capital，复盘币安直播 39358752732818 的 01:02—01:13。
读取相关直播方法和已收录证据，按时间整理当时可知的信息、判断、动作及修改判断的原因。
附原回放链接、时间位置和转写核验状态。
```

如果要分析其他场次，提供回放链接、日期、关注时间段和可取得的文字材料。原声逐句核听、音视频转写与完整历史档案搜索依赖相应工具和材料，当前 tg-agent 的聊天工具可读取公开文本并联网查询。

## 方法和证据怎么读取

技能加载后，模型按任务选择交易方法、补充方法、直播处理或来源说明。当前 tg-agent 的 `load_skill` 读取 SKILL.md 正文，正文提供参考文件的公开基址，由 `http_get` 继续读取。

```text
https://raw.githubusercontent.com/zz5475/aoying-capital-skill/v1.0.2/skills/aoying-capital/references/method.md
```

长文件使用 `offset` 继续读取，或用 `find` 搜索具体标题。同一轮可复用工具的文档快照。需要复盘具体直播时，读取 [evidence.md](../skills/aoying-capital/references/evidence.md)，用证据 ID 或直播 ID 定位二级标题，保留该条完整 JSON 的日期、原链接、时间位置与核验状态。原始记录保存于 [evidence.json](../skills/aoying-capital/references/evidence.json)。

`scripts/search_archive.py` 提供完整 X 和币安转写检索，可在本地 Python 环境运行，具体命令见[仓库使用说明](../README.md)。

## 检查是否生效

- 控制台能看到 `aoying-capital` 且状态为启用。
- 明确要求读取技能后，工具记录中出现 `load_skill`，名称为 `aoying-capital`。
- 需要具体方法或来源时，工具记录中出现对应公开参考文件的 `http_get`。
- 回答包含材料时间、适用周期、判断依据、触发与失效条件，引用的历史观点带来源日期或直播时间位置。

Skill 引导分析与复盘，实际结果还取决于模型、即时数据、用户材料与当前工具能力。转写覆盖与核验范围见[来源说明](../skills/aoying-capital/references/sources.md)。
