# 证据索引

每个二级标题对应一条完整证据，包含证据编号、来源日期，直播条目另含直播 ID。网页工具可用 find 定位标题，随后读取完整 JSON 条目。原始记录见 [evidence.json](evidence.json)。标有 UTC 或 UTC+8 的条目分别按该时区标注主帖发布时间，截图转发条目保留来源日期；成交时间另见条目正文。引用前读取 citation_scope、verification 和适用的 audio_verification。【隔离待核】只作查找线索，【限可支持范围】只转述 supported_claims；excluded_claims 不作已核事实。

## 主题分组索引

- **事件预期与消息延续**：`x-event-cycle`、`x-tsla-doge`、`live-direct-event`、`live-event-timing`、`radio-news-continuation`、`live-listing-conditions`、`live-session-pattern`、`x-data-day-cross-asset-exit`、`x-weekend-and-catchup-drop`、`x-nvda-peer-earnings-preprice`、`x-nvda-leadership-and-sentiment`、`live-earnings-prepriced-and-fees`、`x-asian-session-preprice`、`x-merger-relative-winner`、`interview-okx1-kline-and-event-decay`、`radio-macro-coefficient-and-entry`、`x-mstr-credit-and-satoshi-paradox`、`x-pre-event-front-run-and-broker-ls`、`x-etf-reopen-inventory`、`x-short-catalyst-timeframe`

- **价格确认、行情状态与止损离场**：`x-rightside-reversal`、`x-t0-correction`、`x-low-volatility`、`live-dynamic-exit`、`live-stop-without-reverse`、`live-withdraw-stop`、`live-wide-stop`、`live-confidence-claim`、`x-regime-and-cost-basis`、`radio-judgment-components`、`x-short-vs-top-picking`、`x-no-short-without-weakness`、`x-ath-staggered-tp`、`x-cycle-ma120-discipline`、`weibo-chart-outside-work`、`x-kline-probability-and-edge`、`x-wlfi-spiral-liquidation-short`、`x-evolution-and-leverage-diagnosis`、`x-event-bottom-and-breadth`、`x-nvda-stop-and-conviction`、`x-btc-target-versus-exit`

- **强势标的、补涨演变与板块强弱**：`x-catchup-conditional`、`x-catchup-expiry`、`x-catchup-revision`、`live-strongest`、`live-sector-weakness`、`x-path-dependence-and-ceiling`、`x-nvda-chip-cost-basis-dip`、`x-kol-filter-no-traders`、`interview-okx1-listing-and-smallcap-path`、`x-zec-strength-and-capacity`、`x-zec-exit-ant-switch`

- **盘口深度、产品口径、资金费与估值供给**：`x-spot-futures-pricing`、`live-depth-and-instrument`、`live-hedged-short`、`live-funding-interpretation`、`live-funding-premium-context`、`live-stale-close-premium`、`x-exchange-data-fields`、`live-execution-costs`、`x-price-versus-supply`、`live-supply-metric-check`、`x-new-token-conditions`、`live-capacity-refusal`、`x-capacity-and-influence`、`x-long-short-ratio-squeeze`、`weibo-negative-basis-and-tiering`、`x-cross-exchange-transfer-friction`、`radio-batch-vs-allin`、`x-grid-black-swan-risk`、`x-msci-cross-market-pitfall`、`radio-follower-liquidity-ethics`、`x-liquidation-orderbook-shorting`、`x-position-ratio-by-price`、`x-nvda-spread-correction`、`x-order-size-breakeven`、`x-magma-premium-and-funding`、`x-hedge-leg-break`

- **杠杆倍数、风险预算与成本盈亏**：`x-risk-budget`、`x-low-leverage-origin`、`x-low-leverage-trade-review`、`x-challenge-account-start`、`live-leverage-reference`、`live-pyramiding-loss-review`、`live-breakeven-net-loss`、`binance-profile-posts`、`interview-okx-ev-and-capital`、`radio-compound-vs-rolling`、`x-a9-qqq-allocation`、`interview-okx2-top-traders-and-sense`、`x-qqq-grid-and-wealth-cap`、`x-ant-reduction-and-collateral`、`x-leverage-switch-and-notional`、`x-copy-loss-denominators`、`x-ant-second-stop`、`x-custody-and-recovery`

- **情绪控制、浮盈回吐与利润出金**：`live-giveback-urge`、`live-withdraw-profit`、`x-withdraw-and-drawdown`、`x-position-bias-and-positioning`、`x-ant-short-drawdown-counterexample`、`x-btc-reentry-after-stop`、`x-zec-wrong-account`、`x-magma-round-trips`、`x-magma-attention-budget`

## 主题目录

- `x-event-cycle` [2025-12-07 · X] 事件开始和结束决定持仓周期，叙事与交易数据是判断依据。

- `x-tsla-doge` [2025-06-06 · X] 描述特斯拉先响应事件而 DOGE 滞后的跨市场交易机会。

- `x-rightside-reversal` [2026-09-18 · X] 原看空预期落空，观察到利空不跌与突破后平空转多。

- `x-t0-correction` [2026-08-02 · X] 强调根据新信息和走法及时纠错，并独立承担盈亏。

- `x-low-volatility` [2026-10-01 · X] 低波动且新叙事不足时缩小风险敞口、降低杠杆并出金。

- `x-catchup-conditional` [2025-05-14 · X] ETH 保持强势、题材轮动与候选币启动共同构成补涨理由。

- `x-catchup-expiry` [2025-05-18 · X] 补涨需要盘面与时效，落后币一轮反弹可能就是顶部。

- `x-catchup-revision` [2025-07-17 · X] 总结多次补涨失败后倾向有独立事件逻辑或最强标的。

- `x-spot-futures-pricing` [2025-05-21 · X] 现货和合约价差会影响均线价与挂单成交。

- `x-risk-budget` [2025-04-14 · X] 开单前思考止损方案，场外保留资金并警惕扛单上头。

- `x-withdraw-and-drawdown` [2025-10-12 · X] 自述高风险交易的快速盈利与大回撤，强调场外留存。

- `x-capacity-and-influence` [2025-06-24 · X] 资金规模、跟随者及项目方关注会改变小币交易的执行环境。

- `live-direct-event` [2026-05-27 · 直播 40946255461841] 选择更直接受事件影响的产品，并按周期解释跨市场相关性。

- `live-event-timing` [2026-06-11 · 直播 41611202299746] 事件逻辑下的入场时机包括时间节点与价格位置。

- `live-dynamic-exit` [2026-04-18 · 直播 39216218066234] 走法、关键均线或起涨结构变差时可能提前调整和退出。

- `live-strongest` [2026-04-22 · 直播 39388978994489] ETH 相对偏弱时提出直接交易更强的 BTC。

- `live-sector-weakness` [2026-05-28 · 直播 40985038843201] 行业整体走弱时重新评估强势标的能否维持独立强度。

- `live-depth-and-instrument` [2026-06-26 · 直播 42269917709001] 对事件有判断后，仍按盘前深度选择可执行产品。

- `live-hedged-short` [2026-05-21 · 直播 40692076754817] 讨论大量现货对应的空单套保，反对仅凭空仓推断挤空。

- `live-leverage-reference` [2026-04-19 · 直播 39248159879994] 以初始本金和增长后的账户分别解释同一头寸的杠杆。

- `live-withdraw-stop` [2026-04-19 · 直播 39262229307705] 讨论撤掉止损、因多次扛回而形成习惯的风险。

- `live-wide-stop` [2026-04-19 · 直播 39262229307705] 【限可支持范围】机器转写支持该窗口讨论较宽止损及将止损放在新高附近。

- `live-confidence-claim` [2026-05-06 · 直播 40008408301273] 【隔离待核】第三方字幕记录的强烈交易表态未获原声核验；音乐标记窗口已跳过，本条隔离待核。

- `live-withdraw-profit` [2026-06-04 · 直播 41287044119961] 建议跟单获利后将资金移出，并说明在途头寸影响转出。

- `live-stop-without-reverse` [2026-04-22 · 直播 39388978994489] 该段 ETH 交易止损后明确没有立即反手。

- `live-funding-interpretation` [2026-04-24 · 直播 39476854774546] 以特定币种解释资金费符号与多空人数的关系需要核对。

- `live-execution-costs` [2026-05-27 · 直播 40946255461841] 【限可支持范围】机器转写支持比较不同交易产品的开平仓成本及其对交易的影响。

- `binance-profile-posts` [2026-11-29 · 广场] 官方主页显示本人交易与资金规模评论，以及多场直播入口。

- `live-funding-premium-context` [2026-04-23 · 直播 39430681328297] 讨论跨所报价、汇率和现货指数溢价与资金费的关系。

- `live-supply-metric-check` [2026-05-05 · 直播 39973478185177] 交叉比较流通市值与完全稀释估值，同时讨论解锁事件。

- `live-session-pattern` [2026-05-27 · 直播 40962162042226] 在几个交易日的观察基础上利用特定时段的相对弱势。

- `live-stale-close-premium` [2026-06-02 · 直播 41223253330586] 比较美股夜盘现价、旧收盘价、代币化现货及合约报价。

- `live-giveback-urge` [2026-04-21 · 直播 39358752732818] 描述大额浮盈回吐后想赚回账户前高的冲动，最后等待理由更清楚的机会。

- `live-pyramiding-loss-review` [2026-04-25 · 直播 39535744974258] 同段回顾盈利扩仓与ETH加仓提高杠杆后较大止损。

- `live-breakeven-net-loss` [2026-04-21 · 直播 39340302818737] 【限可支持范围】机器转写支持该窗口报告某笔交易仍有亏损；保本止损的准确标签待核。

- `live-listing-conditions` [2026-04-21 · 直播 39345637060929] 讨论交易所上币事件在不同筹码与市值条件下的表现差异。

- `live-capacity-refusal` [2026-04-25 · 直播 39535744974258] 认为自身头寸占总持仓比例较高而放弃交易，并评估起涨点附近的支撑。

- `x-exchange-data-fields` [2024-07-13 · X] 强调手续费、资金费、标记价、最新价和订单触发口径的基础知识。

- `x-price-versus-supply` [2025-04-02 · X] 指出低流通代币的价格跌幅与流通市值变化可能显著不同。

- `x-new-token-conditions` [2025-05-16 · X] NXPC案例同时包含估值供给风险、横盘行为和跌破后的退出条件。

- `x-regime-and-cost-basis` [2025-12-18 · X] 趋势与震荡期待不同利润空间，成本、杠杆和资金规模共同影响退出。

- `radio-news-continuation` [2025-07-18 · 电台] 新闻后是否存在第二波取决于行情和后续买盘承接，其他阶段追入可能被套。

- `radio-judgment-components` [2025-07-18 · 电台] 建议尽量将盘感拆为形态、指标和当时达到的具体买入条件。

- `x-low-leverage-origin` [2024-07-10 · X] 【限可支持范围】2024年可见段落表达对一倍以上杠杆的负面判断，并强调独立决策。

- `x-low-leverage-trade-review` [2025-03-11 · X] 【限可支持范围】2025年可见回顾谈及行情热点、资金增长与超高杠杆；收益未经独立验证。

- `x-challenge-account-start` [2026-04-18 · X] 【限可支持范围】2026-04-18可见段落自述RAVE跌破后做空及其后走势。

- `x-short-vs-top-picking` [2026-08-25 · X] 【隔离待核】请求帖与返回正文的帖子身份冲突；本条仅保留定位信息，暂不用于归属做空或摸顶观点。

- `x-no-short-without-weakness` [2026-08-09 · X] 4小时级别未现阴线前不做空，只做顺势多单波段；小币需待持仓量起来再放大仓位。

- `x-ath-staggered-tp` [2026-09-04 · X] 历史新高突破后不猜顶，以突破前高震荡位为新起点分档止盈并保留底仓。

- `x-long-short-ratio-squeeze` [2025-03-29 · X] 极端空头比例配合大资金多头持仓不动与圆弧底/收敛形态时，上涨可逐级触发空单止损推升价格。

- `x-path-dependence-and-ceiling` [2025-03-29 · X] 警惕路径依赖与“不信邪”逆势摸空强币；同日另述5000万市值以下究极PVP及龙头抬升板块天花板。

- `x-weekend-and-catchup-drop` [2026-10-22 · X] 外盘普跌而加密被少量资金托在高位时，谨防数日内快速补跌；周末偏离回归需在周一股指期货开盘前平仓。

- `x-data-day-cross-asset-exit` [2026-11-13 · X] 宏观数据日属流动性博弈，观察到对数据最敏感的黄金（XAU）向下插针时，带杠杆多单立即触发止盈离场。

- `x-cycle-ma120-discipline` [2026-11-13 · X] 跌破日线MA120后警示逆周期死多；总结“赚钱赚认知的钱，亏钱返贫往往亏在周期”。

- `x-position-bias-and-positioning` [2026-03-31 · X] 【限可支持范围】主帖可见段落讨论持仓会影响对宏观消息的解读。

- `interview-okx-ev-and-capital` [2025-10-13 · 访谈] OKX复采强调盈亏比高于胜率（防一单吞掉九单利润）、不用影响生活的钱交易、水上交易与大回撤后震荡滚仓重建。

- `weibo-chart-outside-work` [2024-07-15 · 微博] 提出“交易在图表内，用功在图表外”，强调无法用一句话说清为什么做、怎么做、何时离场的交易就没必要做。

- `weibo-negative-basis-and-tiering` [2023-09-15 · 微博] 以CYBER期现严重负溢价为例说明主力压期货诱多反向收割，另结合机构视角说明大饼、主流与山寨的流动性分层出货差异。

- `x-cross-exchange-transfer-friction` [2023-10-24 · X] Upbit MINA 高溢价案例：跨所套利与溢价判断须核对链上充值支持网络与主流所提币库存，通道受阻维持溢价而提币落地易砸盘。

- `radio-compound-vs-rolling` [2025-07-18 · 电台] 区分“平仓后用新本金复利”与“单笔趋势内回调/突破滚仓”，指出后者胜率约20%至30%且心理承受要求高。

- `radio-batch-vs-allin` [2025-07-18 · 电台] 按深度与节奏选择分批限价或一笔进场：主流大深度或突发第二波可一笔进，低深度小币分批挂单成交后再挂下一笔。

- `x-nvda-peer-earnings-preprice` [2026-04-30 · X] 同行科技巨头财报暴露AI资本开支不确定性且英伟达相对走弱时，提前预判做空窗口而非等待其自身财报日。

- `x-nvda-chip-cost-basis-dip` [2026-11-10 · X] 抄底英伟达对比美光：回撤至一年区间起点、获利盘清零的头部核心标的优先于仍存大量获利盘的高位标的；同日下午见下游估值缩水与临近CPI即止盈。

- `x-nvda-leadership-and-sentiment` [2026-11-12 · X] 核心人物罢免风险下区分“短期丧事喜办反弹”与“长期确定性丧失”；此前亦在 2026-11-08 捕捉其负面情绪踩踏波段。

- `live-earnings-prepriced-and-fees` [2026-06-26 · 直播 42269917709001] 【限可支持范围】本窗口讨论财报前已大跌消化预期与一直上涨至财报前的不同价格反应。

- `x-kol-filter-no-traders` [2025-10-25 · X] 买币过滤规则：当一个币没有任何真实交易员提及、却有一堆混圈子KOL大力输出，而自己又看不懂时，坚决不碰；区分解读代币筹码/走势的交易员声音与做融资/合作外在背调的KOL声音，且拒绝用交易所老板合照或二奢品采访背书。

- `x-grid-black-swan-risk` [2025-10-22 · X] 明确网格工具边界：网格适合在主观判断为窄幅震荡时高抛低吸，但强烈反对不懂交易的人无脑全天候开网格或加杠杆开合约网格，一次10.11级别黑天鹅即可吞掉长期利润并击穿本金。

- `x-kline-probability-and-edge` [2026-11-29 · X] 阐明“纯K线不适合普通人翻身”的数学概率根因：K线本质是概率覆盖，普通人纯靠K线重仓终有赚有亏；必须靠独立分析能力从蛛丝马迹提高胜率，再配合连续性事件重仓吃饱，并述及受领路人茂神影响走出20倍盲目多空。

- `x-asian-session-preprice` [2026-11-27 · X] 指出宏大叙事或中韩救市信号下，亚盘（如韩股海力士、A股）常提前计价美股方向；结合每日回购比例翻倍等政策/微观托底线索判断4小时至日线级别反转；另记录“流动性好一把梭、不好分批进，按亏损金额或走法止损”。

- `x-merger-relative-winner` [2026-11-30 · X] 并购与悲观市定价规则：就算是互利共赢的合并或事件，市场也会比较谁赢得更多；在风险市场整体悲观时，“赢了但赢得少了（或财报超预期不够多）也是输”。

- `x-wlfi-spiral-liquidation-short` [2026-11-30 · X] 第四类长周期空单战法（WLFI案例）：高估值标的遭遇做市商暴雷、确认大平台无战略托底、且仍有大量散户逆势抄底提供燃料时，自述用场内 0.2x 的小仓位长期拿空单“当理财/等春节领红包”，博弈螺旋清算。

- `x-msci-cross-market-pitfall` [2026-11-30 · X] 跨市场同标的溢价与指数被动调仓踩坑自省：见韩美海力士溢价显著收敛（@RedHotK0042730 转群发言曾提4.5%溢价）并叠加主观偏空美股而选择单腿裸空韩海，撞上尾盘 MSCI 调仓被动买盘硬拉2.5%且美海未跟；自省标准配对做法应“多美海空韩海”。

- `x-a9-qqq-allocation` [2026-11-30 · X] 准A9阶段最新资金架构：总资产近890.4万U（大A 300多万、海力士1X-2X波段三下约1300万，且坦言实际8成时间在亏钱）后主动降仓防复利反噬；仅留1M做主动交易（带单与自营各半），其余近8M的2/3配QQQ（仅回调风险时作保证金1x波段空，其余时间不动）与1/3做U本位理财及套利。

- `interview-okx1-kline-and-event-decay` [2025-06-24 · 访谈] OKX第一期专访（1.39万字）：交易本质是认知生意，纯指标只体现数据化情绪；看本周期十余至五十根K线组合判震荡尾声切突破或高抛低吸；区分“先因后果”与盘面自发“先果后因”，且同一套事件套路随市场识破而失效（如改名增发由利好变利空），并指出大周期涨幅由25%级回调走出。

- `interview-okx1-listing-and-smallcap-path` [2025-06-24 · 访谈] 补全山寨上币规律空单与小资金成长三路径：如河马（MOODENG）拉三轮顶部第四天仍未上线大所即顺势做空，系上币节奏认知而非纯图形；对小资金建议不负债、先靠一级/项目建设或撸毛套利等正期望值攒本金与认知再进二级做波段，并明言交割单看不出主观综合约100个参照物的临场逻辑。

- `radio-macro-coefficient-and-entry` [2025-07-18 · 电台] 73.5分钟原声逐字稿核心：宏观降息/加息仅是资产涨跌“系数”而非决定因子（加息周期照样能涨、降息落地次周反因预期消失回落），须叠合加密自身减半/上涨周期；入场成本决定持仓容错（无低位底仓不硬追）；止损锚点明确看 MA5/MA30/MA120 与大阳线起涨点。

- `radio-follower-liquidity-ethics` [2025-07-18 · 电台] 带单结构与“不吃粉丝流动性”原则：拆解等比跟随与固定张数跟随机制，通过拆小单分批加仓控制总风险并放大跟单者赔率；止盈时不刚拉几个点秒平砸跟随者，而是在目标位多等两三小时或出现第一根回调K线后再走；另首次完整给出 F1 电影“直道踩油门、弯道减速小步挪”比喻本源。

- `interview-okx2-top-traders-and-sense` [2025-10-13 · 访谈] OKX复采后半补充：直言当前低波动率环境下1万元在二级市场“逆天改命”比2021年难得多；哪怕进入半退休、仅用总本金1倍内资金操作，仍每日盯盘防止“短线盘感一断就废”；总结头部交易员三大共性为有过结果（多份容错本金）、不止盯纯短线而多元配置、风控优先。

- `x-evolution-and-leverage-diagnosis` [2026-12-01 · X] 明确“交易看跨版本进化能力，而非天赋”与拿不住仓位的真实归因：24年空名人币、25年震荡、26年做美股，不进化就停在旧周期；拿不住本质只有两点——仓位大影响生活或杠杆高怕反向爆仓，根治靠降仓降杠杆；同时驳斥“赚了归自己牛逼、亏了怪市场反人性”。

- `x-mstr-credit-and-satoshi-paradox` [2026-11-30 · X] 大周期转向与协议/机构信用反身性框架：指出微策略（MSTR）回购自家 STRC 的支出数倍于买 BTC，一旦深熊现金耗尽（推演每周约2.3亿现金消耗与年底/春节前卖币触发点）或引发死亡螺旋；对比 USD1 靠银行强兑付，比特币靠去中心化信用并点出“中本聪地址量子升级悖论”，明确“量子只是催化剂，大周期到了”。

- `x-liquidation-orderbook-shorting` [2026-12-02 · X] 垂直逼空/爆仓插针做空盘口法则：明确极速挤空不存在预设固定做空点位（无法提前预知空头穿仓打穿到哪），应盯紧盘口买一/卖一订单簿上的强平买单规模（如800万至1000万强平单吃盘与平台接管仓位），等强平买盘接近消化完毕再空进去；同日实盘记有 $TRUMP 亏3万刀止损及海力士空单 -11.14万U 认亏。

- `x-pre-event-front-run-and-broker-ls` [2026-12-02 · X] 明牌事件提前抢跑卖出与跨市场多空比校验：围绕黄仁勋听证会提前买进 NVDA（144进160出），指出“事件发酵提前炒、价格提前涨，就卖给最后赌听证会好消息的人”；分析美股映射标的时，应优先对比美股券商真实做空比（如长桥 69% 空 ANT）而非仅看加密所多空比；连跌期并用币安 81.17% 散户抄底账户比反证不急盲目抄底。

- `x-qqq-grid-and-wealth-cap` [2026-12-04 · X] 百M级盈利后的工具重塑：明确区分“币圈高倍合约网格（黑天鹅归零禁忌）”与“美股大盘 QQQ 多单低波网格（年化 20% 即可滚出千万复利）”，坦言到这体量继续赚只高兴几小时、亏大的必难受死，因此主力转向 QQQ 网格与理财，带单留小账本且交易量比赛靠 VIP6 刷对情绪；A股中际不恋战及时清仓归零持仓。

- `x-ant-short-drawdown-counterexample` [2026-12-04 · X] 12月初带单回撤反例留档：看空 ANT 解锁剧本期间，发生全仓杠杆由 2x 临时调至 10x 腾挪保证金打算抄底 BTC（反踏空）以及在 ANT 均价 110.15 浮亏承压至 114–121 时继续加空扛单的情况，期间 7 日带单收益率达 -28.22%（-17.16万U，跟单者浮亏超121万U），引发X社区围绕其风控一致性的争议。

- `x-ant-reduction-and-collateral` [2026-12-05 · X · 本人发言] 12 月 5 日自述 QQQ 网格出现亏损，担心抵押风险而换回 U。ANT 走强时，提到带单仓位已减半，再空想等价格先转弱。

- `x-leverage-switch-and-notional` [2026-12-05 · X · 本人发言] BTC 全仓界面从 4x 改成 20x，前后两张图的开仓价都是 44,671.15，名义金额都约 1,410 万 U，显示的保证金却从约 354 万变成约 71 万 U。

- `x-btc-reentry-after-stop` [2026-12-05 · X · 本人发言] 12 月 5 日晚发帖称不再抄底。S3 带单回放同日先有一笔 BTC 多单亏损，22:16 又开了一笔多单，次日 02:36 平仓。

- `x-event-bottom-and-breadth` [2026-12-05 · X · 本人发言] BTC 急跌后，他把单个利空缓解带来的反弹，与山寨补跌、ETH/BTC 相对走弱后可能形成的市场底分开看。长期底部还要等行情验证。

- `x-etf-reopen-inventory` [2026-12-06 · X · 本人发言] 周末 BTC 急跌后，他把美股现货 ETF 周五收盘时的 BTC 价格约 48,700 当成观察位。周一回到附近，先想受交易时段限制的持有人解套后愿不愿卖。

- `x-order-size-breakeven` [2026-12-07 · X · 本人发言] 他以自己几百枚 BTC 的仓位为例，质疑大额短线能在触及成本价的瞬间全部保本平仓。带单体量也限制了可复制的短线机会。

- `x-position-ratio-by-price` [2026-12-07 · X · 本人晒图] 他把 BTC 较高价区的抄底拥挤与下跌后持仓和账户多空比回落放在一起看，质疑凭一张比值图认定低位仍有同样多的新买家。

- `x-nvda-spread-correction` [2026-12-10 · X · 本人晒图] NVDA 合约与券商价差最初被说成约 8 美元。十分钟后本人把券商低点从 128 更正为 123，按其取整口径价差约 3 美元。

- `x-nvda-stop-and-conviction` [2026-12-11 · X · 本人发言] 前一日把 NVDA 解读成利空出尽，次日仍看好 AI 主线，却因无法再承受回撤而自述在约 124 止损。S3 第 14 笔 NVDA 多单平仓均价约 123.47，记录亏损 274,686.55 U。

- `x-copy-loss-denominators` [2026-12-19 · X · 本人发言] 他在回应 ANT 争议时区分带单产品本金、参与跟单的资金比例与跟随者损失。原帖同时提到 110 万 U 本金、亏约 70 万 U，以及对用户损失幅度的估计。

- `x-short-catalyst-timeframe` [2026-12-28 · X · 本人发言] 12 月 28 日他强调短期事件对价格的影响和长期趋势可以并存，并把过程中是否按判断执行与单次输赢分开。

- `x-custody-and-recovery` [2026-12-29 · X · 本人发言] 他谈及资产托管风险时，把关注点落在交易平台或持币机构发生资产损失后有没有赔付能力。

- `x-magma-premium-and-funding` [2026-12-29 · X · 本人晒图] MAGMA 急涨时，他关注的是当时所看平台的现货可得性、合约正溢价持续和价格拒跌。跨零点后又提到有人可能为避资金费提前平仓、结算后再入。

- `x-btc-target-versus-exit` [2026-12-30 · X · 社区转发图] 社区转发图提到等 BTC 回到 43,500 再平或保本。随后本人晒出的带单交割图显示，12 月 27 日开的 BTC 空单在 12 月 30 日 13:07 平仓，均价 48,244.99。

- `x-zec-wrong-account` [2026-12-30 · X · 本人晒图] 12 月 30 日复盘 ZEC 时，他说原想在带单号做多，误下到个人账户，发现后平仓。图中这笔成交发生在 12 月 23 日 03:53 至 03:55，已实现 -855.18 U。

- `x-magma-round-trips` [2026-12-30 · X · 本人晒图] MAGMA 两次多单分开结算。图中 12 月 29 日 23:34 至 23:57 一笔已实现 +265,388.17 U。12 月 30 日 00:01 至 00:36 另一笔已实现 +9,384.35 U。

- `x-ant-second-stop` [2026-12-30 · X · 本人晒图] 本人带单交割第 3 图显示另一笔 ANT 空单，12 月 11 日 22:37 开、19 日 02:36 平，均价 115.87479 到 145.33357，已实现 -740,550.10 U，界面回报率 -77.66%。

- `x-zec-strength-and-capacity` [2026-12-30 · X · 社区转发图] ZEC 先被设想在 900 附近做空，后来因注意力集中、价格越过消息时的高点而改看强势。转发的群聊还提到从 949 追到 954 没吃到预想的加仓量，随后放弃继续追。

- `x-zec-exit-ant-switch` [2026-12-30 · X · 社区转发图] 转发的信号图按时间排列，12 月 30 日 19:33 显示 ZEC 多仓增至 3,204.36 枚，23:44 出现同数量平仓提示，23:45 又出现 ANT 空仓增加的提示。

- `x-magma-attention-budget` [2026-12-31 · X · 本人发言] 12 月 31 日凌晨复盘 MAGMA 时，他把精力和盯盘时间列为短线限制。关于过去能连续盯盘、反复做波段的描述带有假设。

- `x-hedge-leg-break` [2026-12-31 · X · 社区转发图] MAGMA 群聊转发图讨论买现货、空合约收资金费的尾部风险。价差突然扩大时，合约腿可能先失去保证金支撑，剩余现货又来不及卖。

## x-event-cycle · 2025-12-07 09:10 · UTC

```json
{
  "id": "x-event-cycle",
  "platform": "x",
  "source_date": "2025-12-07 09:10",
  "source_url": "https://x.com/thankUcrypto/status/1997594452794483016",
  "archive_key": "1997594452794483016",
  "summary": "事件开始和结束决定持仓周期，叙事与交易数据是判断依据。",
  "conditions": "说明事件对哪种资产的影响及其有效期。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落说明持仓长短取决于交易逻辑，并列举事件交易自述。 限制：事件结束决定退出及叙事与交易数据的完整判断规则不在可见截断段。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落说明持仓长短取决于交易逻辑，并列举事件交易自述。 限制：事件结束决定退出及叙事与交易数据的完整判断规则不在可见截断段。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "2517859f936238b4eeb91a5cea161fbdd2cf475ba7d0a8bb0a57e39b7b97d1b1",
    "inner_status_ids": [
      "1997594452794483016"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-tsla-doge · 2025-06-06 11:36 · UTC

```json
{
  "id": "x-tsla-doge",
  "platform": "x",
  "source_date": "2025-06-06 11:36",
  "source_url": "https://x.com/thankUcrypto/status/1930952003041296846",
  "archive_key": "1930952003041296846",
  "summary": "描述特斯拉先响应事件而 DOGE 滞后的跨市场交易机会。",
  "conditions": "当时的滞后为个案，需核对当前价格响应。",
  "verification": "索引所述范围已由一方X嵌入响应核验。可见段落支持特斯拉先跌而DOGE未动的跨市场响应差异，以及作者对机构响应的解释。 限制：仅核验该历史观察的来源表述，未独立核对两市场价格。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "可见段落支持特斯拉先跌而DOGE未动的跨市场响应差异，以及作者对机构响应的解释。 限制：仅核验该历史观察的来源表述，未独立核对两市场价格。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:58+00:00",
    "response_sha256": "afc42343d772245f7c37e4d1745ab8d2558fd1759c226f3f6e4968fafe72e986",
    "inner_status_ids": [
      "1930952003041296846"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-rightside-reversal · 2026-09-18 18:59 · UTC

```json
{
  "id": "x-rightside-reversal",
  "platform": "x",
  "source_date": "2026-09-18 18:59",
  "source_url": "https://x.com/thankUcrypto/status/2101023405491487102",
  "archive_key": "2101023405491487102",
  "summary": "原看空预期落空，观察到利空不跌与突破后平空转多。",
  "conditions": "新方向依据来自价格反应与板块强度。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持原先看空、加息后价格未跌、止损空单并追强的自述。 限制：可见原文说即将突破前高，不能确认摘要所述已经突破后的时间顺序；完整尾文未取得。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持原先看空、加息后价格未跌、止损空单并追强的自述。 限制：可见原文说即将突破前高，不能确认摘要所述已经突破后的时间顺序；完整尾文未取得。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "c2ed4b2cc04b07b02d0ce43594b122c12c1c72db0e31a92cee21a76a6e32d992",
    "inner_status_ids": [
      "2101023405491487102"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-t0-correction · 2026-08-02 13:12 · UTC

```json
{
  "id": "x-t0-correction",
  "platform": "x",
  "source_date": "2026-08-02 13:12",
  "source_url": "https://x.com/thankUcrypto/status/2083903687810834822",
  "archive_key": "2083903687810834822",
  "summary": "强调根据新信息和走法及时纠错，并独立承担盈亏。",
  "conditions": "强烈表述包含夸张价格判断，应用时转化为失效条件。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持独立决策、承担风险及交易判断可能犯错。 限制：及时依新信息与走法纠错及夸张价格判断不在可见段。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持独立决策、承担风险及交易判断可能犯错。 限制：及时依新信息与走法纠错及夸张价格判断不在可见段。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:58+00:00",
    "response_sha256": "1a7becd05ed67d335f13c43cf7a357dbc6bf4c60bd53dc9330d68fe200071574",
    "inner_status_ids": [
      "2083903687810834822"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-low-volatility · 2026-10-01 03:45 · UTC

```json
{
  "id": "x-low-volatility",
  "platform": "x",
  "source_date": "2026-10-01 03:45",
  "source_url": "https://x.com/thankUcrypto/status/2105504377717092804",
  "archive_key": "2105504377717092804",
  "summary": "低波动且新叙事不足时缩小风险敞口、降低杠杆并出金。",
  "conditions": "对应该周行情判断，需要即时验证行情状态。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持当周低波动、突破交易容易磨损本金及已有上涨题材的判断。 限制：新叙事不足、缩小风险敞口、降低杠杆与出金未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持当周低波动、突破交易容易磨损本金及已有上涨题材的判断。 限制：新叙事不足、缩小风险敞口、降低杠杆与出金未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "7bf927e8070bc3ad5d722e44dc3f215a1c885d4c72aaadc62c404afddbdabb2e",
    "inner_status_ids": [
      "2105504377717092804"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-catchup-conditional · 2025-05-14 20:51 · UTC

```json
{
  "id": "x-catchup-conditional",
  "platform": "x",
  "source_date": "2025-05-14 20:51",
  "source_url": "https://x.com/thankUcrypto/status/1922756595328708853",
  "archive_key": "1922756595328708853",
  "summary": "ETH 保持强势、题材轮动与候选币启动共同构成补涨理由。",
  "conditions": "作者明确把市场失去延续作为改变做法的条件。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持ETH维持2550以上并以横代跌时，预期第二波及ETH MEME补涨。 限制：候选币已启动及市场失去延续即改变做法的完整条件不在可见段。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持ETH维持2550以上并以横代跌时，预期第二波及ETH MEME补涨。 限制：候选币已启动及市场失去延续即改变做法的完整条件不在可见段。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "8e930a48275fad132c8cdba64a48aae6afdf03979b6d18dff7a787f73747f16e",
    "inner_status_ids": [
      "1922756595328708853"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-catchup-expiry · 2025-05-18 13:16 · UTC

```json
{
  "id": "x-catchup-expiry",
  "platform": "x",
  "source_date": "2025-05-18 13:16",
  "source_url": "https://x.com/thankUcrypto/status/1924091794285076803",
  "archive_key": "1924091794285076803",
  "summary": "补涨需要盘面与时效，落后币一轮反弹可能就是顶部。",
  "conditions": "龙头与非龙头的筹码和持续资金需求不同。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持补涨需注意盘面与时效。 限制：截断发生在补涨币条件句中，反弹即顶部及龙头持续资金差异未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持补涨需注意盘面与时效。 限制：截断发生在补涨币条件句中，反弹即顶部及龙头持续资金差异未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "eddf366774569df7eb2337d624f9b6ba2b8fad6d2449252bffc3ff033515fe3b",
    "inner_status_ids": [
      "1924091794285076803"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-catchup-revision · 2025-07-17 15:14 · UTC

```json
{
  "id": "x-catchup-revision",
  "platform": "x",
  "source_date": "2025-07-17 15:14",
  "source_url": "https://x.com/thankUcrypto/status/1945864578501406966",
  "archive_key": "1945864578501406966",
  "summary": "总结多次补涨失败后倾向有独立事件逻辑或最强标的。",
  "conditions": "保留其方法随经验变化的日期。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持多次补涨大多失败及一例盈利的回顾自述。 限制：改用独立事件逻辑或最强标的的结论未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持多次补涨大多失败及一例盈利的回顾自述。 限制：改用独立事件逻辑或最强标的的结论未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "3a559d21282eb3493b9a31bc53bb8acd670291051f12f33179df19639b54d619",
    "inner_status_ids": [
      "1945864578501406966"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-spot-futures-pricing · 2025-05-21 10:51 · UTC

```json
{
  "id": "x-spot-futures-pricing",
  "platform": "x",
  "source_date": "2025-05-21 10:51",
  "source_url": "https://x.com/thankUcrypto/status/1925142365888741742",
  "archive_key": "1925142365888741742",
  "summary": "现货和合约价差会影响均线价与挂单成交。",
  "conditions": "落实到实际产品、价格口径和订单触发方式。",
  "verification": "索引所述范围已由一方X嵌入响应核验。可见段落支持同时查看现货与期货价格分别挂单，以及溢价使相同均线价格有差异。 限制：只核验作者的挂单与价差经验，未独立核对产品成交和订单触发机制。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "可见段落支持同时查看现货与期货价格分别挂单，以及溢价使相同均线价格有差异。 限制：只核验作者的挂单与价差经验，未独立核对产品成交和订单触发机制。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "61937d9c3f53bdba9e66d011807a67a0b6b49f38556a43975bfd7dd83ddb48f4",
    "inner_status_ids": [
      "1925142365888741742"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-risk-budget · 2025-04-14 17:14 · UTC

```json
{
  "id": "x-risk-budget",
  "platform": "x",
  "source_date": "2025-04-14 17:14",
  "source_url": "https://x.com/thankUcrypto/status/1911830552174612674",
  "archive_key": "1911830552174612674",
  "summary": "开单前思考止损方案，场外保留资金并警惕扛单上头。",
  "conditions": "历史自述与研究应用分别标注。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持开单前设想止损方案及场外保留资金。 限制：警惕扛单上头的具体论述未显示；不据此确认实际风控执行。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持开单前设想止损方案及场外保留资金。 限制：警惕扛单上头的具体论述未显示；不据此确认实际风控执行。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "66edd71a4c93c689ef4e98a0bbe437f0a080de4e0c9ec853871c2fb0d7b62ca1",
    "inner_status_ids": [
      "1911830552174612674"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-withdraw-and-drawdown · 2025-10-12 06:51 · UTC

```json
{
  "id": "x-withdraw-and-drawdown",
  "platform": "x",
  "source_date": "2025-10-12 06:51",
  "source_url": "https://x.com/thankUcrypto/status/1977265903944581288",
  "archive_key": "1977265903944581288",
  "summary": "自述高风险交易的快速盈利与大回撤，强调场外留存。",
  "conditions": "收益、金额和回撤来自本人自述，完整账本待核验。",
  "verification": "索引所述范围已由一方X嵌入响应核验。可见段落支持作者自述多次小资金增长、大额回撤及强调场外现金留存。 限制：资金金额、盈利速度、回撤与提现均为本人自述，未取得账本或独立成交验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "可见段落支持作者自述多次小资金增长、大额回撤及强调场外现金留存。 限制：资金金额、盈利速度、回撤与提现均为本人自述，未取得账本或独立成交验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "59ed7f5a327bf01d8858251c803f1904ea2f6ef574e5902fed0c9d007bf7920d",
    "inner_status_ids": [
      "1977265903944581288"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-capacity-and-influence · 2025-06-24 07:39 · UTC

```json
{
  "id": "x-capacity-and-influence",
  "platform": "x",
  "source_date": "2025-06-24 07:39",
  "source_url": "https://x.com/thankUcrypto/status/1937415336166588739",
  "archive_key": "1937415336166588739",
  "summary": "资金规模、跟随者及项目方关注会改变小币交易的执行环境。",
  "conditions": "所述影响力与动机属于作者判断，需要市场数据验证。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持作者谈及资金规模、跟单资金、流动性与退出节奏。 限制：项目方关注如何改变执行环境未显示；影响力及战绩未独立验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持作者谈及资金规模、跟单资金、流动性与退出节奏。 限制：项目方关注如何改变执行环境未显示；影响力及战绩未独立验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "00dc3a1ac3fff4dad359deada9a14e8add6d6b4c364c9d95417c7aff596a55b4",
    "inner_status_ids": [
      "1937415336166588739"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## live-direct-event · 40946255461841 · 2026-05-27

```json
{
  "id": "live-direct-event",
  "platform": "binance_live",
  "source_date": "2026-05-27",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=40946255461841",
  "content_id": "40946255461841",
  "block_index": 10,
  "time_start": "00:37:32",
  "time_end": "00:40:27",
  "summary": "选择更直接受事件影响的产品，并按周期解释跨市场相关性。",
  "conditions": "来源字幕存在海峡名称误识别，具体事件名称待原声核对。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-27_40946255461841.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-direct-event",
    "sample_start": "00:37:32",
    "sample_end": "00:40:27",
    "summary": "支持优先选择事件直接影响的原油，以及按交易周期解释原油、黄金与风险资产的相关性。",
    "limitations": [
      "海峡名称在独立ASR中仍不可辨，不能据此更正字幕地名。",
      "相关性是发言人的情境判断，未核实市场统计关系。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "8bf6f64beab0021c3bab6c23f91915b0933d18e0843bba1061a7f9e4bd860a36",
    "wav_sha256_recorded_in_metadata": "3399eca17e736fc4fcb38b3bc22e561c73c45fe6fd24b79ec51b2a5fffeb4bab",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-event-timing · 41611202299746 · 2026-06-11

```json
{
  "id": "live-event-timing",
  "platform": "binance_live",
  "source_date": "2026-06-11",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=41611202299746",
  "content_id": "41611202299746",
  "block_index": 37,
  "time_start": "02:11:37",
  "time_end": "02:14:44",
  "summary": "事件逻辑下的入场时机包括时间节点与价格位置。",
  "conditions": "该段夹有对朋友和直播形式的讨论，交易方法为其中一部分。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-11_41611202299746.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-event-timing",
    "sample_start": "02:11:37",
    "sample_end": "02:14:44",
    "summary": "支持事件驱动的入场时机包含价格点位和时间节点；窗内同时谈及朋友及直播。",
    "limitations": [
      "事件、人物名称及业绩数字未核实；不将夹杂的人物讨论当作方法证据。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "1b2b3059f5c5cbc8bf3aba39dbd8b6dd81a28fe4bc8e50432d2df18bd3614ce9",
    "wav_sha256_recorded_in_metadata": "9941033f6b1d84ed93737f424aa1770f52890b138e5c39d20cf1652a6e6ab9b0",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-dynamic-exit · 39216218066234 · 2026-04-18

```json
{
  "id": "live-dynamic-exit",
  "platform": "binance_live",
  "source_date": "2026-04-18",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39216218066234",
  "content_id": "39216218066234",
  "block_index": 29,
  "time_start": "01:58:06",
  "time_end": "02:00:59",
  "summary": "走法、关键均线或起涨结构变差时可能提前调整和退出。",
  "conditions": "发言包含具体交易周期，应用时结合原持仓和风险预算。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-18_39216218066234.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-dynamic-exit",
    "sample_start": "01:58:06",
    "sample_end": "02:00:59",
    "summary": "支持根据15分钟等交易级别、走法、关键位置和均线变化动态调整止盈止损与仓位。",
    "limitations": [
      "均线指标标识被识别为M112等，不足以确认精确指标参数。",
      "八万九等价格属于当时举例，未核实成交或收益。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "78b9f03d42cd98add996eb393a1e74aa38751212acd9c84d60d218d3c2681f93",
    "wav_sha256_recorded_in_metadata": "3a8e5aa629eb8a690aedecb78c42716b12437ea3f62e3276a337fed72a5bac44",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-strongest · 39388978994489 · 2026-04-22

```json
{
  "id": "live-strongest",
  "platform": "binance_live",
  "source_date": "2026-04-22",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39388978994489",
  "content_id": "39388978994489",
  "block_index": 64,
  "time_start": "03:28:28",
  "time_end": "03:31:34",
  "summary": "ETH 相对偏弱时提出直接交易更强的 BTC。",
  "conditions": "同时夹有读取弹幕、互动和关于提高杠杆的临场说法。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-22_39388978994489.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-strongest",
    "sample_start": "03:28:28",
    "sample_end": "03:31:34",
    "summary": "支持ETH偏弱时转向较强BTC，以及夹杂弹幕互动和提高杠杆的临场说法。",
    "limitations": [
      "互动含讽刺或玩笑的可能，未进行人工听审，语气不予定论。",
      "具体价格和杠杆未作为已核验数字。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "101cd39269d7e6fdb5a2c8110f2d1e14120306b7d46e267114759b454e7289e5",
    "wav_sha256_recorded_in_metadata": "24031bac572ea556360271d5c61cae0fdd5b4730c218cf2319aa7e7c190cf2e7",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-sector-weakness · 40985038843201 · 2026-05-28

```json
{
  "id": "live-sector-weakness",
  "platform": "binance_live",
  "source_date": "2026-05-28",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=40985038843201",
  "content_id": "40985038843201",
  "block_index": 4,
  "time_start": "00:14:05",
  "time_end": "00:17:44",
  "summary": "行业整体走弱时重新评估强势标的能否维持独立强度。",
  "conditions": "行业判断属于作者当时观点，保留后续证伪可能。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-28_40985038843201.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-sector-weakness",
    "sample_start": "00:14:05",
    "sample_end": "00:17:44",
    "summary": "支持在BTC、ETH走弱及行业整体逻辑受质疑的背景下，重新评估最强标的的独立强度。",
    "limitations": [
      "行业基本面与强弱判断是当时观点；未核实后续价格或预测成败。",
      "BTC、ETH依据大饼／以太等上下文识别，其他币名不据此纠正。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "9007d4c1c9973bc78b873913c51c0db5601554aff9913deb79c64781038a8d91",
    "wav_sha256_recorded_in_metadata": "0908e2faecf0b4262fad51ac5bef58a0521c31b167ac321ddbfa94b887e6c708",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-depth-and-instrument · 42269917709001 · 2026-06-26

```json
{
  "id": "live-depth-and-instrument",
  "platform": "binance_live",
  "source_date": "2026-06-26",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=42269917709001",
  "content_id": "42269917709001",
  "block_index": 19,
  "time_start": "01:00:33",
  "time_end": "01:04:06",
  "summary": "对事件有判断后，仍按盘前深度选择可执行产品。",
  "conditions": "财务消息及价格为当时转述，需原公告与行情另行验证。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-26_42269917709001.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-depth-and-instrument",
    "sample_start": "01:00:33",
    "sample_end": "01:04:06",
    "summary": "支持事件观点形成后仍考虑盘前深度，在MSTR与BTC之间选择可执行产品。",
    "limitations": [
      "涉及MSTR、STRC及美元储备的转述；金额、性质与股息期限未以公告验证。",
      "15亿或15元等金额识别不稳定，不能据ASR确定。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "05985139f46995b469c5c4982fa58c37abc8305b3042aa5b253fdec387ee730b",
    "wav_sha256_recorded_in_metadata": "e589a2cb1c611fb8546c5b97c1e80f5caceec5f70ccfe9f58937676a8a94c196",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-hedged-short · 40692076754817 · 2026-05-21

```json
{
  "id": "live-hedged-short",
  "platform": "binance_live",
  "source_date": "2026-05-21",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=40692076754817",
  "content_id": "40692076754817",
  "block_index": 4,
  "time_start": "00:13:41",
  "time_end": "00:17:21",
  "summary": "讨论大量现货对应的空单套保，反对仅凭空仓推断挤空。",
  "conditions": "持仓数量和人物身份为作者转述，整体头寸待核对。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-21_40692076754817.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-hedged-short",
    "sample_start": "00:13:41",
    "sample_end": "00:17:21",
    "summary": "支持大量现货配等价值空单以锁定价值的套保解释，反对仅凭空单推断挤空。",
    "limitations": [
      "代币、人名及早期投资者身份无法由ASR可靠确认。",
      "200万、六七亿、50/69/71等自述数字未经头寸或成交验证，不能合并为真实完整组合。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "2b0b8f136a454ae5de74f2ea6d55673a66b4f5814a667fce932325db43599c1e",
    "wav_sha256_recorded_in_metadata": "e057bff2842750a9b55801a35a24831ba1d8913c691e8b17e72e04fff04bf969",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-leverage-reference · 39248159879994 · 2026-04-19

```json
{
  "id": "live-leverage-reference",
  "platform": "binance_live",
  "source_date": "2026-04-19",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39248159879994",
  "content_id": "39248159879994",
  "block_index": 22,
  "time_start": "01:34:45",
  "time_end": "01:38:29",
  "summary": "以初始本金和增长后的账户分别解释同一头寸的杠杆。",
  "conditions": "分母变化影响倍数，须按当前实际账户权益重新计算。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-19_39248159879994.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-leverage-reference",
    "sample_start": "01:34:45",
    "sample_end": "01:38:29",
    "summary": "支持用初始本金与盈利后账户的不同分母解释空单倍数，说明倍数口径变化。",
    "limitations": [
      "一万、两倍、七倍及若干亏损数值识别不稳定，未验证账户权益、仓位或重新计算真实杠杆。",
      "不能把以初始本金描述的倍数直接当成当前账户杠杆。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "26d250d547068aed219c4845b8c28aa4c64e0ea1dcfd2d25513f2143fa34e112",
    "wav_sha256_recorded_in_metadata": "b3cdf85017e5112ba9fb46086c60fffdebd887ba6d632e84d96bc4d3ddd08bb7",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-withdraw-stop · 39262229307705 · 2026-04-19

```json
{
  "id": "live-withdraw-stop",
  "platform": "binance_live",
  "source_date": "2026-04-19",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39262229307705",
  "content_id": "39262229307705",
  "block_index": 77,
  "time_start": "04:25:26",
  "time_end": "04:29:06",
  "summary": "讨论撤掉止损、因多次扛回而形成习惯的风险。",
  "conditions": "他同时承认自己仍有类似问题，属于自述反思。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-19_39262229307705.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-withdraw-stop",
    "sample_start": "04:25:26",
    "sample_end": "04:29:06",
    "summary": "支持撤掉或放宽止损、因偶尔扛回获利而强化习惯，最终可能发生较大亏损的风险讨论。",
    "limitations": [
      "提问与回答夹杂，ASR未分离说话人；既有材料中自承仍有类似问题的归属未单独确认。",
      "与live-wide-stop共用一窗，不能视作两个独立交易案例。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "9204be7334cd4a16543a79465066bed881166c8f6df4889b0c1b3ce124e4536b",
    "wav_sha256_recorded_in_metadata": "2c343e0db4802122cec56007015e99dd15675ae0cdb5343624cabd746826a46c",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-wide-stop · 39262229307705 · 2026-04-19

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "live-wide-stop",
  "platform": "binance_live",
  "source_date": "2026-04-19",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39262229307705",
  "content_id": "39262229307705",
  "block_index": 77,
  "time_start": "04:25:26",
  "time_end": "04:29:06",
  "summary": "机器转写支持该窗口讨论较宽止损及将止损放在新高附近。",
  "conditions": "与live-withdraw-stop共用一个窗口和案例；预估损失金额、精确止损价及币名未稳定识别，不据此计算实际风险或认定已执行。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-19_39262229307705.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "partially_supported",
    "reason_code": "composite_claim_not_fully_supported",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-withdraw-stop",
    "sample_start": "04:25:26",
    "sample_end": "04:29:06",
    "summary": "支持说明较宽止损及设至新高的语义；对应区间未稳定识别估计损失金额这一部分。",
    "limitations": [
      "窗初出现仓位价值叙述，但不能据此补作预估止损损失；该组合主张仅部分支持。",
      "止损价格、预估损失及币名未稳定识别；不认证精确金额，也不确认交易实际执行。",
      "与live-withdraw-stop共用一窗，只有一个机器转写与一个交易案例来源。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "9204be7334cd4a16543a79465066bed881166c8f6df4889b0c1b3ce124e4536b",
    "wav_sha256_recorded_in_metadata": "2c343e0db4802122cec56007015e99dd15675ae0cdb5343624cabd746826a46c",
    "persisted_waveform_hash_rechecked": true
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "窗口中较宽止损及新高附近止损位置的讨论"
    ],
    "excluded_claims": [
      "精确币名、止损价和预估损失金额",
      "交易已实际执行"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## live-confidence-claim · 40008408301273 · 2026-05-06

【隔离待核】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "live-confidence-claim",
  "platform": "binance_live",
  "source_date": "2026-05-06",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=40008408301273",
  "content_id": "40008408301273",
  "block_index": 14,
  "time_start": "01:20:48",
  "time_end": "01:24:15",
  "summary": "第三方字幕记录的强烈交易表态未获原声核验；音乐标记窗口已跳过，本条隔离待核。",
  "conditions": "仅保留第三方档案线索，不作为本人确定上涨、免设止损的原话、观点或已核实风控反例。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-06_40008408301273.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "unverified",
    "reason_code": "music_window_skipped",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-confidence-claim",
    "sample_start": "01:20:48",
    "sample_end": "01:24:15",
    "summary": "音乐标记窗口未处理，未核验FIL、确定上涨、无需固定止损或语气。",
    "limitations": [
      "沿用档案音乐标记，整窗跳过；未新增获取、转写或听审。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json"
  },
  "citation_scope": {
    "status": "quarantined",
    "review_date": "2026-12-31",
    "supported_claims": [],
    "excluded_claims": [
      "FIL币名、确定上涨、无需固定止损的本人表述与语气"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## live-withdraw-profit · 41287044119961 · 2026-06-04

```json
{
  "id": "live-withdraw-profit",
  "platform": "binance_live",
  "source_date": "2026-06-04",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=41287044119961",
  "content_id": "41287044119961",
  "block_index": 51,
  "time_start": "04:02:39",
  "time_end": "04:04:12",
  "summary": "建议跟单获利后将资金移出，并说明在途头寸影响转出。",
  "conditions": "关于平台转出操作按当时说法记录，当前规则另行核实。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-04_41287044119961.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-withdraw-profit",
    "sample_start": "04:02:39",
    "sample_end": "04:04:12",
    "summary": "支持有利润时提走本金或资金、少留资金继续参与，并谈及取消跟单及转出保证金。",
    "limitations": [
      "关于在途头寸与转出保证金的叙述只支持当时操作语境；不能据此确认当前平台规则、实际转账或收益。",
      "窗内有互动问答及较长ASR分段，操作顺序和说话人不能精确认证。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "720bcc9a84f5eebf4b352f580a518df5993e2756c3d0f06497312ecd271fd607",
    "wav_sha256_recorded_in_metadata": "3c67b223bb7d9edecc7f37a30ccf374639d1bdee5f7bba97313e531b8cb6b869",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-stop-without-reverse · 39388978994489 · 2026-04-22

```json
{
  "id": "live-stop-without-reverse",
  "platform": "binance_live",
  "source_date": "2026-04-22",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39388978994489",
  "content_id": "39388978994489",
  "block_index": 10,
  "time_start": "00:35:12",
  "time_end": "00:37:51",
  "summary": "该段 ETH 交易止损后明确没有立即反手。",
  "conditions": "止损与反手的触发条件应分别判断。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-22_39388978994489.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-stop-without-reverse",
    "sample_start": "00:35:12",
    "sample_end": "00:37:51",
    "summary": "支持ETH语境下触及止损后不立即反手的表述，止损与反手分别处理的主旨相符。",
    "limitations": [
      "止损／反手被识别为同音近形词，属于结合局部上下文的语义判断，不是精确逐字核验。",
      "ASR含69.48秒仅10字、30.88秒仅3字等异常长分段，未认证逐字时间与实际成交。",
      "提问和回应不能由无说话人分离的ASR可靠归属。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "8695ecd9f83d7c0fa9f8c815107c7de3865903489012bf832ab384c21a5d0d46",
    "wav_sha256_recorded_in_metadata": "74ddad6f6ca30f7d69bbc50f09a241f81a68135738cbaaa59ecd85a6dbf53c14",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-funding-interpretation · 39476854774546 · 2026-04-24

```json
{
  "id": "live-funding-interpretation",
  "platform": "binance_live",
  "source_date": "2026-04-24",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39476854774546",
  "content_id": "39476854774546",
  "block_index": 46,
  "time_start": "02:49:17",
  "time_end": "02:52:21",
  "summary": "以特定币种解释资金费符号与多空人数的关系需要核对。",
  "conditions": "该段还有第三方数据出售指控，指控部分待证实。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-24_39476854774546.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-funding-interpretation",
    "sample_start": "02:49:17",
    "sample_end": "02:52:21",
    "summary": "支持质疑仅凭资金费率负号推断做空人数较多，并提到多空比例与价格上涨的反例。",
    "limitations": [
      "SPK等代币名及多空比例被ASR不稳定识别，未确认精确数字。",
      "第三方出售客户数据属于发言人的指控；ASR只能支持其确有此类表述，不能证实指控。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "2827240534222b702c0f3ff5bbe4cfbbc78c9c9318b11cb32a269b45a50ca344",
    "wav_sha256_recorded_in_metadata": "0ed1bae90a215d79c51830836869dc5dc005153e93ef072c216761a61a7876cb",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-execution-costs · 40946255461841 · 2026-05-27

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "live-execution-costs",
  "platform": "binance_live",
  "source_date": "2026-05-27",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=40946255461841",
  "content_id": "40946255461841",
  "block_index": 53,
  "time_start": "03:13:42",
  "time_end": "03:16:26",
  "summary": "机器转写支持比较不同交易产品的开平仓成本及其对交易的影响。",
  "conditions": "仅定位2026-05-27第53段03:13:42至03:16:26。产品、金额、VIP等级与单双边口径未完整核实，不能沿用精确费用配对或推成现行通用费率。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-27_40946255461841.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-execution-costs",
    "sample_start": "03:13:42",
    "sample_end": "03:16:26",
    "summary": "支持比较加密、股票及原油等产品开平仓成本，并讨论费率对交易和平台收入的影响。",
    "limitations": [
      "ASR出现200万名义仓位与42U/四十多U，以及另笔400多万与4000多U；不能独立确认现有材料中230万vs200万的精确对应。",
      "VIP等级、单边或双边口径与产品不同，不可概括为现行通用费率。",
      "ASR把部分低费产品识别为原油，无法据此认证另一条财报记录中的美股／大饼费用配对。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "a476d602d6e732082854349d0e535768ae006b22a765a383f0c9ea401dd3a89f",
    "wav_sha256_recorded_in_metadata": "a0270d4b9b988da90b4d9c94486cd61476d98da89819644bccae86d31539da7b",
    "persisted_waveform_hash_rechecked": true
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "本窗口对不同产品开平仓成本及其影响的比较"
    ],
    "excluded_claims": [
      "精确产品与金额、手续费配对",
      "同等名义仓位的严格比较",
      "现行通用费率"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## binance-profile-posts · 2026-11-29

```json
{
  "id": "binance-profile-posts",
  "platform": "binance_square",
  "source_date": "2026-11-29",
  "retrieved_date": "2026-11-29",
  "source_url": "https://www.binance.com/zh-CN/square/profile/god_of_trader_tony",
  "summary": "官方主页显示本人交易与资金规模评论，以及多场直播入口。",
  "conditions": "页面未附各帖逐条原始发帖时间戳，采用 2026-11-29 页面核对日作为来源锚点，仅作身份与直播入口验证。",
  "verification": "官方页面文本读取"
}
```

## live-funding-premium-context · 39430681328297 · 2026-04-23

```json
{
  "id": "live-funding-premium-context",
  "platform": "binance_live",
  "source_date": "2026-04-23",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39430681328297",
  "content_id": "39430681328297",
  "block_index": 60,
  "time_start": "03:40:57",
  "time_end": "03:44:45",
  "context_block_indices": [
    59,
    60,
    61
  ],
  "summary": "讨论跨所报价、汇率和现货指数溢价与资金费的关系。",
  "conditions": "发言内发生报价与时区修正。相邻第61段继续说明负费率成因，需要按同步数据复核。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-23_39430681328297.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-funding-premium-context",
    "sample_start": "03:40:57",
    "sample_end": "03:44:45",
    "summary": "支持韩元跨所报价、汇率换算、现货指数溢价与资金费的讨论，并可见报价和时区的即时修正。",
    "limitations": [
      "0.04/0.05/0.052/0.053、77.8及1900万等是ASR所见的变动报价，不能固定为同步数据。",
      "交易所和币种名有误识别；相邻第61段的进一步解释未在本窗口完整核对。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "9349036911d8bf0f56c81bc6fc2a1e9f3642fb35e1a4e2c52bb9c6403172cf8e",
    "wav_sha256_recorded_in_metadata": "1941ed69a781f39fca8f12568cda5296cd3ba873c732fe364a8669f5c7b8de70",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-supply-metric-check · 39973478185177 · 2026-05-05

```json
{
  "id": "live-supply-metric-check",
  "platform": "binance_live",
  "source_date": "2026-05-05",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39973478185177",
  "content_id": "39973478185177",
  "block_index": 47,
  "time_start": "02:41:54",
  "time_end": "02:45:37",
  "context_block_indices": [
    46,
    47,
    48
  ],
  "summary": "交叉比较流通市值与完全稀释估值，同时讨论解锁事件。",
  "conditions": "具体数字及项目方行为预期来自当时转述，核对代币发行安排与数据定义。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-05_39973478185177.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-supply-metric-check",
    "sample_start": "02:41:54",
    "sample_end": "02:45:37",
    "summary": "支持交叉查看流通市值与FDV，并讨论解锁延迟及潜在抛压。",
    "limitations": [
      "6亿/6.1亿、乘5等为发言人的当时估算；代币名及CoinGecko/CoinMarketCap识别不稳定，未核实供应表。",
      "项目方是否会压价属主观预期，未验证其行为。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "32bab438140d1aeb9f42a278192f09555eb024efd7432034e4477df8f84a0d74",
    "wav_sha256_recorded_in_metadata": "debd085e5c59b15253b944944eeb4a7f253c658fa3906a5526afc58d00736959",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-session-pattern · 40962162042226 · 2026-05-27

```json
{
  "id": "live-session-pattern",
  "platform": "binance_live",
  "source_date": "2026-05-27",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=40962162042226",
  "content_id": "40962162042226",
  "block_index": 12,
  "time_start": "00:45:29",
  "time_end": "00:48:34",
  "context_block_indices": [
    11,
    12,
    13
  ],
  "summary": "在几个交易日的观察基础上利用特定时段的相对弱势。",
  "conditions": "样本较短，关于地区投资者偏好的推测缺乏独立验证。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-27_40962162042226.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-session-pattern",
    "sample_start": "00:45:29",
    "sample_end": "00:48:34",
    "summary": "支持以连续几天的亚盘、美股时段表现概括规律，并讨论利用这一时段差异。",
    "limitations": [
      "三天／第四天等是当时自述，样本短；未核实地区投资者偏好、统计规律或未来有效性。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "00257a1908a6d59f158653d76d7d916d3bd5e1b4a84e7c07522d8f1122558372",
    "wav_sha256_recorded_in_metadata": "2d0063eae7d9065f9d2d190cd8c0d3c988e1825825006cdecbd4302931177841",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-stale-close-premium · 41223253330586 · 2026-06-02

```json
{
  "id": "live-stale-close-premium",
  "platform": "binance_live",
  "source_date": "2026-06-02",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=41223253330586",
  "content_id": "41223253330586",
  "block_index": 7,
  "time_start": "00:24:02",
  "time_end": "00:27:40",
  "context_block_indices": [
    6,
    7,
    8
  ],
  "summary": "比较美股夜盘现价、旧收盘价、代币化现货及合约报价。",
  "conditions": "相邻第8段承接价差讨论。具体美股及期权交易时间按产品核实。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-02_41223253330586.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-stale-close-premium",
    "sample_start": "00:24:02",
    "sample_end": "00:27:40",
    "summary": "支持区分夜盘现价与旧收盘价，讨论相关报价之间的价差及交易时段。",
    "limitations": [
      "股票代码及代币化现货／合约产品名称不稳定，具体产品配对、219等价格和实际套利空间未核实。",
      "相邻第8段未由本窗完整覆盖；交易时段及期权规则需依产品另查。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "7c86dbf65aed2fef8c3dd1a92001563abf495110ed15459c188bf38897148865",
    "wav_sha256_recorded_in_metadata": "d6dc8cdbf6f4d162b5082456c57247c7f4ba6f77c69f77975cc57137cf8b2806",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-giveback-urge · 39358752732818 · 2026-04-21

```json
{
  "id": "live-giveback-urge",
  "platform": "binance_live",
  "source_date": "2026-04-21",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39358752732818",
  "content_id": "39358752732818",
  "block_index": 19,
  "time_start": "01:06:12",
  "time_end": "01:09:15",
  "context_block_indices": [
    18,
    19,
    20
  ],
  "summary": "描述大额浮盈回吐后想赚回账户前高的冲动，最后等待理由更清楚的机会。",
  "conditions": "相邻段交代带单影响退出的背景，账户和听众条件不同。",
  "verification": "第三方转写与相邻段阅读；2026-11-30从公开原始回放抽取01:06:12—01:07:42并独立ASR交叉对照，操作冲动与等待条件的主旨一致；币名、金额及原声逐句人工核听待补充",
  "audio_crosscheck": {
    "date": "2026-11-30",
    "source_url": "https://bin.bnbstatic.com/static/live-ag/39358752732818/39358752732818.mp4",
    "sample_start": "01:06:12",
    "sample_end": "01:07:42",
    "method": "faster-whisper base CPU int8 independent ASR",
    "manual_listening": false,
    "result": "主要情绪与动作语义对应；专名、数字存在识别差异"
  },
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-21_39358752732818.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-giveback-urge",
    "sample_start": "01:06:12",
    "sample_end": "01:09:15",
    "summary": "支持浮盈回吐后想做回来、想操作的心理，以及等更清楚的交易信号的主旨。",
    "limitations": [
      "账户前高、金额、精确亏损比例及情绪语气未单独确认。",
      "本次仅审查2026-12-31保存的183秒完整索引窗；既有2026-11-30的90秒采样记录作为历史保留，不作为本次完成凭据。",
      "带单影响退出的相邻背景未在本窗完整核验。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "795211870347c666695388b00650b3e624fa71e855616692072cbf76aaa63424",
    "wav_sha256_recorded_in_metadata": "c2068dbf3654affe20029ddcf60394ff4dc9bd0ccda12a9580ab02b4f2b507b6",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-pyramiding-loss-review · 39535744974258 · 2026-04-25

```json
{
  "id": "live-pyramiding-loss-review",
  "platform": "binance_live",
  "source_date": "2026-04-25",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39535744974258",
  "content_id": "39535744974258",
  "block_index": 7,
  "time_start": "00:26:58",
  "time_end": "00:30:04",
  "context_block_indices": [
    6,
    7,
    8
  ],
  "summary": "同段回顾盈利扩仓与ETH加仓提高杠杆后较大止损。",
  "conditions": "金额和倍数按自述记录，前后有多笔交易，交割单待核对。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-25_39535744974258.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-pyramiding-loss-review",
    "sample_start": "00:26:58",
    "sample_end": "00:30:04",
    "summary": "支持同窗回顾盈利后的扩仓、ETH加仓提高倍数及随后较大止损。",
    "limitations": [
      "十八倍、五万五千、六万七千等只是ASR捕获的自述数字，未确认分母、单笔归属、成交或净损益。",
      "窗内涉及多笔交易，不能把所有数字拼接为一份完整实盘账本。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "278de23ad1704a6eca3f782ab23f557820500a7d0641925b0da90cecbe37486b",
    "wav_sha256_recorded_in_metadata": "1c6930721224f9092734e75181ca60c9280b8d094c7529332fd3a39ec1f7fefd",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-breakeven-net-loss · 39340302818737 · 2026-04-21

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "live-breakeven-net-loss",
  "platform": "binance_live",
  "source_date": "2026-04-21",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39340302818737",
  "content_id": "39340302818737",
  "block_index": 11,
  "time_start": "00:35:20",
  "time_end": "00:38:35",
  "context_block_indices": [
    10,
    11,
    12
  ],
  "summary": "机器转写支持该窗口报告某笔交易仍有亏损；保本止损的准确标签待核。",
  "conditions": "保本止损标签仅见既有字幕摘要。费用、资金费、滑点和成交价格均未分项核实，不能把亏损归因于某一种成本，也不能认证实际净损益。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-21_39340302818737.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "partially_supported",
    "reason_code": "composite_claim_not_fully_supported",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-breakeven-net-loss",
    "sample_start": "00:35:20",
    "sample_end": "00:38:35",
    "summary": "独立ASR支持该窗报告某笔交易仍有亏损；未稳定识别保本止损这一标签，组合主张仅部分支持。",
    "limitations": [
      "保本止损的准确用词仍仅由既有档案摘要支持，不能升级为已由本次ASR完整核验。",
      "559等金额、币名及开平仓价格不稳定；无法区分手续费、资金费、滑点与其他损失，也未验证实际净亏。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "1ecba645565cc9a7c94656041a690bb02f1842440fa3cfb0515a0c3e8dfc42fa",
    "wav_sha256_recorded_in_metadata": "8fecfb0d2ca82d77a876455fc386eaeb26c8c7b249e7d0321dc016ec266b1afa",
    "persisted_waveform_hash_rechecked": true
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "窗口中报告某笔交易仍有亏损的语义"
    ],
    "excluded_claims": [
      "本人准确使用保本止损标签",
      "精确金额、币名和开平仓价格",
      "实际净亏及其手续费、资金费或滑点分项"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## live-listing-conditions · 39345637060929 · 2026-04-21

```json
{
  "id": "live-listing-conditions",
  "platform": "binance_live",
  "source_date": "2026-04-21",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39345637060929",
  "content_id": "39345637060929",
  "block_index": 52,
  "time_start": "03:06:45",
  "time_end": "03:10:23",
  "context_block_indices": [
    51,
    52,
    53
  ],
  "summary": "讨论交易所上币事件在不同筹码与市值条件下的表现差异。",
  "conditions": "相邻第53段继续指出上涨后追入的难度，保留当时条件。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-21_39345637060929.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-listing-conditions",
    "sample_start": "03:06:45",
    "sample_end": "03:10:23",
    "summary": "支持韩国交易所上币事件在筹码清洗、市值等条件下可能表现不同。",
    "limitations": [
      "代币名被识别为Base等，3000万市值为当时自述，不能确定真实项目与数值。",
      "相邻第53段关于追涨困难的内容未在本窗口完整核对。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "6e732e0050545e598697e184764613c2cb08a42e568049de8a3005d253bfa6c1",
    "wav_sha256_recorded_in_metadata": "7248bffcca2cf0bd26bccdb43b5c4bb269315ebe4a8e4797fb8aa9febc2a9188",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## live-capacity-refusal · 39535744974258 · 2026-04-25

```json
{
  "id": "live-capacity-refusal",
  "platform": "binance_live",
  "source_date": "2026-04-25",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=39535744974258",
  "content_id": "39535744974258",
  "block_index": 77,
  "time_start": "04:30:44",
  "time_end": "04:34:19",
  "context_block_indices": [
    76,
    77,
    78
  ],
  "summary": "认为自身头寸占总持仓比例较高而放弃交易，并评估起涨点附近的支撑。",
  "conditions": "总持仓、订单簿深度和可成交量需分别核实。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-25_39535744974258.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "supported_with_limits",
    "reason_code": "main_semantic_claim_supported_with_limits",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-capacity-refusal",
    "sample_start": "04:30:44",
    "sample_end": "04:34:19",
    "summary": "支持因为总持仓太低、本人难以参与而放弃，以及在第二波起涨点考虑部分退出的讨论。",
    "limitations": [
      "ASR中的400万与1%相互搭配不清，不能确认分母、头寸大小或比例。",
      "1.36的指标指向不稳定，不把总持仓等同订单簿深度或可成交量。",
      "只核对本索引时间窗；相邻上下文段没有因为被列出而自动获得核验。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "3dd549a0f03b037cb4613dd72394e710a29cd31f1584e46427db76644859db2a",
    "wav_sha256_recorded_in_metadata": "15ae9d44137a4a03806992ba75df4b3df6030b0b977c094f3b6b4879b6faf483",
    "persisted_waveform_hash_rechecked": true
  }
}
```

## x-exchange-data-fields · 2024-07-13 16:11 · UTC

```json
{
  "id": "x-exchange-data-fields",
  "platform": "x",
  "source_date": "2024-07-13 16:11",
  "source_url": "https://x.com/thankUcrypto/status/1812157894311444786",
  "archive_key": "1812157894311444786",
  "summary": "强调手续费、资金费、标记价、最新价和订单触发口径的基础知识。",
  "conditions": "具体机制以交易所对应产品说明核对，保留其原文的经验性表述。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持熟悉交易数据字段及区分手续费率与手续费。 限制：资金费、标记价、最新价与订单触发口径位于未取得内容或图片，不能逐项确认。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持熟悉交易数据字段及区分手续费率与手续费。 限制：资金费、标记价、最新价与订单触发口径位于未取得内容或图片，不能逐项确认。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "b8b4e5dddff8bb2b2b75f553653f22cc46b7be9d94333b4f968f0e97b8f65d91",
    "inner_status_ids": [
      "1812157894311444786"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-price-versus-supply · 2025-04-02 05:25 · UTC

```json
{
  "id": "x-price-versus-supply",
  "platform": "x",
  "source_date": "2025-04-02 05:25",
  "source_url": "https://x.com/thankUcrypto/status/1907303358123442431",
  "archive_key": "1907303358123442431",
  "summary": "指出低流通代币的价格跌幅与流通市值变化可能显著不同。",
  "conditions": "检查期间流通供给变化及市值计算口径。",
  "verification": "索引所述范围已由一方X嵌入响应核验。可见段落支持低流通币价格大跌而市值未同步变化，并提出观察价格与流通市值关系。 限制：只核验作者提出的关系与例子，未独立核对供给序列、市值计算或图片。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "可见段落支持低流通币价格大跌而市值未同步变化，并提出观察价格与流通市值关系。 限制：只核验作者提出的关系与例子，未独立核对供给序列、市值计算或图片。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "fd70cf526f39d82ff4498656eea379616bfe674795f915ef2a5a52c6f89645bb",
    "inner_status_ids": [
      "1907303358123442431"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-new-token-conditions · 2025-05-16 02:04 · UTC

```json
{
  "id": "x-new-token-conditions",
  "platform": "x",
  "source_date": "2025-05-16 02:04",
  "source_url": "https://x.com/thankUcrypto/status/1923197913607569845",
  "archive_key": "1923197913607569845",
  "summary": "NXPC案例同时包含估值供给风险、横盘行为和跌破后的退出条件。",
  "conditions": "数值与判断为2025年5月历史自述，具体币量字段待核对。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持NXPC多单自述、估值与流通供给风险及额外解锁的判断。 限制：横盘行为与跌破退出条件未显示；币量字段和成交未独立核对。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持NXPC多单自述、估值与流通供给风险及额外解锁的判断。 限制：横盘行为与跌破退出条件未显示；币量字段和成交未独立核对。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "496f7bc6ee5bbbd5794879750b2aba0573b115e8bfd77c52c0d293754362cca4",
    "inner_status_ids": [
      "1923197913607569845"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-regime-and-cost-basis · 2025-12-18 15:40 · UTC

```json
{
  "id": "x-regime-and-cost-basis",
  "platform": "x",
  "source_date": "2025-12-18 15:40",
  "source_url": "https://x.com/thankUcrypto/status/2001678874531500443",
  "archive_key": "2001678874531500443",
  "summary": "趋势与震荡期待不同利润空间，成本、杠杆和资金规模共同影响退出。",
  "conditions": "该帖提到的成本和持有计划限于当时账户。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持震荡与趋势的利润预期不同。 限制：成本、杠杆、资金规模及当时账户持有计划未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持震荡与趋势的利润预期不同。 限制：成本、杠杆、资金规模及当时账户持有计划未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "72c3e794f470eed60f89864344d049523fcbed3b593567ec475ce3fdbd9da529",
    "inner_status_ids": [
      "2001678874531500443"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## radio-news-continuation · 2025-07-18

```json
{
  "id": "radio-news-continuation",
  "platform": "binance_radio",
  "source_date": "2025-07-18",
  "source_url": "https://x.com/i/broadcasts/1mnGegRVrvoxX",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/02_binance_radio_20250718.md",
  "time_start": "00:56:04",
  "time_end": "01:01:29",
  "time_precision": "所在章节的起止时间，具体句子的精确时间待核验",
  "speaker": "熬鹰",
  "summary": "新闻后是否存在第二波取决于行情和后续买盘承接，其他阶段追入可能被套。",
  "conditions": "主持人与听众问题已按说话人区分，采用该章节内作者回答。",
  "verification": "第三方电台逐字稿选读，未逐句核听原声"
}
```

## radio-judgment-components · 2025-07-18

```json
{
  "id": "radio-judgment-components",
  "platform": "binance_radio",
  "source_date": "2025-07-18",
  "source_url": "https://x.com/i/broadcasts/1mnGegRVrvoxX",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/02_binance_radio_20250718.md",
  "time_start": "00:56:04",
  "time_end": "01:01:29",
  "time_precision": "所在章节的起止时间，具体句子的精确时间待核验",
  "speaker": "熬鹰",
  "summary": "建议尽量将盘感拆为形态、指标和当时达到的具体买入条件。",
  "conditions": "主持人与听众问题已按说话人区分，采用该章节内作者回答。",
  "verification": "第三方电台逐字稿选读，未逐句核听原声"
}
```

## x-low-leverage-origin · 2024-07-10 06:40 · UTC

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "x-low-leverage-origin",
  "platform": "x",
  "source_date": "2024-07-10 06:40",
  "source_url": "https://x.com/thankUcrypto/status/1810927083037868354",
  "archive_key": "1810927083037868354",
  "summary": "2024年可见段落表达对一倍以上杠杆的负面判断，并强调独立决策。",
  "conditions": "仅作当时个人观点；账户权益分母及流水未知。反复爆仓、带单责任和拉长持仓周期的细节未获本次可见原帖支持。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持一倍以上杠杆属赌博的个人判断及独立决策。 限制：反复爆仓、带单责任与拉长持仓周期的自述未显示，图片未读取。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持一倍以上杠杆属赌博的个人判断及独立决策。 限制：反复爆仓、带单责任与拉长持仓周期的自述未显示，图片未读取。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "bdf1ddd2c5afe2318c97012829831ea9dff2be448498706f6052e126b2446b90",
    "inner_status_ids": [
      "1810927083037868354"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "2024-07-10可见段落中的杠杆价值判断和独立决策观点"
    ],
    "excluded_claims": [
      "该帖中反复爆仓、带单责任和拉长持仓周期的详细自述",
      "账户权益、完整交易流水及跟单结果"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## x-low-leverage-trade-review · 2025-03-11 03:30 · UTC

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "x-low-leverage-trade-review",
  "platform": "x",
  "source_date": "2025-03-11 03:30",
  "source_url": "https://x.com/thankUcrypto/status/1899301797225025701",
  "archive_key": "1899301797225025701",
  "summary": "2025年可见回顾谈及行情热点、资金增长与超高杠杆；收益未经独立验证。",
  "conditions": "具体2024题材及多数1至3倍、部分5倍的说法未出现在本次可见段，不能据此认定其常用倍数或还原逐笔风险。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持回顾靠行情热点增长资金及谈及超高杠杆的叙述。 限制：多个具体2024题材及多数1至3倍、部分5倍未显示，资金增长和杠杆未独立验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持回顾靠行情热点增长资金及谈及超高杠杆的叙述。 限制：多个具体2024题材及多数1至3倍、部分5倍未显示，资金增长和杠杆未独立验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "d18cc8ed3ea696e86f3f52f577cb6116b55b9a7bd361ad1af7b6a3196c1e1158",
    "inner_status_ids": [
      "1899301797225025701"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "2025-03-11可见段落中对行情热点、资金增长与超高杠杆的回顾"
    ],
    "excluded_claims": [
      "多数交易1至3倍、部分5倍的比例或常态结论",
      "具体2024题材与逐笔账户背景",
      "经审计的收益与杠杆"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## x-challenge-account-start · 2026-04-18 13:19 · UTC

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "x-challenge-account-start",
  "platform": "x",
  "source_date": "2026-04-18 13:19",
  "source_url": "https://x.com/thankUcrypto/status/2045492385917153611",
  "archive_key": "2045492385917153611",
  "summary": "2026-04-18可见段落自述RAVE跌破后做空及其后走势。",
  "conditions": "本帖可见段未支持1万USDT挑战账户、ALICE交易或当天整体盈利，不能将它单独当作挑战资金证明；另查live-leverage-reference并保留其限制。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持RAVE跌破做空、随后横盘及下跌的交易自述。 限制：1万USDT挑战账户、ALICE交易及一天整体盈利不在可见段，图片未读取。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持RAVE跌破做空、随后横盘及下跌的交易自述。 限制：1万USDT挑战账户、ALICE交易及一天整体盈利不在可见段，图片未读取。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "411f94da9e5b722f63f14f5fa0dd525bac02971b49097ff3773152780cd2d095",
    "inner_status_ids": [
      "2045492385917153611"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "2026-04-18可见段落中的RAVE做空自述"
    ],
    "excluded_claims": [
      "本帖中的1万USDT挑战账户、ALICE交易和当天整体盈利",
      "该帖各单名义杠杆、完整交割单及整体资产"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## x-short-vs-top-picking · 2026-08-25 20:56 · UTC

【隔离待核】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "x-short-vs-top-picking",
  "platform": "x",
  "source_date": "2026-08-25 20:56",
  "source_url": "https://x.com/thankUcrypto/status/2092355382555578812",
  "archive_key": "2092355382555578812",
  "summary": "请求帖与返回正文的帖子身份冲突；本条仅保留定位信息，暂不用于归属做空或摸顶观点。",
  "conditions": "原索引日期和URL仅作查找线索，未获归属确认；不得将返回正文改挂到另一帖子或据此修正日期。做空条件改查x-no-short-without-weakness。",
  "verification": "请求帖身份冲突，索引归属未核验。返回文本谈及做空快进快出及弱势信号，但不能归属于请求的帖子ID。 限制：请求2092355382555578812，正文日期锚点却为1947300454343537139（2025-07-21），两次重试相同。牛市摸顶大亏及另引2026-08-31帖亦未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "unverified",
  "verification_note": "返回文本谈及做空快进快出及弱势信号，但不能归属于请求的帖子ID。 限制：请求2092355382555578812，正文日期锚点却为1947300454343537139（2025-07-21），两次重试相同。牛市摸顶大亏及另引2026-08-31帖亦未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "88d3a9de1ae31cf39c722e9946a0c6ddca758ad4cc1820bf770fc0bcd4d5f5dc",
    "inner_status_ids": [
      "1947300454343537139"
    ],
    "identity_consistent": false,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  },
  "citation_scope": {
    "status": "quarantined",
    "review_date": "2026-12-31",
    "supported_claims": [],
    "excluded_claims": [
      "请求2092355382555578812的本人观点与发言日期",
      "牛市摸顶大亏及另引2026-08-31帖的完整表述"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## x-no-short-without-weakness · 2026-08-09 06:34 · UTC

```json
{
  "id": "x-no-short-without-weakness",
  "platform": "x",
  "source_date": "2026-08-09 06:34",
  "source_url": "https://x.com/thankUcrypto/status/2086340408263770130",
  "archive_key": "2086340408263770130",
  "summary": "4小时级别未现阴线前不做空，只做顺势多单波段；小币需待持仓量起来再放大仓位。",
  "conditions": "4小时K线为当时盘面观察举例，实际应用需核对标的持仓量与流动性。",
  "verification": "索引所述范围已由一方X嵌入响应核验。可见段落支持当时4小时无阴线不做空、只做多单波段，以及等待小币持仓量上升再加仓的个人判断。 限制：这是当时经验判断，不能推出普遍安全性；未独立核对K线或持仓量。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "可见段落支持当时4小时无阴线不做空、只做多单波段，以及等待小币持仓量上升再加仓的个人判断。 限制：这是当时经验判断，不能推出普遍安全性；未独立核对K线或持仓量。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "d62e19d169fdcfed483983ca6a2bba66f676e38650bf4028b6cce3ae41e2baf7",
    "inner_status_ids": [
      "2086340408263770130"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-ath-staggered-tp · 2026-09-04 06:18 · UTC

```json
{
  "id": "x-ath-staggered-tp",
  "platform": "x",
  "source_date": "2026-09-04 06:18",
  "source_url": "https://x.com/thankUcrypto/status/2095758457182020031",
  "archive_key": "2095758457182020031",
  "summary": "历史新高突破后不猜顶，以突破前高震荡位为新起点分档止盈并保留底仓。",
  "conditions": "20%、50%、70%与留3成仓位为该笔ZEC案例做法，不同资产波动率需调整比例。",
  "verification": "索引所述范围已由一方X嵌入响应核验。可见段落支持ZEC新高后不猜顶，以880突破为基点分档止盈并保留三成仓位的计划。 限制：20%、50%、70%及目标1200是当笔计划自述，未验证实际成交或实现收益。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "可见段落支持ZEC新高后不猜顶，以880突破为基点分档止盈并保留三成仓位的计划。 限制：20%、50%、70%及目标1200是当笔计划自述，未验证实际成交或实现收益。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "e6d5588d48dac7e1fe47d3a974d468baa3b738dbbf2a4e01a9e36e6b186aedc3",
    "inner_status_ids": [
      "2095758457182020031"
    ],
    "identity_consistent": true,
    "ellipsis_present": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-long-short-ratio-squeeze · 2025-03-29 03:47 · UTC

```json
{
  "id": "x-long-short-ratio-squeeze",
  "platform": "x",
  "source_date": "2025-03-29 03:47",
  "source_url": "https://x.com/thankUcrypto/status/1905829161035600298",
  "archive_key": "1905829161035600298",
  "summary": "极端空头比例配合大资金多头持仓不动与圆弧底/收敛形态时，上涨可逐级触发空单止损推升价格。",
  "conditions": "需同时核对圆弧底/收敛结构与现货套保背景，不可仅凭单一空头比例推断挤空。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持作者把极端多空比与大资金多头、圆弧底或收敛联系起来。 限制：逐级空单止损推升价格及现货套保背景不在可见段；多空比解释是作者观点。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持作者把极端多空比与大资金多头、圆弧底或收敛联系起来。 限制：逐级空单止损推升价格及现货套保背景不在可见段；多空比解释是作者观点。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "4a035c99daac709c3663ab07d5692bd0904088c21bf6c301bcb05eb55551076d",
    "inner_status_ids": [
      "1905829161035600298"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-path-dependence-and-ceiling · 2025-03-29 10:23 · UTC

```json
{
  "id": "x-path-dependence-and-ceiling",
  "platform": "x",
  "source_date": "2025-03-29 10:23",
  "source_url": "https://x.com/thankUcrypto/status/1905928891296014569",
  "archive_key": "1905928891296014569",
  "summary": "警惕路径依赖与“不信邪”逆势摸空强币；同日另述5000万市值以下究极PVP及龙头抬升板块天花板。",
  "conditions": "结合 2025-03-29 同日 1905837387638518187 与 1905942089226956919 帖子理解板块容量与龙头上限。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。主帖支持警惕路径依赖及逆势摸空；关联1905942089226956919支持龙头抬高板块市值天花板。 限制：关联1905837387638518187亦截断，其可见内容未支持5000万市值以下究极PVP，该复合摘要只能部分核验。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "主帖支持警惕路径依赖及逆势摸空；关联1905942089226956919支持龙头抬高板块市值天花板。 限制：关联1905837387638518187亦截断，其可见内容未支持5000万市值以下究极PVP，该复合摘要只能部分核验。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:05:59+00:00",
    "response_sha256": "a1af082a08dcaf2b78c3e82987b181055dd226d7aa423dac96a2951803e8c489",
    "inner_status_ids": [
      "1905928891296014569"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json",
    "related_sources": [
      {
        "post_id": "1905837387638518187",
        "source_url": "https://x.com/thankUcrypto/status/1905837387638518187",
        "verification_status": "partial",
        "observed_at_utc": "2026-12-31T09:06:00+00:00",
        "response_sha256": "af025fde465d9dd35bcaaab112951a6144a6aba61cbf6dd90f0c20bffb083878",
        "supported_scope": "可见段落支持转发教学帖及跟随走势的个人交易方法。",
        "specific_limitations": "文本截断，未显示5000万以下究极PVP；转发目标、教学帖全文和图片未读。"
      },
      {
        "post_id": "1905942089226956919",
        "source_url": "https://x.com/thankUcrypto/status/1905942089226956919",
        "verification_status": "verified",
        "observed_at_utc": "2026-12-31T09:06:00+00:00",
        "response_sha256": "270fb8b39bdfd73316882a35e0db04cf27af8fa9146360c8793b9912a1e38a32",
        "supported_scope": "可见段落支持TST上涨抬升BSC新MEME板块天花板，举6000万到7000万市值例。",
        "specific_limitations": "只是作者板块解释，未独立核对市值或验证因果。"
      }
    ]
  }
}
```

## x-weekend-and-catchup-drop · 2026-10-22 11:55 · UTC

```json
{
  "id": "x-weekend-and-catchup-drop",
  "platform": "x",
  "source_date": "2026-10-22 11:55",
  "source_url": "https://x.com/thankUcrypto/status/2113237843082682570",
  "archive_key": "2113237843082682570",
  "summary": "外盘普跌而加密被少量资金托在高位时，谨防数日内快速补跌；周末偏离回归需在周一股指期货开盘前平仓。",
  "conditions": "结合 2026-09-06 注意力分流减仓及 2026-10-24 周末插针开盘前平仓帖子，对照外盘同步走势核验。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持外盘普跌而加密高位、流动性缺乏及少量资金控盘的作者判断。 限制：数日快速补跌及周一股指期货开盘前平仓未显示；条件所引2026-09-06、2026-10-24帖不在本次42帖范围。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持外盘普跌而加密高位、流动性缺乏及少量资金控盘的作者判断。 限制：数日快速补跌及周一股指期货开盘前平仓未显示；条件所引2026-09-06、2026-10-24帖不在本次42帖范围。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "6edfbcd0bf07dadf8b6386cfb28fac6d8203d98b023551577ec54a62f617e339",
    "inner_status_ids": [
      "2113237843082682570"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-data-day-cross-asset-exit · 2026-11-13 14:08 · UTC

```json
{
  "id": "x-data-day-cross-asset-exit",
  "platform": "x",
  "source_date": "2026-11-13 14:08",
  "source_url": "https://x.com/thankUcrypto/status/2121243901801701402",
  "archive_key": "2121243901801701402",
  "summary": "宏观数据日属流动性博弈，观察到对数据最敏感的黄金（XAU）向下插针时，带杠杆多单立即触发止盈离场。",
  "conditions": "该案例为 PPI 数据日实盘处理，跨市场最敏感标的随当期宏观主题变化。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持PPI数据日的流动性博弈及追涨、止损空单推动反弹的观点。 限制：黄金XAU向下插针、带杠杆多单立即止盈离场未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "可见段落支持PPI数据日的流动性博弈及追涨、止损空单推动反弹的观点。 限制：黄金XAU向下插针、带杠杆多单立即止盈离场未显示。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "33f14deb7835f34de7c859cad9c69dc16b794f25d42a14fe6a0b7431fdbb1eb8",
    "inner_status_ids": [
      "2121243901801701402"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-cycle-ma120-discipline · 2026-11-13 02:29 · UTC

```json
{
  "id": "x-cycle-ma120-discipline",
  "platform": "x",
  "source_date": "2026-11-13 02:29",
  "source_url": "https://x.com/thankUcrypto/status/2121067893916041341",
  "archive_key": "2121067893916041341",
  "summary": "跌破日线MA120后警示逆周期死多；总结“赚钱赚认知的钱，亏钱返贫往往亏在周期”。",
  "conditions": "结合同日 2121079891747860719 对周期敬畏的表述，核对当前大周期均线与流动性位置。",
  "verification": "索引所述范围已由一方X嵌入响应核验。主帖支持跌破日线MA120后警示做多及认知获利、周期亏损的总结；关联2121079891747860719支持敬畏周期。 限制：均线、价格与亏损归因只核验来源表述，未独立计算历史行情或证明因果。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "主帖支持跌破日线MA120后警示做多及认知获利、周期亏损的总结；关联2121079891747860719支持敬畏周期。 限制：均线、价格与亏损归因只核验来源表述，未独立计算历史行情或证明因果。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "94e0f2c7e74c6622ffa6fd89cfc763f843ac2c22bcca7454214c0bce8c9e5179",
    "inner_status_ids": [
      "2121067893916041341"
    ],
    "identity_consistent": true,
    "ellipsis_present": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json",
    "related_sources": [
      {
        "post_id": "2121079891747860719",
        "source_url": "https://x.com/thankUcrypto/status/2121079891747860719",
        "verification_status": "verified",
        "observed_at_utc": "2026-12-31T09:06:01+00:00",
        "response_sha256": "ce3836bc89a1b31c48d748d788ac1200a4eadc29f24ce9b2a6c8924b687ef9c9",
        "supported_scope": "可见段落支持交易手法多样而周期仍构成约束的作者观点。",
        "specific_limitations": "仅为观点来源核验，不是周期决定结果的实证验证。"
      }
    ]
  }
}
```

## x-position-bias-and-positioning · 2026-03-31 17:17 · UTC

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "x-position-bias-and-positioning",
  "platform": "x",
  "source_date": "2026-03-31 17:17",
  "source_url": "https://x.com/thankUcrypto/status/2039029392706568437",
  "archive_key": "2039029392706568437",
  "summary": "主帖可见段落讨论持仓会影响对宏观消息的解读。",
  "conditions": "仅转述2026-03-31主帖可见观点。关联2119888081277124859存在身份冲突，不用它证明2026-11-09发言或高低位消息定价。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。主帖可见段落支持持仓影响宏观消息解读的观点。 限制：关联2119888081277124859内层锚点为2099801682448158847（2026-09-15），与请求2026-11-09帖冲突；高位利好兑现与低位利空出尽的后半摘要未可靠核验。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "主帖可见段落支持持仓影响宏观消息解读的观点。 限制：关联2119888081277124859内层锚点为2099801682448158847（2026-09-15），与请求2026-11-09帖冲突；高位利好兑现与低位利空出尽的后半摘要未可靠核验。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "eee01976d50a19b1838a0780d0c255bfb92cacc0a6625bcc95fdaf5b396ac5d1",
    "inner_status_ids": [
      "2039029392706568437"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json",
    "related_sources": [
      {
        "post_id": "2119888081277124859",
        "source_url": "https://x.com/thankUcrypto/status/2119888081277124859",
        "verification_status": "unverified",
        "observed_at_utc": "2026-12-31T09:06:00+00:00",
        "response_sha256": "87550bbacadcae0ac623a39f18d946b82aa298c7ac84fd1d2ca83237c13d4f2a",
        "supported_scope": "可见返回文本讨论市场高位与看跌共识，但其来源身份冲突。",
        "specific_limitations": "请求2119888081277124859，内层日期锚点为2099801682448158847（2026-09-15），两次重试相同。不能证明2026-11-09帖或高低位消息定价的完整摘要。"
      }
    ]
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "主帖可见段落中持仓影响宏观消息解读的观点"
    ],
    "excluded_claims": [
      "关联2119888081277124859的归属与2026-11-09日期",
      "据该关联帖归属高位利好兑现、低位利空出尽的完整结论"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## interview-okx-ev-and-capital · 2025-10-13

```json
{
  "id": "interview-okx-ev-and-capital",
  "platform": "official_interview",
  "source_date": "2025-10-13",
  "source_url": "https://x.com/mia_okx/article/1977680604188803327",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/03_okx_revisit_20251013.md",
  "summary": "OKX复采强调盈亏比高于胜率（防一单吞掉九单利润）、不用影响生活的钱交易、水上交易与大回撤后震荡滚仓重建。",
  "conditions": "媒体整理稿形式发布，复采中的16小时翻盘属极端波动个案，强调“经历不可复制”。",
  "verification": "第三方档案整理文稿全文阅读，媒体编辑整理"
}
```

## weibo-chart-outside-work · 2024-07-15

```json
{
  "id": "weibo-chart-outside-work",
  "platform": "weibo",
  "source_date": "2024-07-15",
  "source_url": "https://www.xtradingtime.com/quotes/allincrypto/65-posts/",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/weibo/01_weibo_2022_2025_full_timeline.md",
  "archive_key": "wb_c65_44",
  "summary": "提出“交易在图表内，用功在图表外”，强调无法用一句话说清为什么做、怎么做、何时离场的交易就没必要做。",
  "conditions": "微博经典长文归档，日期按归档近似日期标注；技术指标仅作观察辅助。",
  "verification": "第三方微博归档全文阅读"
}
```

## weibo-negative-basis-and-tiering · 2023-09-15

```json
{
  "id": "weibo-negative-basis-and-tiering",
  "platform": "weibo",
  "source_date": "2023-09-15",
  "source_url": "https://www.xtradingtime.com/quotes/allincrypto/65-posts/",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/weibo/01_weibo_2022_2025_full_timeline.md",
  "archive_key": "wb_c65_17",
  "summary": "以CYBER期现严重负溢价为例说明主力压期货诱多反向收割，另结合机构视角说明大饼、主流与山寨的流动性分层出货差异。",
  "conditions": "结合 2022-05-15 wb_c65_02 分层流动性案例阅读，具体价差与持仓随品种变化。",
  "verification": "第三方微博归档全文阅读"
}
```

## x-cross-exchange-transfer-friction · 2023-10-24 16:20 · UTC+8

```json
{
  "id": "x-cross-exchange-transfer-friction",
  "platform": "x",
  "source_date": "2023-10-24 16:20",
  "source_url": "https://x.com/thankUcrypto/status/1716731361309184043",
  "archive_key": "1716731361309184043",
  "summary": "Upbit MINA 高溢价案例：跨所套利与溢价判断须核对链上充值支持网络与主流所提币库存，通道受阻维持溢价而提币落地易砸盘。",
  "conditions": "来自 X 线程补全归档，具体充值网络与充提状态随交易所实时调整。",
  "verification": "索引所述范围已由一方X嵌入响应核验。可见段落支持Upbit MINA溢价、仅Mina网络充值、币安提币库存不足及转入后可能卖压的作者解释。 限制：只核验历史来源表述，未独立检查当时库存、链上转账、充提规则或套利成交。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "source_timezone": "UTC+8",
  "verification_status": "verified",
  "verification_note": "可见段落支持Upbit MINA溢价、仅Mina网络充值、币安提币库存不足及转入后可能卖压的作者解释。 限制：只核验历史来源表述，未独立检查当时库存、链上转账、充提规则或套利成交。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "5f2393eb654b3908286ae7b521057223432e981764e1b4b3a9a026f84f4917f5",
    "inner_status_ids": [
      "1716731361309184043"
    ],
    "identity_consistent": true,
    "ellipsis_present": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## radio-compound-vs-rolling · 2025-07-18

```json
{
  "id": "radio-compound-vs-rolling",
  "platform": "binance_radio",
  "source_date": "2025-07-18",
  "source_url": "https://x.com/i/broadcasts/1mnGegRVrvoxX",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/02_binance_radio_20250718.md",
  "time_start": "00:50:22",
  "time_end": "00:56:04",
  "time_precision": "所在章节的起止时间，具体句子的精确时间待核验",
  "speaker": "熬鹰",
  "summary": "区分“平仓后用新本金复利”与“单笔趋势内回调/突破滚仓”，指出后者胜率约20%至30%且心理承受要求高。",
  "conditions": "主持人提问与嘉宾回答已区分；后期在部分小币实盘中也使用过浮盈加仓，需分情境核对。",
  "verification": "第三方电台逐字稿全文阅读，未逐句核听原声"
}
```

## radio-batch-vs-allin · 2025-07-18

```json
{
  "id": "radio-batch-vs-allin",
  "platform": "binance_radio",
  "source_date": "2025-07-18",
  "source_url": "https://x.com/i/broadcasts/1mnGegRVrvoxX",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/02_binance_radio_20250718.md",
  "time_start": "00:37:50",
  "time_end": "00:43:44",
  "time_precision": "所在章节的起止时间，具体句子的精确时间待核验",
  "speaker": "熬鹰",
  "summary": "按深度与节奏选择分批限价或一笔进场：主流大深度或突发第二波可一笔进，低深度小币分批挂单成交后再挂下一笔。",
  "conditions": "后半部分亦讨论聪明钱榜单可能筛选出一次性重仓赌运气账户的局限。",
  "verification": "第三方电台逐字稿全文阅读，未逐句核听原声"
}
```

## x-nvda-peer-earnings-preprice · 2026-04-30 14:11 · UTC

```json
{
  "id": "x-nvda-peer-earnings-preprice",
  "platform": "x",
  "source_date": "2026-04-30 14:11",
  "source_url": "https://x.com/thankUcrypto/status/2049854247400095916",
  "archive_key": "2049854247400095916",
  "summary": "同行科技巨头财报暴露AI资本开支不确定性且英伟达相对走弱时，提前预判做空窗口而非等待其自身财报日。",
  "conditions": "结合 2026-05-04/05 2051295448024088773 与 2051716545953575300 空NVDA止盈且账号收益率重回2300%的自述，完整交割单待核验。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。主帖支持同行财报的AI资本开支不确定性可提前影响英伟达定价；关联帖分别自述改做NVDA空单、平空及账户收益率2300%。 限制：相对走弱与提前预判做空窗口未在主帖直接显示。2051295448024088773说转做空而非止盈，2051716545953575300才说平空；收益与成交未独立验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "partial",
  "verification_note": "主帖支持同行财报的AI资本开支不确定性可提前影响英伟达定价；关联帖分别自述改做NVDA空单、平空及账户收益率2300%。 限制：相对走弱与提前预判做空窗口未在主帖直接显示。2051295448024088773说转做空而非止盈，2051716545953575300才说平空；收益与成交未独立验证。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "634f4077ae803e932995f5f70ece3fbaa39b185c946072418a17b34c556107ce",
    "inner_status_ids": [
      "2049854247400095916"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json",
    "related_sources": [
      {
        "post_id": "2051295448024088773",
        "source_url": "https://x.com/thankUcrypto/status/2051295448024088773",
        "verification_status": "verified",
        "observed_at_utc": "2026-12-31T09:06:00+00:00",
        "response_sha256": "745f5002f08ac5e52ad168501aefe4551e014110c10c7547bb8f4805e62e33ed",
        "supported_scope": "可见段落支持作者转做NVDA空单的自述。",
        "specific_limitations": "这条不是空单止盈记录；未见交割单，图片未读取。"
      },
      {
        "post_id": "2051716545953575300",
        "source_url": "https://x.com/thankUcrypto/status/2051716545953575300",
        "verification_status": "verified",
        "observed_at_utc": "2026-12-31T09:06:00+00:00",
        "response_sha256": "d4fb4ae14e0aea5feb188c04f39a4855923f56969a46fa313ec4ae3eaca87961",
        "supported_scope": "可见段落支持作者称已退出英伟达空单、账号收益率重回2300%。",
        "specific_limitations": "收益为本人自述，无独立账本或交割单核验，图片未读。"
      }
    ]
  }
}
```

## x-nvda-chip-cost-basis-dip · 2026-11-10 10:03 · UTC

```json
{
  "id": "x-nvda-chip-cost-basis-dip",
  "platform": "x",
  "source_date": "2026-11-10 10:03",
  "source_url": "https://x.com/thankUcrypto/status/2120094867930087807",
  "archive_key": "2120094867930087807",
  "summary": "抄底英伟达对比美光：回撤至一年区间起点、获利盘清零的头部核心标的优先于仍存大量获利盘的高位标的；同日下午见下游估值缩水与临近CPI即止盈。",
  "conditions": "结合同日 13:46 2120151172153778282 见ANT估值下调及CPI前平仓（“君子不立危墙”）共同阅读。",
  "verification": "索引所述范围已由一方X嵌入响应核验。主帖支持英伟达与美光回撤及一年持有成本的比较；关联2120151172153778282支持ANT估值下调后平多及CPI前退出计划。 限制：均为作者价格解释、消息判断与交易自述，未验证成本分布、ANT消息、宏观事实或交割。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "主帖支持英伟达与美光回撤及一年持有成本的比较；关联2120151172153778282支持ANT估值下调后平多及CPI前退出计划。 限制：均为作者价格解释、消息判断与交易自述，未验证成本分布、ANT消息、宏观事实或交割。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "7c879968b630e154de0f696bc6e916e4301e37a700e53de06390ee8e70d151fa",
    "inner_status_ids": [
      "2120094867930087807"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json",
    "related_sources": [
      {
        "post_id": "2120151172153778282",
        "source_url": "https://x.com/thankUcrypto/status/2120151172153778282",
        "verification_status": "verified",
        "observed_at_utc": "2026-12-31T09:06:00+00:00",
        "response_sha256": "a350eb42541de810e300c45109d78e9a27ca31e4c4328560a776505714d795df",
        "supported_scope": "可见段落支持ANT估值改变后平英伟达多单以及CPI前本有平仓计划的自述。",
        "specific_limitations": "未核验ANT估值、联储言论、CPI或加息判断，成交未独立核验。"
      }
    ]
  }
}
```

## x-nvda-leadership-and-sentiment · 2026-11-12 15:07 · UTC

```json
{
  "id": "x-nvda-leadership-and-sentiment",
  "platform": "x",
  "source_date": "2026-11-12 15:07",
  "source_url": "https://x.com/thankUcrypto/status/2120896324006732148",
  "archive_key": "2120896324006732148",
  "summary": "核心人物罢免风险下区分“短期丧事喜办反弹”与“长期确定性丧失”；此前亦在 2026-11-08 捕捉其负面情绪踩踏波段。",
  "conditions": "结合 2026-11-08 2119551677149921371 与 2026-11-12 2120720964174696753 共同理解事件情绪踩踏与长期基本面破坏的差异。",
  "verification": "索引所述范围已由一方X嵌入响应核验。主帖支持短期反弹与长期确定性下降的区分；关联2119551677149921371及2120720964174696753分别支持情绪踩踏交易自述与罢免风险预测。 限制：人物事件、罢免、公司前景与盈利数字仅确认作者说过，未证实事实或成交。2119551677149921371为11月8日UTC、11月9日UTC+8，索引相关日期未注明时区。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "source_timezone": "UTC",
  "verification_status": "verified",
  "verification_note": "主帖支持短期反弹与长期确定性下降的区分；关联2119551677149921371及2120720964174696753分别支持情绪踩踏交易自述与罢免风险预测。 限制：人物事件、罢免、公司前景与盈利数字仅确认作者说过，未证实事实或成交。2119551677149921371为11月8日UTC、11月9日UTC+8，索引相关日期未注明时区。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "e3f2bc6d24295efdad0f823821c39ea928485cfb8d1137624fea2982cc61a1e1",
    "inner_status_ids": [
      "2120896324006732148"
    ],
    "identity_consistent": true,
    "ellipsis_present": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json",
    "related_sources": [
      {
        "post_id": "2119551677149921371",
        "source_url": "https://x.com/thankUcrypto/status/2119551677149921371",
        "verification_status": "verified",
        "observed_at_utc": "2026-12-31T09:06:00+00:00",
        "response_sha256": "ec5273d2b309d1b4848cc2ebf012700c8ed5a904316e03c793740adb47bd82df",
        "supported_scope": "可见段落支持作者把悲观情绪归因于英伟达人物事件并自述周末交易与带单盈利。",
        "specific_limitations": "不证实人物事件或因果归因，也不证实1M盈利及820万账户金额，图片未读。"
      },
      {
        "post_id": "2120720964174696753",
        "source_url": "https://x.com/thankUcrypto/status/2120720964174696753",
        "verification_status": "verified",
        "observed_at_utc": "2026-12-31T09:06:01+00:00",
        "response_sha256": "5e04b7baffebb1c07b4dd1ece73a2f57f33efb49b28e3b4076a7ad61302f5949",
        "supported_scope": "可见段落支持罢免概率及对英伟达、上下游和AMD影响的作者预测。",
        "specific_limitations": "这是预测和作者消息判断，不能当作罢免已发生或影响已实现的证明。"
      }
    ]
  }
}
```

## live-earnings-prepriced-and-fees · 42269917709001 · 2026-06-26

【限可支持范围】 先按 citation_scope 确认可引用范围；原索引日期和链接不因此获得核验。

```json
{
  "id": "live-earnings-prepriced-and-fees",
  "platform": "binance_live",
  "source_date": "2026-06-26",
  "source_url": "https://www.binance.com/zh-CN/square/audio/replay?id=42269917709001",
  "content_id": "42269917709001",
  "block_index": 17,
  "time_start": "00:53:40",
  "time_end": "00:57:05",
  "summary": "本窗口讨论财报前已大跌消化预期与一直上涨至财报前的不同价格反应。",
  "conditions": "仅引用2026-06-26本窗口的财报情境对比。费用讨论另见2026-05-27的live-execution-costs第53段；不沿用原索引第52段或精确产品与金额配对。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-26_42269917709001.md",
  "audio_verification": {
    "date": "2026-12-31",
    "verification_status": "partially_supported",
    "reason_code": "composite_claim_not_fully_supported",
    "method": "Saved independent faster-whisper base CPU int8 ASR semantic cross-check; no reference text prompts",
    "window_id": "live-earnings-prepriced-and-fees",
    "sample_start": "00:53:40",
    "sample_end": "00:57:05",
    "summary": "本窗口支持财报前已跌约25%消化预期，与一直涨到财报前可能Sell the news的情境对比。",
    "limitations": [
      "本窗口没有支持手续费比较；该部分依赖另一日期的live-execution-costs窗口及档案字幕，属于跨来源综合。",
      "美光、英伟达、海力士等公司及韩国限制杠杆的消息仅为当时转述，未核实公告。",
      "1090/999/899、仓位倍数与获利幅度等ASR数字混乱，未核实交易记录。",
      "费用证据的现有索引是2026-05-27第53段03:13:42—03:16:26，而本条conditions写第52段；本次没有第52段独立ASR，不能将两段视为相同。",
      "230万美股42U与200万大饼4000U的精确产品／金额配对未获得本次ASR支持；相关ASR还把低费产品识别为原油，不能据此定案或擅自反转配对。",
      "第25段最强标的讨论不在本条所引窗口，本次未核验该跨段归纳。"
    ],
    "manual_listening": false,
    "speaker_identity_verified": false,
    "exact_asset_names_verified": false,
    "exact_numbers_verified": false,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/audio-verification.json",
    "asr_sha256": "86bb4b94c1d91361d3f4b2c77660ba2647e4b2f43f696c7234b2591268b326cc",
    "wav_sha256_recorded_in_metadata": "4005c46099978dac6f6c1cc50e4049312c41a46a9f4e4af5769fcb0472b3cdc1",
    "persisted_waveform_hash_rechecked": true
  },
  "citation_scope": {
    "status": "limited",
    "review_date": "2026-12-31",
    "supported_claims": [
      "本窗口对财报前大跌消化预期与上涨至财报前的情境比较"
    ],
    "excluded_claims": [
      "本窗口包含手续费比较或另一日期第25段最强标的讨论",
      "第52段与第53段相同",
      "230万美股42U与200万大饼4000U的精确产品和金额配对"
    ],
    "note": "根据既存核验结果收窄当前引用范围；历史核验状态与报告不变，未新增原声听审、全文或流水认证。"
  }
}
```

## x-kol-filter-no-traders · 2025-10-25 05:57 · UTC

```json
{
  "id": "x-kol-filter-no-traders",
  "platform": "x",
  "source_date": "2025-10-25 05:57",
  "source_url": "https://x.com/thankUcrypto/status/1981963353473118590",
  "archive_key": "1981963353473118590",
  "summary": "买币过滤规则：当一个币没有任何真实交易员提及、却有一堆混圈子KOL大力输出，而自己又看不懂时，坚决不碰；区分解读代币筹码/走势的交易员声音与做融资/合作外在背调的KOL声音，且拒绝用交易所老板合照或二奢品采访背书。",
  "conditions": "同时结合 2026-11-30 X原帖 2127264506099429439（拒绝用合照做背书与二奢采访，“你认识谁不重要，谁认识你很重要”）。",
  "verification": "第三方原帖档案全文阅读，并交叉核对 2026-11-30 X 原帖页面",
  "source_timezone": "UTC"
}
```

## x-grid-black-swan-risk · 2025-10-22 21:52 · UTC+8

```json
{
  "id": "x-grid-black-swan-risk",
  "platform": "x",
  "source_date": "2025-10-22 21:52",
  "source_url": "https://x.com/thankUcrypto/status/1980995614629630064",
  "archive_key": "1980995614629630064",
  "summary": "明确网格工具边界：网格适合在主观判断为窄幅震荡时高抛低吸，但强烈反对不懂交易的人无脑全天候开网格或加杠杆开合约网格，一次10.11级别黑天鹅即可吞掉长期利润并击穿本金。",
  "conditions": "x_supplement 补全归档条目；另可对照 2026-04-23 币安直播关于网格在黑天鹅区间流动性踩踏与无法撤单风险。",
  "verification": "一方X嵌入响应仅部分支持索引所述范围。可见段落支持窄幅震荡适用网格、反对所有行情均用网格及杠杆合约网格黑天鹅风险的观点。 限制：长期利润全部吞掉并击穿本金的完整推导未显示；10.11爆仓为作者推测，另引直播不属本次帖文核验。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "source_timezone": "UTC+8",
  "verification_status": "partial",
  "verification_note": "可见段落支持窄幅震荡适用网格、反对所有行情均用网格及杠杆合约网格黑天鹅风险的观点。 限制：长期利润全部吞掉并击穿本金的完整推导未显示；10.11爆仓为作者推测，另引直播不属本次帖文核验。 仅核验保存的一方X嵌入响应中的来源表述；图片、外链及线程未另行核验，交易未获独立验证。 嵌入文本含省略号，未取得全文；verified仅指索引所述范围获可见段支持。",
  "verification_metadata": {
    "method": "saved_first_party_x_oembed_inner_identity_and_semantic_review",
    "observed_at_utc": "2026-12-31T09:06:00+00:00",
    "response_sha256": "71016f6d791b65d33ec77b8a3551436d0dc52a7ce7b7b3276687cddca1377262",
    "inner_status_ids": [
      "1980995614629630064"
    ],
    "identity_consistent": true,
    "ellipsis_present": true,
    "report": "https://github.com/zz5475/aoying-capital-skill/blob/v1.7.5/docs/verification-v1.7.1/post-verification.json"
  }
}
```

## x-kline-probability-and-edge · 2026-11-29 01:06

```json
{
  "id": "x-kline-probability-and-edge",
  "platform": "x",
  "source_date": "2026-11-29 01:06",
  "source_url": "https://x.com/wufang386/status/2126739921570582945",
  "archive_key": "2126739921570582945",
  "summary": "阐明“纯K线不适合普通人翻身”的数学概率根因：K线本质是概率覆盖，普通人纯靠K线重仓终有赚有亏；必须靠独立分析能力从蛛丝马迹提高胜率，再配合连续性事件重仓吃饱，并述及受领路人茂神影响走出20倍盲目多空。",
  "conditions": "源自熬鹰资本个人发言频道群聊截图（“k线实际也是数学覆盖下的概率”“给我一次连续性的事件，我可以吃到饱”“大利润都来自十一月”），经X用户 @wufang386 转发6张完整聊天长图。",
  "verification": "X 公开帖所附本人频道群聊截图文本直读核验（2026-11-30）"
}
```

## x-asian-session-preprice · 2026-11-27 03:44

```json
{
  "id": "x-asian-session-preprice",
  "platform": "x",
  "source_date": "2026-11-27 03:44",
  "source_url": "https://x.com/kwkwonxbt/status/2126026707304141141",
  "archive_key": "2126026707304141141",
  "summary": "指出宏大叙事或中韩救市信号下，亚盘（如韩股海力士、A股）常提前计价美股方向；结合每日回购比例翻倍等政策/微观托底线索判断4小时至日线级别反转；另记录“流动性好一把梭、不好分批进，按亏损金额或走法止损”。",
  "conditions": "结合 2026-11-26/27 群聊截图（@kwkwonxbt 2125942543116583052 与 2126026707304141141）及 2026-11-30 X原帖 2127125184394252534 共同阅读。",
  "verification": "X 公开帖所附本人频道群聊截图及 2026-11-30 原帖文本直读核验"
}
```

## x-merger-relative-winner · 2026-11-30 05:49 · UTC+8

```json
{
  "id": "x-merger-relative-winner",
  "platform": "x",
  "source_date": "2026-11-30 05:49",
  "source_url": "https://x.com/thankUcrypto/status/2127158118710980855",
  "archive_key": "2127158118710980855",
  "summary": "并购与悲观市定价规则：就算是互利共赢的合并或事件，市场也会比较谁赢得更多；在风险市场整体悲观时，“赢了但赢得少了（或财报超预期不够多）也是输”。",
  "conditions": "结合 2026-11-30 讨论 SpaceX 与 TSLA 换股传闻对高市值合并甲方与弹性受益方的不对称定价，以及此前 AI 科技股财报后走法。",
  "verification": "X 原帖全文页面直读核验（2026-11-30）",
  "source_timezone": "UTC+8"
}
```

## x-wlfi-spiral-liquidation-short · 2026-11-30 09:19 · UTC+8

```json
{
  "id": "x-wlfi-spiral-liquidation-short",
  "platform": "x",
  "source_date": "2026-11-30 09:19",
  "source_url": "https://x.com/thankUcrypto/status/2127210922192363998",
  "archive_key": "2127210922192363998",
  "summary": "第四类长周期空单战法（WLFI案例）：高估值标的遭遇做市商暴雷、确认大平台无战略托底、且仍有大量散户逆势抄底提供燃料时，自述用场内 0.2x 的小仓位长期拿空单“当理财/等春节领红包”，博弈螺旋清算。",
  "conditions": "需与“牛市摸强币大顶”严格隔离：需先核实信用受损、平台托底和实际敞口。结合 11-29 2126988291157483594 与 @kwkwonxbt 2127008439830540737 禁言群截图。“无爆仓风险”是特定账户下的个人说法，低倍空单仍需评估反向跳涨、资金费和强平风险。",
  "verification": "X 原帖图文、引用原帖及禁言群截图交叉核验（2026-11-30）",
  "source_timezone": "UTC+8"
}
```

## x-msci-cross-market-pitfall · 2026-11-30 17:27 · UTC+8

```json
{
  "id": "x-msci-cross-market-pitfall",
  "platform": "x",
  "source_date": "2026-11-30 17:27",
  "source_url": "https://x.com/thankUcrypto/status/2127333746810777627",
  "archive_key": "2127333746810777627",
  "summary": "跨市场同标的溢价与指数被动调仓踩坑自省：见韩美海力士溢价显著收敛（@RedHotK0042730 转群发言曾提4.5%溢价）并叠加主观偏空美股而选择单腿裸空韩海，撞上尾盘 MSCI 调仓被动买盘硬拉2.5%且美海未跟；自省标准配对做法应“多美海空韩海”。",
  "conditions": "结合同日 @RedHotK0042730 2127319551541129729 群聊溢价记录；提示做空或溢价回归交易必须提前排查指数成分调整与被动资金日。",
  "verification": "X 原帖全文及群聊截图交叉核验（2026-11-30）",
  "source_timezone": "UTC+8"
}
```

## x-a9-qqq-allocation · 2026-11-30 17:03 · UTC+8

```json
{
  "id": "x-a9-qqq-allocation",
  "platform": "x",
  "source_date": "2026-11-30 17:03",
  "source_url": "https://x.com/thankUcrypto/status/2127327646338179117",
  "archive_key": "2127327646338179117",
  "summary": "准A9阶段最新资金架构：总资产近890.4万U（大A 300多万、海力士1X-2X波段三下约1300万，且坦言实际8成时间在亏钱）后主动降仓防复利反噬；仅留1M做主动交易（带单与自营各半），其余近8M的2/3配QQQ（仅回调风险时作保证金1x波段空，其余时间不动）与1/3做U本位理财及套利。",
  "conditions": "结合 2026-11-30 2127221015675863398（币安钱包余额8,904,008.80 U）、2127213225171464655（SKHYNIX 1X +138.58万U）与 @kwkwonxbt 2126130969115840664（11-27 迈入A9群聊：2X“火星人”低杠杆防返贫、5%分档到25%-30%平完大底仓）。",
  "verification": "X 原帖全文及实盘余额/仓位历史截图直读核验（2026-11-30）",
  "source_timezone": "UTC+8"
}
```

## interview-okx1-kline-and-event-decay · 2025-06-24

```json
{
  "id": "interview-okx1-kline-and-event-decay",
  "platform": "official_interview",
  "source_date": "2025-06-24",
  "source_url": "https://x.com/mia_okx/article/1937440133642613066",
  "summary": "OKX第一期专访（1.39万字）：交易本质是认知生意，纯指标只体现数据化情绪；看本周期十余至五十根K线组合判震荡尾声切突破或高抛低吸；区分“先因后果”与盘面自发“先果后因”，且同一套事件套路随市场识破而失效（如改名增发由利好变利空），并指出大周期涨幅由25%级回调走出。",
  "conditions": "源自 Trader-Archives #interviews-zone `int-01`，完整保留 2025-06-24 当时比特币行情与机构净流入语境。",
  "verification": "OKX VIP 官方专栏原文全文核对（2026-11-30）"
}
```

## interview-okx1-listing-and-smallcap-path · 2025-06-24

```json
{
  "id": "interview-okx1-listing-and-smallcap-path",
  "platform": "official_interview",
  "source_date": "2025-06-24",
  "source_url": "https://x.com/mia_okx/article/1937440133642613066",
  "summary": "补全山寨上币规律空单与小资金成长三路径：如河马（MOODENG）拉三轮顶部第四天仍未上线大所即顺势做空，系上币节奏认知而非纯图形；对小资金建议不负债、先靠一级/项目建设或撸毛套利等正期望值攒本金与认知再进二级做波段，并明言交割单看不出主观综合约100个参照物的临场逻辑。",
  "conditions": "源自 `int-01`；并记录其早期从 5 倍 BCH 逐步降至 3x/2x/1x 甚至 0.5x，以及在实盘中结识学习大盈利交易员的起步方法。",
  "verification": "OKX VIP 官方专栏原文全文核对（2026-11-30）"
}
```

## radio-macro-coefficient-and-entry · 2025-07-18

```json
{
  "id": "radio-macro-coefficient-and-entry",
  "platform": "binance_radio",
  "source_date": "2025-07-18",
  "source_url": "https://x.com/i/broadcasts/1mnGegRVrvoxX",
  "time_start": "00:43:44",
  "time_end": "01:13:30",
  "summary": "73.5分钟原声逐字稿核心：宏观降息/加息仅是资产涨跌“系数”而非决定因子（加息周期照样能涨、降息落地次周反因预期消失回落），须叠合加密自身减半/上涨周期；入场成本决定持仓容错（无低位底仓不硬追）；止损锚点明确看 MA5/MA30/MA120 与大阳线起涨点。",
  "conditions": "源自 Trader-Archives `int-02-verbatim` 后半段原声逐字稿，另有金十偏传统股债汇、加密一手须跟新闻 Bot 的对比。",
  "verification": "币安华语加密电台直播原声完整逐字稿全文核对",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/02_binance_radio_20250718.md"
}
```

## radio-follower-liquidity-ethics · 2025-07-18

```json
{
  "id": "radio-follower-liquidity-ethics",
  "platform": "binance_radio",
  "source_date": "2025-07-18",
  "source_url": "https://x.com/i/broadcasts/1mnGegRVrvoxX",
  "time_start": "00:13:50",
  "time_end": "00:31:13",
  "summary": "带单结构与“不吃粉丝流动性”原则：拆解等比跟随与固定张数跟随机制，通过拆小单分批加仓控制总风险并放大跟单者赔率；止盈时不刚拉几个点秒平砸跟随者，而是在目标位多等两三小时或出现第一根回调K线后再走；另首次完整给出 F1 电影“直道踩油门、弯道减速小步挪”比喻本源。",
  "conditions": "源自 Trader-Archives `int-02-verbatim` 前半段原声逐字稿；提示不可将固定张数跟随的极值个例（如100U赚2.19万U）当成无风险常态。",
  "verification": "币安华语加密电台直播原声完整逐字稿全文核对",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/interviews/02_binance_radio_20250718.md"
}
```

## interview-okx2-top-traders-and-sense · 2025-10-13

```json
{
  "id": "interview-okx2-top-traders-and-sense",
  "platform": "official_interview",
  "source_date": "2025-10-13",
  "source_url": "https://x.com/mia_okx/article/1977680604188803327",
  "summary": "OKX复采后半补充：直言当前低波动率环境下1万元在二级市场“逆天改命”比2021年难得多；哪怕进入半退休、仅用总本金1倍内资金操作，仍每日盯盘防止“短线盘感一断就废”；总结头部交易员三大共性为有过结果（多份容错本金）、不止盯纯短线而多元配置、风控优先。",
  "conditions": "源自 Trader-Archives `int-03` 全文，与 `interview-okx-ev-and-capital` 互补构成完整复采视角。",
  "verification": "OKX VIP 复采原文全文核对（2026-11-30）"
}
```

## x-evolution-and-leverage-diagnosis · 2026-12-01 18:15 · UTC+8

```json
{
  "id": "x-evolution-and-leverage-diagnosis",
  "platform": "x",
  "source_date": "2026-12-01 18:15",
  "source_url": "https://x.com/thankUcrypto/status/2127708131069235568",
  "archive_key": "2127708131069235568",
  "summary": "明确“交易看跨版本进化能力，而非天赋”与拿不住仓位的真实归因：24年空名人币、25年震荡、26年做美股，不进化就停在旧周期；拿不住本质只有两点——仓位大影响生活或杠杆高怕反向爆仓，根治靠降仓降杠杆；同时驳斥“赚了归自己牛逼、亏了怪市场反人性”。",
  "conditions": "结合同帖聊天截图判断“流动性不爆炸溢出难有加密新牛市”，并与 2026-11-30 2127344619306574011 对比：除流动性外还需加密梦想比 AI 更大。",
  "verification": "X 原帖全文及3张微信聊天截图直读核验（2026-12-04）",
  "source_timezone": "UTC+8"
}
```

## x-mstr-credit-and-satoshi-paradox · 2026-11-30 21:02 · UTC+8

```json
{
  "id": "x-mstr-credit-and-satoshi-paradox",
  "platform": "x",
  "source_date": "2026-11-30 21:02",
  "source_url": "https://x.com/thankUcrypto/status/2127387857824469177",
  "archive_key": "2127387857824469177",
  "summary": "大周期转向与协议/机构信用反身性框架：指出微策略（MSTR）回购自家 STRC 的支出数倍于买 BTC，一旦深熊现金耗尽（推演每周约2.3亿现金消耗与年底/春节前卖币触发点）或引发死亡螺旋；对比 USD1 靠银行强兑付，比特币靠去中心化信用并点出“中本聪地址量子升级悖论”，明确“量子只是催化剂，大周期到了”。",
  "conditions": "结合 2026-12-01 2127609234317816311（探65000–67000反弹力度）及 12-03~04 群聊实录（@sol_jingou 2128737279963500884、@kwkwonxbt 2128707218879176905 与 Metaplanet 信号），与 2025-06 对微策略/BTC 长牛观点构成周期演进对照。",
  "verification": "X 原帖全文、图文及12-03~04群聊截图交叉核验（2026-12-04）",
  "source_timezone": "UTC+8"
}
```

## x-liquidation-orderbook-shorting · 2026-12-02 00:33 · UTC+8

```json
{
  "id": "x-liquidation-orderbook-shorting",
  "platform": "x",
  "source_date": "2026-12-02 00:33",
  "source_url": "https://x.com/kwkwonxbt/status/2127803161633292521",
  "archive_key": "2127803161633292521",
  "summary": "垂直逼空/爆仓插针做空盘口法则：明确极速挤空不存在预设固定做空点位（无法提前预知空头穿仓打穿到哪），应盯紧盘口买一/卖一订单簿上的强平买单规模（如800万至1000万强平单吃盘与平台接管仓位），等强平买盘接近消化完毕再空进去；同日实盘记有 $TRUMP 亏3万刀止损及海力士空单 -11.14万U 认亏。",
  "conditions": "源自 熬鹰资本-个人发言 群聊实录（@kwkwonxbt 2127803161633292521 与 2127941637297119265），海力士认亏及迅速切换多单另见 @wufang386 2127649379393978466。",
  "verification": "X 用户转发群聊截图及 TG 交易信号截图直读核验（2026-12-04）",
  "source_timezone": "UTC+8"
}
```

## x-pre-event-front-run-and-broker-ls · 2026-12-02 19:26

```json
{
  "id": "x-pre-event-front-run-and-broker-ls",
  "platform": "x",
  "source_date": "2026-12-02 19:26",
  "source_url": "https://x.com/kwkwonxbt/status/2128082541290905807",
  "archive_key": "2128082541290905807",
  "summary": "明牌事件提前抢跑卖出与跨市场多空比校验：围绕黄仁勋听证会提前买进 NVDA（144进160出），指出“事件发酵提前炒、价格提前涨，就卖给最后赌听证会好消息的人”；分析美股映射标的时，应优先对比美股券商真实做空比（如长桥 69% 空 ANT）而非仅看加密所多空比；连跌期并用币安 81.17% 散户抄底账户比反证不急盲目抄底。",
  "conditions": "结合 @RedHotK0042730 2128088949814083741（ANT “拉一周横一周跌一周”与参考朋友期权流信息）及 12-04 2128729784100561323（BTC 51700 附近多空人数比 4.31）共同阅读。",
  "verification": "X 用户转发本人频道群聊与长桥/币安截图直读核验（2026-12-04）"
}
```

## x-qqq-grid-and-wealth-cap · 2026-12-04 07:30

```json
{
  "id": "x-qqq-grid-and-wealth-cap",
  "platform": "x",
  "source_date": "2026-12-04 07:30",
  "source_url": "https://x.com/sol_jingou/status/2128737279963500884",
  "archive_key": "2128737279963500884",
  "summary": "百M级盈利后的工具重塑：明确区分“币圈高倍合约网格（黑天鹅归零禁忌）”与“美股大盘 QQQ 多单低波网格（年化 20% 即可滚出千万复利）”，坦言到这体量继续赚只高兴几小时、亏大的必难受死，因此主力转向 QQQ 网格与理财，带单留小账本且交易量比赛靠 VIP6 刷对情绪；A股中际不恋战及时清仓归零持仓。",
  "conditions": "结合 12-01 @RedHotK0042730 2127633792265224331（国信证券总市值清零截图及“黄金没利空但少做、大饼下杀时以太未新低优先以太”）。",
  "verification": "X 用户转发群聊截图与实盘账户截图直读核验（2026-12-04）"
}
```

## x-ant-short-drawdown-counterexample · 2026-12-04 12:30

```json
{
  "id": "x-ant-short-drawdown-counterexample",
  "platform": "x",
  "source_date": "2026-12-04 12:30",
  "source_url": "https://x.com/kwkwonxbt/status/2128732970865631284",
  "archive_key": "2128732970865631284",
  "summary": "12月初带单回撤反例留档：看空 ANT 解锁剧本期间，发生全仓杠杆由 2x 临时调至 10x 腾挪保证金打算抄底 BTC（反踏空）以及在 ANT 均价 110.15 浮亏承压至 114–121 时继续加空扛单的情况，期间 7 日带单收益率达 -28.22%（-17.16万U，跟单者浮亏超121万U），引发X社区围绕其风控一致性的争议。",
  "conditions": "用于打破完美滤镜与提示跟单风险：结合 @wufang386、@real_sirwoody 12-04 币安带单 7 日数据截图与 @kwkwonxbt 2128732970865631284 记录。",
  "verification": "X 实盘信号推送截图与币安带单7日面板截图直读核验（2026-12-04）"
}
```

## x-ant-reduction-and-collateral · 2026-12-05 15:01 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2129108911903158704) · [S3 第 7 笔](https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json)

```json
{
  "id": "x-ant-reduction-and-collateral",
  "platform": "x",
  "source_date": "2026-12-05 15:01",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2129108911903158704",
  "archive_key": "2129108911903158704",
  "source_kind": "author_post",
  "summary": "12 月 5 日自述 QQQ 网格出现亏损，担心抵押风险而换回 U。ANT 走强时，提到带单仓位已减半，再空想等价格先转弱。",
  "conditions": "把抵押品和方向仓位一起做压力测试。Trader-Archives S3 第 7 笔 ANT 空单在 12 月 5 日 05:00 有减仓记录，22:15 平仓，整笔记为 -155,667.56 U。12 月 4 日的七日收益率、本人谈及的损失与这笔盈亏各有口径，不能相加。",
  "verification": "X 公开嵌入正文可见段与归档正文交叉核对。S3 为第三方带单回放，帖子配图没有证明所有账户同仓。",
  "archive_url": "https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json",
  "replay_trades": [
    {
      "id": 7,
      "pid": "1180190299949465600"
    }
  ]
}
```

## x-leverage-switch-and-notional · 2026-12-05 15:18 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2129113152914899428) · [调整前的 BTC、ANT 全仓图](https://x.com/thankUcrypto/status/2129108911903158704) · [调整后的倍数和名义金额，见图 1](https://x.com/thankUcrypto/status/2129112922463093091)

```json
{
  "id": "x-leverage-switch-and-notional",
  "platform": "x",
  "source_date": "2026-12-05 15:18",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2129113152914899428",
  "archive_key": "2129113152914899428",
  "source_kind": "author_post",
  "summary": "BTC 全仓界面从 4x 改成 20x，前后两张图的开仓价都是 44,671.15，名义金额都约 1,410 万 U，显示的保证金却从约 354 万变成约 71 万 U。",
  "conditions": "先对同一账户、数量、合约乘数、标记价和权益。界面倍数变了，不能据此声称敞口翻了五倍。全仓还有其他头寸时，也不能仅凭强平价精确反推出总杠杆。",
  "verification": "核对 X 本人回复和前两帖的持仓图。金额随标记价变动，缺两时点完整权益与流水。",
  "related_sources": [
    {
      "source_date": "2026-12-05 15:01",
      "source_url": "https://x.com/thankUcrypto/status/2129108911903158704",
      "role": "调整前的 BTC、ANT 全仓图"
    },
    {
      "source_date": "2026-12-05 15:17",
      "source_url": "https://x.com/thankUcrypto/status/2129112922463093091",
      "role": "调整后的倍数和名义金额，见图 1"
    }
  ]
}
```

## x-btc-reentry-after-stop · 2026-12-05 19:58 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2129183668593959085) · [S3 第 8、9 笔](https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json)

```json
{
  "id": "x-btc-reentry-after-stop",
  "platform": "x",
  "source_date": "2026-12-05 19:58",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2129183668593959085",
  "archive_key": "2129183668593959085",
  "source_kind": "author_post",
  "summary": "12 月 5 日晚发帖称不再抄底。S3 带单回放同日先有一笔 BTC 多单亏损，22:16 又开了一笔多单，次日 02:36 平仓。",
  "conditions": "第 8 笔约 -16,428 U，第 9 笔约 +49,852 U。保留发言与后续操作的差异。重新入场要重新列触发和认错条件，不能拿后来的反弹补写当时的动机。",
  "verification": "X 本人帖与 S3 两笔起止时间核对。两笔分腿记录均为空，原帖的账户范围和新单直接原因未知。",
  "archive_url": "https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json",
  "replay_trades": [
    {
      "id": 8,
      "pid": "1181388826436272128"
    },
    {
      "id": 9,
      "pid": "1181599883725471744"
    }
  ]
}
```

## x-event-bottom-and-breadth · 2026-12-05 20:18 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2129188748495835158) · [同晚对 ETH/BTC 相对空间和时间的补充](https://x.com/thankUcrypto/status/2129189634303504665) · [同一类机构资金在不同周期可能改变买卖方向](https://x.com/thankUcrypto/status/2129193310464209177)

```json
{
  "id": "x-event-bottom-and-breadth",
  "platform": "x",
  "source_date": "2026-12-05 20:18",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2129188748495835158",
  "archive_key": "2129188748495835158",
  "source_kind": "author_post",
  "summary": "BTC 急跌后，他把单个利空缓解带来的反弹，与山寨补跌、ETH/BTC 相对走弱后可能形成的市场底分开看。长期底部还要等行情验证。",
  "conditions": "先写本次押的是哪一个风险消退，再看相对强弱、卖压和反弹后的承接。若只见消息刺激，其他资产仍加速走弱，限制在短周期判断。帖中的相对跌幅是当时假设。",
  "verification": "X 公开嵌入可见前段。事件底与市场底的区分取自同 ID 的 Trader-Archives 总表及 S3 posts 全文。",
  "related_sources": [
    {
      "source_date": "2026-12-05 20:22",
      "source_url": "https://x.com/thankUcrypto/status/2129189634303504665",
      "role": "同晚对 ETH/BTC 相对空间和时间的补充"
    },
    {
      "source_date": "2026-12-05 20:36",
      "source_url": "https://x.com/thankUcrypto/status/2129193310464209177",
      "role": "同一类机构资金在不同周期可能改变买卖方向"
    }
  ]
}
```

## x-etf-reopen-inventory · 2026-12-06 22:04 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2129577651912511714) · [13:24 自述 BTC 和 ETH 合约已平，现货卖出一部分](https://x.com/thankUcrypto/status/2129809335933137283) · [16:43 盘前参照](https://x.com/thankUcrypto/status/2129859308162818542) · [18:11 解释 ETF 持有人可能的卖出动机](https://x.com/thankUcrypto/status/2129881405698322863) · [18:19 比较现货 ETF 与 CME 缺口](https://x.com/thankUcrypto/status/2129883369366552587) · [S3 第 11、13 笔](https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json)

```json
{
  "id": "x-etf-reopen-inventory",
  "platform": "x",
  "source_date": "2026-12-06 22:04",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2129577651912511714",
  "archive_key": "2129577651912511714",
  "source_kind": "author_post",
  "summary": "周末 BTC 急跌后，他把美股现货 ETF 周五收盘时的 BTC 价格约 48,700 当成观察位。周一回到附近，先想受交易时段限制的持有人解套后愿不愿卖。",
  "conditions": "这是当时的 BTC 参照价，不能当成 ETF 份额价格或必补缺口。S3 第 11 笔多单 12 月 7 日 09:08 已平，第 13 笔空单 15:06 开。18:11 对卖压的解释晚于开空，不能把事后解释当成事前指令。",
  "verification": "核对本人预期、后续说明与第三方 S3 开平时间。帖中挂单计划、现货余量和带单成交分开使用。",
  "related_sources": [
    {
      "source_date": "2026-12-07 13:24",
      "source_url": "https://x.com/thankUcrypto/status/2129809335933137283",
      "role": "13:24 自述 BTC 和 ETH 合约已平，现货卖出一部分"
    },
    {
      "source_date": "2026-12-07 16:43",
      "source_url": "https://x.com/thankUcrypto/status/2129859308162818542",
      "role": "16:43 盘前参照"
    },
    {
      "source_date": "2026-12-07 18:11",
      "source_url": "https://x.com/thankUcrypto/status/2129881405698322863",
      "role": "18:11 解释 ETF 持有人可能的卖出动机"
    },
    {
      "source_date": "2026-12-07 18:19",
      "source_url": "https://x.com/thankUcrypto/status/2129883369366552587",
      "role": "18:19 比较现货 ETF 与 CME 缺口"
    }
  ],
  "archive_url": "https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json",
  "replay_trades": [
    {
      "id": 11,
      "pid": "1181818073692864512"
    },
    {
      "id": 13,
      "pid": "1182216508170403840"
    }
  ]
}
```

## x-order-size-breakeven · 2026-12-07 00:34 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2129615493611094480) · [解释自营短线与带单账户容量差异](https://x.com/thankUcrypto/status/2129592396401041542)

```json
{
  "id": "x-order-size-breakeven",
  "platform": "x",
  "source_date": "2026-12-07 00:34",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2129615493611094480",
  "archive_key": "2129615493611094480",
  "source_kind": "author_post",
  "summary": "他以自己几百枚 BTC 的仓位为例，质疑大额短线能在触及成本价的瞬间全部保本平仓。带单体量也限制了可复制的短线机会。",
  "conditions": "按目标数量沿对手盘各档估算成交均价，加上双边手续费、资金费和冲击。若深度只够一部分，单列剩余头寸。帖中约 200 美元的余量只适用于他的举例。",
  "verification": "核对本人 X 公开嵌入可见段和档案正文，缺当时逐档深度与个人完整成交。",
  "related_sources": [
    {
      "source_date": "2026-12-06 23:02",
      "source_url": "https://x.com/thankUcrypto/status/2129592396401041542",
      "role": "解释自营短线与带单账户容量差异"
    }
  ]
}
```

## x-position-ratio-by-price · 2026-12-07 00:55 · UTC+8

[本人晒图](https://x.com/thankUcrypto/status/2129620723186696546) · [说明他认为此前抄底资金集中的价区](https://x.com/thankUcrypto/status/2129621532091752924)

```json
{
  "id": "x-position-ratio-by-price",
  "platform": "x",
  "source_date": "2026-12-07 00:55",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2129620723186696546",
  "archive_key": "2129620723186696546",
  "source_kind": "author_screenshot",
  "summary": "他把 BTC 较高价区的抄底拥挤与下跌后持仓和账户多空比回落放在一起看，质疑凭一张比值图认定低位仍有同样多的新买家。",
  "conditions": "同平台、同产品、同周期比较价格区间、账户数比、持仓量和现货成交。比例下降也可能来自多头离场。单一快照无法识别同一批人的成本、是否套保或新增买盘。",
  "verification": "核对本人 X 回复及 4 小时多空人数比配图。4.6 到 2.8 属作者的区间描述，截图选中单点为 4.34，完整序列未复算。",
  "related_sources": [
    {
      "source_date": "2026-12-07 00:58",
      "source_url": "https://x.com/thankUcrypto/status/2129621532091752924",
      "role": "说明他认为此前抄底资金集中的价区"
    }
  ]
}
```

## x-nvda-spread-correction · 2026-12-10 06:11 · UTC+8

[本人晒图](https://x.com/thankUcrypto/status/2130787552877801525) · [06:01 原始说法及合约、券商配图](https://x.com/thankUcrypto/status/2130784838894653467)

```json
{
  "id": "x-nvda-spread-correction",
  "platform": "x",
  "source_date": "2026-12-10 06:11",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2130787552877801525",
  "archive_key": "2130787552877801525",
  "source_kind": "author_screenshot",
  "summary": "NVDA 合约与券商价差最初被说成约 8 美元。十分钟后本人把券商低点从 128 更正为 123，按其取整口径价差约 3 美元。",
  "conditions": "首帖合约图最低 120.62，更正图券商最低 123.000。不同图的极值未必同时出现，不能当成可成交价差。复盘保留旧读数、修订时间和缺失的同步买卖盘。",
  "verification": "核对 X 首帖两图与更正帖分时图。约 3 美元为本人概数，未验证同秒成交或套利收益。",
  "related_sources": [
    {
      "source_date": "2026-12-10 06:01",
      "source_url": "https://x.com/thankUcrypto/status/2130784838894653467",
      "role": "06:01 原始说法及合约、券商配图"
    }
  ]
}
```

## x-nvda-stop-and-conviction · 2026-12-11 10:09 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2131209836625039560) · [12 月 10 日盘中判断与自述结果](https://x.com/thankUcrypto/status/2130780792922218613) · [12 月 16 日再提 NVDA 与 ANT 回撤](https://x.com/thankUcrypto/status/2133034448610636076) · [S3 第 14 笔](https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json)

```json
{
  "id": "x-nvda-stop-and-conviction",
  "platform": "x",
  "source_date": "2026-12-11 10:09",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2131209836625039560",
  "archive_key": "2131209836625039560",
  "source_kind": "author_post",
  "summary": "前一日把 NVDA 解读成利空出尽，次日仍看好 AI 主线，却因无法再承受回撤而自述在约 124 止损。S3 第 14 笔 NVDA 多单平仓均价约 123.47，记录亏损 274,686.55 U。",
  "conditions": "长期看法和这笔仓位能否承担下一段下跌分开判断。原交易的损失上限或退出条件已到，先退出。不能用前一日自述盈利抵消另一口径的亏损，也不能倒推预设止损。",
  "verification": "本人两帖与第三方 S3 回放并列。最后一笔的分腿信息不全，未核实自营账户和带单账户是否同价。",
  "related_sources": [
    {
      "source_date": "2026-12-10 05:45",
      "source_url": "https://x.com/thankUcrypto/status/2130780792922218613",
      "role": "12 月 10 日盘中判断与自述结果"
    },
    {
      "source_date": "2026-12-16 11:00",
      "source_url": "https://x.com/thankUcrypto/status/2133034448610636076",
      "role": "12 月 16 日再提 NVDA 与 ANT 回撤"
    }
  ],
  "archive_url": "https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json",
  "replay_trades": [
    {
      "id": 14,
      "pid": "1182692338138972160"
    }
  ]
}
```

## x-copy-loss-denominators · 2026-12-19 12:54 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2134150330602647966) · [自营与带单容量差异](https://x.com/thankUcrypto/status/2129592396401041542) · [关于同名账号与跟单归属的说明](https://x.com/thankUcrypto/status/2131773013431312684)

```json
{
  "id": "x-copy-loss-denominators",
  "platform": "x",
  "source_date": "2026-12-19 12:54",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2134150330602647966",
  "archive_key": "2134150330602647966",
  "source_kind": "author_post",
  "summary": "他在回应 ANT 争议时区分带单产品本金、参与跟单的资金比例与跟随者损失。原帖同时提到 110 万 U 本金、亏约 70 万 U，以及对用户损失幅度的估计。",
  "conditions": "仅按两笔约数相除约为 63.6%。产品本金、账户峰值、单笔保证金和各跟随者权益是不同分母。缺跟随比例、成交价与个人权益，不能把帖里的约 20% 解释成个人损失上限。",
  "verification": "X 公开嵌入可见段与总表全文核对。金额、比例为个人陈述，未取得用户级流水。",
  "related_sources": [
    {
      "source_date": "2026-12-06 23:02",
      "source_url": "https://x.com/thankUcrypto/status/2129592396401041542",
      "role": "自营与带单容量差异"
    },
    {
      "source_date": "2026-12-12 23:27",
      "source_url": "https://x.com/thankUcrypto/status/2131773013431312684",
      "role": "关于同名账号与跟单归属的说明"
    }
  ]
}
```

## x-short-catalyst-timeframe · 2026-12-28 23:19 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2137569130207441213) · [关于外部市场若继续走弱就需要修正观点的条件](https://x.com/thankUcrypto/status/2129942188314571036)

```json
{
  "id": "x-short-catalyst-timeframe",
  "platform": "x",
  "source_date": "2026-12-28 23:19",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2137569130207441213",
  "archive_key": "2137569130207441213",
  "source_kind": "author_post",
  "summary": "12 月 28 日他强调短期事件对价格的影响和长期趋势可以并存，并把过程中是否按判断执行与单次输赢分开。",
  "conditions": "先给短线催化的有效期。只有供需、资金约束或较长周期价格结构出现新证据，才重估原趋势。若催化结束、承接消失，不能把被套事件单改成长期持仓。",
  "verification": "核对 X 本人公开嵌入正文。有关长期趋势的判断是当时立场，不能推成所有事件都无法改变趋势。",
  "related_sources": [
    {
      "source_date": "2026-12-07 22:12",
      "source_url": "https://x.com/thankUcrypto/status/2129942188314571036",
      "role": "关于外部市场若继续走弱就需要修正观点的条件"
    }
  ]
}
```

## x-custody-and-recovery · 2026-12-29 18:34 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2137859866509156799)

```json
{
  "id": "x-custody-and-recovery",
  "platform": "x",
  "source_date": "2026-12-29 18:34",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2137859866509156799",
  "archive_key": "2137859866509156799",
  "source_kind": "author_post",
  "summary": "他谈及资产托管风险时，把关注点落在交易平台或持币机构发生资产损失后有没有赔付能力。",
  "conditions": "评估风险时分开列资产价格下跌、抵押品折价、提现受限与对手方无法兑付。没有公告或可核实资料时，不声称某平台已受损或一定赔付。",
  "verification": "核对 X 本人公开嵌入可见段。属于作者的风险判断，不构成具体机构事件或偿付能力证明。"
}
```

## x-magma-premium-and-funding · 2026-12-29 23:59 · UTC+8

[本人晒图](https://x.com/thankUcrypto/status/2137941555013128243) · [00:05 对结算前后行为的猜想和 MAGMA 图](https://x.com/thankUcrypto/status/2137943051041665235)

```json
{
  "id": "x-magma-premium-and-funding",
  "platform": "x",
  "source_date": "2026-12-29 23:59",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2137941555013128243",
  "archive_key": "2137941555013128243",
  "source_kind": "author_screenshot",
  "summary": "MAGMA 急涨时，他关注的是当时所看平台的现货可得性、合约正溢价持续和价格拒跌。跨零点后又提到有人可能为避资金费提前平仓、结算后再入。",
  "conditions": "先确认现货在哪能买到、是否可转入，再分开看合约溢价、实际资金费率、结算时点与强平量。正溢价无法单独判定费率、控盘比例或空头是否有现货。",
  "verification": "核对本人 X 两帖、第一帖三张图及跨零点后的图。大户账户比与持仓量比口径不同，缺逐笔资金费记录。",
  "related_sources": [
    {
      "source_date": "2026-12-30 00:05",
      "source_url": "https://x.com/thankUcrypto/status/2137943051041665235",
      "role": "00:05 对结算前后行为的猜想和 MAGMA 图"
    }
  ]
}
```

## x-btc-target-versus-exit · 2026-12-30 00:27 · UTC+8

[社区转发图](https://x.com/sol_jingou/status/2137948720172069312) · [本人带单交割图 1，BTC 开仓均价 49,702.04](https://x.com/thankUcrypto/status/2138145234634829961) · [另一组图 5 的 BTC 空单开平日期、价格均不同](https://x.com/thankUcrypto/status/2138144521573806455)

```json
{
  "id": "x-btc-target-versus-exit",
  "platform": "x",
  "source_date": "2026-12-30 00:27",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/sol_jingou/status/2137948720172069312",
  "archive_key": "2137948720172069312",
  "source_kind": "community_screenshot",
  "summary": "社区转发图提到等 BTC 回到 43,500 再平或保本。随后本人晒出的带单交割图显示，12 月 27 日开的 BTC 空单在 12 月 30 日 13:07 平仓，均价 48,244.99。",
  "conditions": "先标明群聊目标只是一种设想，交割图才提供该带单仓位的平仓均价。转发图没有账户标识，不能认定两者是同一仓，也不能编造提前离场原因。",
  "verification": "核对 @sol_jingou 转发图与 @thankUcrypto 带单交割第 1 图。没有核验原群与完整订单。",
  "related_sources": [
    {
      "source_date": "2026-12-30 13:28",
      "source_url": "https://x.com/thankUcrypto/status/2138145234634829961",
      "role": "本人带单交割图 1，BTC 开仓均价 49,702.04"
    },
    {
      "source_date": "2026-12-30 13:25",
      "source_url": "https://x.com/thankUcrypto/status/2138144521573806455",
      "role": "另一组图 5 的 BTC 空单开平日期、价格均不同"
    }
  ]
}
```

## x-zec-wrong-account · 2026-12-30 13:15 · UTC+8

[本人晒图](https://x.com/thankUcrypto/status/2138141876117221440)

```json
{
  "id": "x-zec-wrong-account",
  "platform": "x",
  "source_date": "2026-12-30 13:15",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2138141876117221440",
  "archive_key": "2138141876117221440",
  "source_kind": "author_screenshot",
  "summary": "12 月 30 日复盘 ZEC 时，他说原想在带单号做多，误下到个人账户，发现后平仓。图中这笔成交发生在 12 月 23 日 03:53 至 03:55，已实现 -855.18 U。",
  "conditions": "下单前核对账户、产品、方向与数量。操作出错先核实实际持仓和未成交委托。后来价格走高无法证明该留错单，也不能把这笔算作 12 月 30 日的新多单。",
  "verification": "X 本人正文与仓位历史配图一致。误选账户的原因来自作者自述，持仓时间按图中时间读。"
}
```

## x-magma-round-trips · 2026-12-30 13:25 · UTC+8

[本人晒图](https://x.com/thankUcrypto/status/2138144521573806455) · [首笔仓位历史与盘中图](https://x.com/thankUcrypto/status/2137941555013128243) · [零点后盘中浮盈截图](https://x.com/thankUcrypto/status/2137943051041665235)

```json
{
  "id": "x-magma-round-trips",
  "platform": "x",
  "source_date": "2026-12-30 13:25",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2138144521573806455",
  "archive_key": "2138144521573806455",
  "source_kind": "author_screenshot",
  "summary": "MAGMA 两次多单分开结算。图中 12 月 29 日 23:34 至 23:57 一笔已实现 +265,388.17 U。12 月 30 日 00:01 至 00:36 另一笔已实现 +9,384.35 U。",
  "conditions": "首笔均价 2.92000 到 4.8778564，次笔 3.7138102 到 3.8503203。00:04 附近另一张图显示浮盈约 58,294 U，图上成本为 3.67450。缺少逐笔成交，不能认定仓位全程不变，也不能把浮盈加进已实现。",
  "verification": "核对 X 本人 13:25 晒图第 3、4 张，以及前两帖配图。图序按公开媒体列表计，跨帖重复的首笔只计一次。",
  "related_sources": [
    {
      "source_date": "2026-12-29 23:59",
      "source_url": "https://x.com/thankUcrypto/status/2137941555013128243",
      "role": "首笔仓位历史与盘中图"
    },
    {
      "source_date": "2026-12-30 00:05",
      "source_url": "https://x.com/thankUcrypto/status/2137943051041665235",
      "role": "零点后盘中浮盈截图"
    }
  ]
}
```

## x-ant-second-stop · 2026-12-30 13:28 · UTC+8

[本人晒图](https://x.com/thankUcrypto/status/2138145234634829961) · [12 月 19 日按产品与跟随资金口径自述](https://x.com/thankUcrypto/status/2134150330602647966) · [13:25 晒图第 6 张，另一笔 12 月 21 日开始的 ANT 空单](https://x.com/thankUcrypto/status/2138144521573806455) · [S3 第 7 笔](https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json)

```json
{
  "id": "x-ant-second-stop",
  "platform": "x",
  "source_date": "2026-12-30 13:28",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2138145234634829961",
  "archive_key": "2138145234634829961",
  "source_kind": "author_screenshot",
  "summary": "本人带单交割第 3 图显示另一笔 ANT 空单，12 月 11 日 22:37 开、19 日 02:36 平，均价 115.87479 到 145.33357，已实现 -740,550.10 U，界面回报率 -77.66%。",
  "conditions": "S3 第 7 笔已于 12 月 5 日结束。另一组晒图还有 12 月 21 日至 23 日的 ANT 空单。按账户、方向、开平时间和数量拆单。单仓回报率不能替代账户回撤或跟随者收益率。",
  "verification": "X 本人标注带单号的交割图与 S3 第 7 笔区分核对。只确认图上字段，未经交易所流水审计。",
  "related_sources": [
    {
      "source_date": "2026-12-19 12:54",
      "source_url": "https://x.com/thankUcrypto/status/2134150330602647966",
      "role": "12 月 19 日按产品与跟随资金口径自述"
    },
    {
      "source_date": "2026-12-30 13:25",
      "source_url": "https://x.com/thankUcrypto/status/2138144521573806455",
      "role": "13:25 晒图第 6 张，另一笔 12 月 21 日开始的 ANT 空单"
    }
  ],
  "archive_url": "https://raw.githubusercontent.com/suoha888/Trader-Archives/f7658d1a6c2cffc6ff516ff2d11cbc209693af52/thankucrypto/trades/data/seasons/s3/trades.json",
  "replay_trades": [
    {
      "id": 7,
      "pid": "1180190299949465600"
    }
  ]
}
```

## x-zec-strength-and-capacity · 2026-12-30 17:02 · UTC+8

[社区转发图](https://x.com/kwkwonxbt/status/2138199107659555108) · [@RedHotK0042730 转发对同题材强弱的讨论](https://x.com/RedHotK0042730/status/2138174831497719933) · [@RedHotK0042730 转发对消息高点与悲观情绪的判断](https://x.com/RedHotK0042730/status/2138234895587488119)

```json
{
  "id": "x-zec-strength-and-capacity",
  "platform": "x",
  "source_date": "2026-12-30 17:02",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/kwkwonxbt/status/2138199107659555108",
  "archive_key": "2138199107659555108",
  "source_kind": "community_screenshot",
  "summary": "ZEC 先被设想在 900 附近做空，后来因注意力集中、价格越过消息时的高点而改看强势。转发的群聊还提到从 949 追到 954 没吃到预想的加仓量，随后放弃继续追。",
  "conditions": "旧空头判断失效、新多头条件成立和订单实际成交分三步。先比较同题材承接，再检查回落能否守住突破区、仓位上限和盘口。追价超预算就停，不能将未成委托算入持仓。",
  "verification": "核对 @kwkwonxbt 图 1、3、4、7、8 与另两帖群聊图。不同截图可能同源，无法独立确认原群身份、委托细节或账户额度。",
  "related_sources": [
    {
      "source_date": "2026-12-30 15:26",
      "source_url": "https://x.com/RedHotK0042730/status/2138174831497719933",
      "role": "@RedHotK0042730 转发对同题材强弱的讨论"
    },
    {
      "source_date": "2026-12-30 19:25",
      "source_url": "https://x.com/RedHotK0042730/status/2138234895587488119",
      "role": "@RedHotK0042730 转发对消息高点与悲观情绪的判断"
    }
  ]
}
```

## x-zec-exit-ant-switch · 2026-12-30 23:49 · UTC+8

[社区转发图](https://x.com/kwkwonxbt/status/2138301377533432312) · [图 1 为次日 02:50 的 ANT 加仓提示，仍属持仓快照](https://x.com/kwkwonxbt/status/2138349411759730793)

```json
{
  "id": "x-zec-exit-ant-switch",
  "platform": "x",
  "source_date": "2026-12-30 23:49",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/kwkwonxbt/status/2138301377533432312",
  "archive_key": "2138301377533432312",
  "source_kind": "community_screenshot",
  "summary": "转发的信号图按时间排列，12 月 30 日 19:33 显示 ZEC 多仓增至 3,204.36 枚，23:44 出现同数量平仓提示，23:45 又出现 ANT 空仓增加的提示。",
  "conditions": "原帖三张图的顺序与事件顺序不同。ZEC 平仓提示的当前价不能当成交均价。换标的要重新论证方向与风险，不能把此前的 ZEC 看多表述延长为仍在持有。",
  "verification": "核对 @kwkwonxbt 信号图 3、1、2 的 UTC+8 更新时间。只见第三方提示，未取到平台逐笔交割，后续 ANT 结果未知。",
  "related_sources": [
    {
      "source_date": "2026-12-31 03:00",
      "source_url": "https://x.com/kwkwonxbt/status/2138349411759730793",
      "role": "图 1 为次日 02:50 的 ANT 加仓提示，仍属持仓快照"
    }
  ]
}
```

## x-magma-attention-budget · 2026-12-31 00:55 · UTC+8

[本人发言](https://x.com/thankUcrypto/status/2138317955243061464) · [图 3、4 提供已结束的两笔 MAGMA 仓位](https://x.com/thankUcrypto/status/2138144521573806455)

```json
{
  "id": "x-magma-attention-budget",
  "platform": "x",
  "source_date": "2026-12-31 00:55",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/thankUcrypto/status/2138317955243061464",
  "archive_key": "2138317955243061464",
  "source_kind": "author_post",
  "summary": "12 月 31 日凌晨复盘 MAGMA 时，他把精力和盯盘时间列为短线限制。关于过去能连续盯盘、反复做波段的描述带有假设。",
  "conditions": "如果机会要求持续跟踪深度、撤单或迅速退出，先确认能否在场执行。精力不够就放弃依赖盯盘的部分。把假想的更多收益和已经成交的两笔分开。",
  "verification": "已核对 X 本人公开嵌入正文。用 UTC+8 标注为 12 月 31 日 00:55，UTC 日期为 12 月 30 日。",
  "related_sources": [
    {
      "source_date": "2026-12-30 13:25",
      "source_url": "https://x.com/thankUcrypto/status/2138144521573806455",
      "role": "图 3、4 提供已结束的两笔 MAGMA 仓位"
    }
  ]
}
```

## x-hedge-leg-break · 2026-12-31 03:00 · UTC+8

[社区转发图](https://x.com/kwkwonxbt/status/2138349411759730793)

```json
{
  "id": "x-hedge-leg-break",
  "platform": "x",
  "source_date": "2026-12-31 03:00",
  "source_timezone": "UTC+8",
  "source_url": "https://x.com/kwkwonxbt/status/2138349411759730793",
  "archive_key": "2138349411759730793",
  "source_kind": "community_screenshot",
  "summary": "MAGMA 群聊转发图讨论买现货、空合约收资金费的尾部风险。价差突然扩大时，合约腿可能先失去保证金支撑，剩余现货又来不及卖。",
  "conditions": "分别压力测试溢价继续扩大、保证金不足、合约腿被动减仓、现货转移或卖出受限。强平与自动减仓（ADL）触发机制不同，须查场所规则。图中假设幅度不能当套利阈值。",
  "verification": "核对 @kwkwonxbt 公开转发第 6 至 9 图。属群聊情景推演，未核验原群身份，没有证据证明该情景实际发生。"
}
```
