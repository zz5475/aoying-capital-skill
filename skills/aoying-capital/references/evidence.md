# 证据索引

每个二级标题对应一条完整证据，包含证据编号、直播 ID 和来源日期。网页工具可用 find 定位标题，随后读取完整 JSON 条目。原始记录见 [evidence.json](evidence.json)。

## 主题分组索引

- **事件预期与消息延续**：`x-event-cycle`、`x-tsla-doge`、`live-direct-event`、`live-event-timing`、`radio-news-continuation`、`live-listing-conditions`、`live-session-pattern`、`x-data-day-cross-asset-exit`、`x-weekend-and-catchup-drop`、`x-nvda-peer-earnings-preprice`、`x-nvda-leadership-and-sentiment`、`live-earnings-prepriced-and-fees`、`x-asian-session-preprice`、`x-merger-relative-winner`、`interview-okx1-kline-and-event-decay`、`radio-macro-coefficient-and-entry`、`x-mstr-credit-and-satoshi-paradox`、`x-pre-event-front-run-and-broker-ls`

- **价格确认、行情状态与止损离场**：`x-rightside-reversal`、`x-t0-correction`、`x-low-volatility`、`live-dynamic-exit`、`live-stop-without-reverse`、`live-withdraw-stop`、`live-wide-stop`、`live-confidence-claim`、`x-regime-and-cost-basis`、`radio-judgment-components`、`x-short-vs-top-picking`、`x-no-short-without-weakness`、`x-ath-staggered-tp`、`x-cycle-ma120-discipline`、`weibo-chart-outside-work`、`x-kline-probability-and-edge`、`x-wlfi-spiral-liquidation-short`、`x-evolution-and-leverage-diagnosis`

- **强势标的、补涨演变与板块强弱**：`x-catchup-conditional`、`x-catchup-expiry`、`x-catchup-revision`、`live-strongest`、`live-sector-weakness`、`x-path-dependence-and-ceiling`、`x-nvda-chip-cost-basis-dip`、`x-kol-filter-no-traders`、`interview-okx1-listing-and-smallcap-path`

- **盘口深度、产品口径、资金费与估值供给**：`x-spot-futures-pricing`、`live-depth-and-instrument`、`live-hedged-short`、`live-funding-interpretation`、`live-funding-premium-context`、`live-stale-close-premium`、`x-exchange-data-fields`、`live-execution-costs`、`x-price-versus-supply`、`live-supply-metric-check`、`x-new-token-conditions`、`live-capacity-refusal`、`x-capacity-and-influence`、`x-long-short-ratio-squeeze`、`weibo-negative-basis-and-tiering`、`x-cross-exchange-transfer-friction`、`radio-batch-vs-allin`、`x-grid-black-swan-risk`、`x-msci-cross-market-pitfall`、`radio-follower-liquidity-ethics`、`x-liquidation-orderbook-shorting`

- **杠杆倍数、风险预算与成本盈亏**：`x-risk-budget`、`x-low-leverage-origin`、`x-low-leverage-trade-review`、`x-challenge-account-start`、`live-leverage-reference`、`live-pyramiding-loss-review`、`live-breakeven-net-loss`、`binance-profile-posts`、`interview-okx-ev-and-capital`、`radio-compound-vs-rolling`、`x-a9-qqq-allocation`、`interview-okx2-top-traders-and-sense`、`x-qqq-grid-and-wealth-cap`

- **情绪控制、浮盈回吐与利润出金**：`live-giveback-urge`、`live-withdraw-profit`、`x-withdraw-and-drawdown`、`x-position-bias-and-positioning`、`x-ant-short-drawdown-counterexample`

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

- `live-wide-stop` [2026-04-19 · 直播 39262229307705] 在当时小币空单上说明较宽止损并估计损失金额。

- `live-confidence-claim` [2026-05-06 · 直播 40008408301273] FIL 题材交易中出现确定上涨及无需固定止损的强烈表达。

- `live-withdraw-profit` [2026-06-04 · 直播 41287044119961] 建议跟单获利后将资金移出，并说明在途头寸影响转出。

- `live-stop-without-reverse` [2026-04-22 · 直播 39388978994489] 该段 ETH 交易止损后明确没有立即反手。

- `live-funding-interpretation` [2026-04-24 · 直播 39476854774546] 以特定币种解释资金费符号与多空人数的关系需要核对。

- `live-execution-costs` [2026-05-27 · 直播 40946255461841] 比较不同交易产品的开平仓费用，关注费用对交易结果的影响。

- `binance-profile-posts` [2026-11-29 · 广场] 官方主页显示本人交易与资金规模评论，以及多场直播入口。

- `live-funding-premium-context` [2026-04-23 · 直播 39430681328297] 讨论跨所报价、汇率和现货指数溢价与资金费的关系。

- `live-supply-metric-check` [2026-05-05 · 直播 39973478185177] 交叉比较流通市值与完全稀释估值，同时讨论解锁事件。

- `live-session-pattern` [2026-05-27 · 直播 40962162042226] 在几个交易日的观察基础上利用特定时段的相对弱势。

- `live-stale-close-premium` [2026-06-02 · 直播 41223253330586] 比较美股夜盘现价、旧收盘价、代币化现货及合约报价。

- `live-giveback-urge` [2026-04-21 · 直播 39358752732818] 描述大额浮盈回吐后想赚回账户前高的冲动，最后等待理由更清楚的机会。

- `live-pyramiding-loss-review` [2026-04-25 · 直播 39535744974258] 同段回顾盈利扩仓与ETH加仓提高杠杆后较大止损。

- `live-breakeven-net-loss` [2026-04-21 · 直播 39340302818737] 称一笔交易为保本止损，同时报告仍有净亏损。

- `live-listing-conditions` [2026-04-21 · 直播 39345637060929] 讨论交易所上币事件在不同筹码与市值条件下的表现差异。

- `live-capacity-refusal` [2026-04-25 · 直播 39535744974258] 认为自身头寸占总持仓比例较高而放弃交易，并评估起涨点附近的支撑。

- `x-exchange-data-fields` [2024-07-13 · X] 强调手续费、资金费、标记价、最新价和订单触发口径的基础知识。

- `x-price-versus-supply` [2025-04-02 · X] 指出低流通代币的价格跌幅与流通市值变化可能显著不同。

- `x-new-token-conditions` [2025-05-16 · X] NXPC案例同时包含估值供给风险、横盘行为和跌破后的退出条件。

- `x-regime-and-cost-basis` [2025-12-18 · X] 趋势与震荡期待不同利润空间，成本、杠杆和资金规模共同影响退出。

- `radio-news-continuation` [2025-07-18 · 电台] 新闻后是否存在第二波取决于行情和后续买盘承接，其他阶段追入可能被套。

- `radio-judgment-components` [2025-07-18 · 电台] 建议尽量将盘感拆为形态、指标和当时达到的具体买入条件。

- `x-low-leverage-origin` [2024-07-10 · X] 早期低杠杆表述结合反复爆仓、带单责任与拉长持仓周期的自述。

- `x-low-leverage-trade-review` [2025-03-11 · X] 回顾2024年多个题材交易，自述多数使用1至3倍、部分5倍，并警惕高杠杆归零。

- `x-challenge-account-start` [2026-04-18 · X] 挑战期间自述用1万USDT账户交易ALICE与RAVE，并称一天取得较大盈利。

- `x-short-vs-top-picking` [2026-08-25 · X] 区分做空与摸顶：做空玩快进快出且转强前离场，牛市摸顶拿大结果最易大亏。

- `x-no-short-without-weakness` [2026-08-09 · X] 4小时级别未现阴线前不做空，只做顺势多单波段；小币需待持仓量起来再放大仓位。

- `x-ath-staggered-tp` [2026-09-04 · X] 历史新高突破后不猜顶，以突破前高震荡位为新起点分档止盈并保留底仓。

- `x-long-short-ratio-squeeze` [2025-03-29 · X] 极端空头比例配合大资金多头持仓不动与圆弧底/收敛形态时，上涨可逐级触发空单止损推升价格。

- `x-path-dependence-and-ceiling` [2025-03-29 · X] 警惕路径依赖与“不信邪”逆势摸空强币；同日另述5000万市值以下究极PVP及龙头抬升板块天花板。

- `x-weekend-and-catchup-drop` [2026-10-22 · X] 外盘普跌而加密被少量资金托在高位时，谨防数日内快速补跌；周末偏离回归需在周一股指期货开盘前平仓。

- `x-data-day-cross-asset-exit` [2026-11-13 · X] 宏观数据日属流动性博弈，观察到对数据最敏感的黄金（XAU）向下插针时，带杠杆多单立即触发止盈离场。

- `x-cycle-ma120-discipline` [2026-11-13 · X] 跌破日线MA120后警示逆周期死多；总结“赚钱赚认知的钱，亏钱返贫往往亏在周期”。

- `x-position-bias-and-positioning` [2026-03-31 · X] 持仓决定对宏观消息的偏见解读；另结合高位利好兑现与低位利空出尽分析消息与价格位置的关系。

- `interview-okx-ev-and-capital` [2025-10-13 · 访谈] OKX复采强调盈亏比高于胜率（防一单吞掉九单利润）、不用影响生活的钱交易、水上交易与大回撤后震荡滚仓重建。

- `weibo-chart-outside-work` [2024-07-15 · 微博] 提出“交易在图表内，用功在图表外”，强调无法用一句话说清为什么做、怎么做、何时离场的交易就没必要做。

- `weibo-negative-basis-and-tiering` [2023-09-15 · 微博] 以CYBER期现严重负溢价为例说明主力压期货诱多反向收割，另结合机构视角说明大饼、主流与山寨的流动性分层出货差异。

- `x-cross-exchange-transfer-friction` [2023-10-24 · X] Upbit MINA 高溢价案例：跨所套利与溢价判断须核对链上充值支持网络与主流所提币库存，通道受阻维持溢价而提币落地易砸盘。

- `radio-compound-vs-rolling` [2025-07-18 · 电台] 区分“平仓后用新本金复利”与“单笔趋势内回调/突破滚仓”，指出后者胜率约20%至30%且心理承受要求高。

- `radio-batch-vs-allin` [2025-07-18 · 电台] 按深度与节奏选择分批限价或一笔进场：主流大深度或突发第二波可一笔进，低深度小币分批挂单成交后再挂下一笔。

- `x-nvda-peer-earnings-preprice` [2026-04-30 · X] 同行科技巨头财报暴露AI资本开支不确定性且英伟达相对走弱时，提前预判做空窗口而非等待其自身财报日。

- `x-nvda-chip-cost-basis-dip` [2026-11-10 · X] 抄底英伟达对比美光：回撤至一年区间起点、获利盘清零的头部核心标的优先于仍存大量获利盘的高位标的；同日下午见下游估值缩水与临近CPI即止盈。

- `x-nvda-leadership-and-sentiment` [2026-11-12 · X] 核心人物罢免风险下区分“短期丧事喜办反弹”与“长期确定性丧失”；此前亦在 2026-11-08 捕捉其负面情绪踩踏波段。

- `live-earnings-prepriced-and-fees` [2026-06-26 · 直播 42269917709001] 指出财报前已提前暴跌25%消化预期时财报后反易反弹，反之一直涨到财报前易Sell the news；另比较美股与大饼同等名义仓位的极低手续费差异。

- `x-kol-filter-no-traders` [2025-10-25 · X] 买币过滤规则：当一个币没有任何真实交易员提及、却有一堆混圈子KOL大力输出，而自己又看不懂时，坚决不碰；区分解读代币筹码/走势的交易员声音与做融资/合作外在背调的KOL声音，且拒绝用交易所老板合照或二奢品采访背书。

- `x-grid-black-swan-risk` [2025-10-22 · X] 明确网格工具边界：网格适合在主观判断为窄幅震荡时高抛低吸，但强烈反对不懂交易的人无脑全天候开网格或加杠杆开合约网格，一次10.11级别黑天鹅即可吞掉长期利润并击穿本金。

- `x-kline-probability-and-edge` [2026-11-29 · X] 阐明“纯K线不适合普通人翻身”的数学概率根因：K线本质是概率覆盖，普通人纯靠K线重仓终有赚有亏；必须靠独立分析能力从蛛丝马迹提高胜率，再配合连续性事件重仓吃饱，并述及受领路人茂神影响走出20倍盲目多空。

- `x-asian-session-preprice` [2026-11-27 · X] 指出宏大叙事或中韩救市信号下，亚盘（如韩股海力士、A股）常提前计价美股方向；结合每日回购比例翻倍等政策/微观托底线索判断4小时至日线级别反转；另记录“流动性好一把梭、不好分批进，按亏损金额或走法止损”。

- `x-merger-relative-winner` [2026-11-30 · X] 并购与悲观市定价规则：就算是互利共赢的合并或事件，市场也会比较谁赢得更多；在风险市场整体悲观时，“赢了但赢得少了（或财报超预期不够多）也是输”。

- `x-wlfi-spiral-liquidation-short` [2026-11-30 · X] 第四类长周期空单战法（WLFI案例）：高估值标的遭遇做市商暴雷、确认大平台无战略托底、且仍有大量散户逆势抄底提供燃料时，用无爆仓风险的极低倍小仓（禁言群自述场内0.2x）长期拿空单“当理财/等春节领红包”，博弈螺旋清算。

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

## x-event-cycle · 2025-12-07 09:10

```json
{
  "id": "x-event-cycle",
  "platform": "x",
  "source_date": "2025-12-07 09:10",
  "source_url": "https://x.com/thankUcrypto/status/1997594452794483016",
  "archive_key": "1997594452794483016",
  "summary": "事件开始和结束决定持仓周期，叙事与交易数据是判断依据。",
  "conditions": "说明事件对哪种资产的影响及其有效期。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-tsla-doge · 2025-06-06 11:36

```json
{
  "id": "x-tsla-doge",
  "platform": "x",
  "source_date": "2025-06-06 11:36",
  "source_url": "https://x.com/thankUcrypto/status/1930952003041296846",
  "archive_key": "1930952003041296846",
  "summary": "描述特斯拉先响应事件而 DOGE 滞后的跨市场交易机会。",
  "conditions": "当时的滞后为个案，需核对当前价格响应。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-rightside-reversal · 2026-09-18 18:59

```json
{
  "id": "x-rightside-reversal",
  "platform": "x",
  "source_date": "2026-09-18 18:59",
  "source_url": "https://x.com/thankUcrypto/status/2101023405491487102",
  "archive_key": "2101023405491487102",
  "summary": "原看空预期落空，观察到利空不跌与突破后平空转多。",
  "conditions": "新方向依据来自价格反应与板块强度。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-t0-correction · 2026-08-02 13:12

```json
{
  "id": "x-t0-correction",
  "platform": "x",
  "source_date": "2026-08-02 13:12",
  "source_url": "https://x.com/thankUcrypto/status/2083903687810834822",
  "archive_key": "2083903687810834822",
  "summary": "强调根据新信息和走法及时纠错，并独立承担盈亏。",
  "conditions": "强烈表述包含夸张价格判断，应用时转化为失效条件。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-low-volatility · 2026-10-01 03:45

```json
{
  "id": "x-low-volatility",
  "platform": "x",
  "source_date": "2026-10-01 03:45",
  "source_url": "https://x.com/thankUcrypto/status/2105504377717092804",
  "archive_key": "2105504377717092804",
  "summary": "低波动且新叙事不足时缩小风险敞口、降低杠杆并出金。",
  "conditions": "对应该周行情判断，需要即时验证行情状态。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-catchup-conditional · 2025-05-14 20:51

```json
{
  "id": "x-catchup-conditional",
  "platform": "x",
  "source_date": "2025-05-14 20:51",
  "source_url": "https://x.com/thankUcrypto/status/1922756595328708853",
  "archive_key": "1922756595328708853",
  "summary": "ETH 保持强势、题材轮动与候选币启动共同构成补涨理由。",
  "conditions": "作者明确把市场失去延续作为改变做法的条件。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-catchup-expiry · 2025-05-18 13:16

```json
{
  "id": "x-catchup-expiry",
  "platform": "x",
  "source_date": "2025-05-18 13:16",
  "source_url": "https://x.com/thankUcrypto/status/1924091794285076803",
  "archive_key": "1924091794285076803",
  "summary": "补涨需要盘面与时效，落后币一轮反弹可能就是顶部。",
  "conditions": "龙头与非龙头的筹码和持续资金需求不同。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-catchup-revision · 2025-07-17 15:14

```json
{
  "id": "x-catchup-revision",
  "platform": "x",
  "source_date": "2025-07-17 15:14",
  "source_url": "https://x.com/thankUcrypto/status/1945864578501406966",
  "archive_key": "1945864578501406966",
  "summary": "总结多次补涨失败后倾向有独立事件逻辑或最强标的。",
  "conditions": "保留其方法随经验变化的日期。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-spot-futures-pricing · 2025-05-21 10:51

```json
{
  "id": "x-spot-futures-pricing",
  "platform": "x",
  "source_date": "2025-05-21 10:51",
  "source_url": "https://x.com/thankUcrypto/status/1925142365888741742",
  "archive_key": "1925142365888741742",
  "summary": "现货和合约价差会影响均线价与挂单成交。",
  "conditions": "落实到实际产品、价格口径和订单触发方式。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-risk-budget · 2025-04-14 17:14

```json
{
  "id": "x-risk-budget",
  "platform": "x",
  "source_date": "2025-04-14 17:14",
  "source_url": "https://x.com/thankUcrypto/status/1911830552174612674",
  "archive_key": "1911830552174612674",
  "summary": "开单前思考止损方案，场外保留资金并警惕扛单上头。",
  "conditions": "历史自述与研究应用分别标注。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-withdraw-and-drawdown · 2025-10-12 06:51

```json
{
  "id": "x-withdraw-and-drawdown",
  "platform": "x",
  "source_date": "2025-10-12 06:51",
  "source_url": "https://x.com/thankUcrypto/status/1977265903944581288",
  "archive_key": "1977265903944581288",
  "summary": "自述高风险交易的快速盈利与大回撤，强调场外留存。",
  "conditions": "收益、金额和回撤来自本人自述，完整账本待核验。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-capacity-and-influence · 2025-06-24 07:39

```json
{
  "id": "x-capacity-and-influence",
  "platform": "x",
  "source_date": "2025-06-24 07:39",
  "source_url": "https://x.com/thankUcrypto/status/1937415336166588739",
  "archive_key": "1937415336166588739",
  "summary": "资金规模、跟随者及项目方关注会改变小币交易的执行环境。",
  "conditions": "所述影响力与动机属于作者判断，需要市场数据验证。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-27_40946255461841.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-11_41611202299746.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-18_39216218066234.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-22_39388978994489.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-28_40985038843201.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-26_42269917709001.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-21_40692076754817.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-19_39248159879994.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-19_39262229307705.md"
}
```

## live-wide-stop · 39262229307705 · 2026-04-19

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
  "summary": "在当时小币空单上说明较宽止损并估计损失金额。",
  "conditions": "与撤损讨论来自同一片段，按一个交易案例计数。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-19_39262229307705.md"
}
```

## live-confidence-claim · 40008408301273 · 2026-05-06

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
  "summary": "FIL 题材交易中出现确定上涨及无需固定止损的强烈表达。",
  "conditions": "相邻段含音乐和题材解释，原声语气待核验，保留为差异案例。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-06_40008408301273.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-04_41287044119961.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-22_39388978994489.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-24_39476854774546.md"
}
```

## live-execution-costs · 40946255461841 · 2026-05-27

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
  "summary": "比较不同交易产品的开平仓费用，关注费用对交易结果的影响。",
  "conditions": "具体手续费随产品和账户费率变化，字幕中的金额待核验。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-27_40946255461841.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-23_39430681328297.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-05_39973478185177.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-05-27_40962162042226.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-02_41223253330586.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-21_39358752732818.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-25_39535744974258.md"
}
```

## live-breakeven-net-loss · 39340302818737 · 2026-04-21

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
  "summary": "称一笔交易为保本止损，同时报告仍有净亏损。",
  "conditions": "亏损可能涉及费用、资金费和成交偏差，材料不足以确定分项。",
  "verification": "第三方字幕整理与相邻段文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-21_39340302818737.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-21_39345637060929.md"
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
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-04-25_39535744974258.md"
}
```

## x-exchange-data-fields · 2024-07-13 16:11

```json
{
  "id": "x-exchange-data-fields",
  "platform": "x",
  "source_date": "2024-07-13 16:11",
  "source_url": "https://x.com/thankUcrypto/status/1812157894311444786",
  "archive_key": "1812157894311444786",
  "summary": "强调手续费、资金费、标记价、最新价和订单触发口径的基础知识。",
  "conditions": "具体机制以交易所对应产品说明核对，保留其原文的经验性表述。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-price-versus-supply · 2025-04-02 05:25

```json
{
  "id": "x-price-versus-supply",
  "platform": "x",
  "source_date": "2025-04-02 05:25",
  "source_url": "https://x.com/thankUcrypto/status/1907303358123442431",
  "archive_key": "1907303358123442431",
  "summary": "指出低流通代币的价格跌幅与流通市值变化可能显著不同。",
  "conditions": "检查期间流通供给变化及市值计算口径。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-new-token-conditions · 2025-05-16 02:04

```json
{
  "id": "x-new-token-conditions",
  "platform": "x",
  "source_date": "2025-05-16 02:04",
  "source_url": "https://x.com/thankUcrypto/status/1923197913607569845",
  "archive_key": "1923197913607569845",
  "summary": "NXPC案例同时包含估值供给风险、横盘行为和跌破后的退出条件。",
  "conditions": "数值与判断为2025年5月历史自述，具体币量字段待核对。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
}
```

## x-regime-and-cost-basis · 2025-12-18 15:40

```json
{
  "id": "x-regime-and-cost-basis",
  "platform": "x",
  "source_date": "2025-12-18 15:40",
  "source_url": "https://x.com/thankUcrypto/status/2001678874531500443",
  "archive_key": "2001678874531500443",
  "summary": "趋势与震荡期待不同利润空间，成本、杠杆和资金规模共同影响退出。",
  "conditions": "该帖提到的成本和持有计划限于当时账户。",
  "verification": "原帖档案文本阅读，原帖页面逐条核验待补充"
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

## x-low-leverage-origin · 2024-07-10 06:40

```json
{
  "id": "x-low-leverage-origin",
  "platform": "x",
  "source_date": "2024-07-10 06:40",
  "source_url": "https://x.com/thankUcrypto/status/1810927083037868354",
  "archive_key": "1810927083037868354",
  "summary": "早期低杠杆表述结合反复爆仓、带单责任与拉长持仓周期的自述。",
  "conditions": "对低杠杆的价值判断保留为2024年原发言，账户权益分母、完整交易流水及跟单结果未取得。",
  "verification": "第三方原帖档案全文阅读；原帖页面返回200并取得部分页面摘要，完整正文核验待补充"
}
```

## x-low-leverage-trade-review · 2025-03-11 03:30

```json
{
  "id": "x-low-leverage-trade-review",
  "platform": "x",
  "source_date": "2025-03-11 03:30",
  "source_url": "https://x.com/thankUcrypto/status/1899301797225025701",
  "archive_key": "1899301797225025701",
  "summary": "回顾2024年多个题材交易，自述多数使用1至3倍、部分5倍，并警惕高杠杆归零。",
  "conditions": "收益和倍数按回顾性自述处理，不同交易的账户权益与止损并未逐笔取得。",
  "verification": "第三方原帖档案全文阅读；原帖页面返回200并取得部分页面摘要，完整正文核验待补充"
}
```

## x-challenge-account-start · 2026-04-18 13:19

```json
{
  "id": "x-challenge-account-start",
  "platform": "x",
  "source_date": "2026-04-18 13:19",
  "source_url": "https://x.com/thankUcrypto/status/2045492385917153611",
  "archive_key": "2045492385917153611",
  "summary": "挑战期间自述用1万USDT账户交易ALICE与RAVE，并称一天取得较大盈利。",
  "conditions": "支持小账户挑战的资金背景，未提供该帖各单名义杠杆、完整交割单及整体资产。盈利属于来源自述。",
  "verification": "第三方原帖档案全文阅读，原帖页面及完整交割单待核实"
}
```

## x-short-vs-top-picking · 2026-08-25 20:56

```json
{
  "id": "x-short-vs-top-picking",
  "platform": "x",
  "source_date": "2026-08-25 20:56",
  "source_url": "https://x.com/thankUcrypto/status/2092355382555578812",
  "archive_key": "2092355382555578812",
  "summary": "区分做空与摸顶：做空玩快进快出且转强前离场，牛市摸顶拿大结果最易大亏。",
  "conditions": "结合 2026-08-31 帖子“牛市不做长空”及当笔自述亏损复盘使用，需核对当前趋势周期。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-no-short-without-weakness · 2026-08-09 06:34

```json
{
  "id": "x-no-short-without-weakness",
  "platform": "x",
  "source_date": "2026-08-09 06:34",
  "source_url": "https://x.com/thankUcrypto/status/2086340408263770130",
  "archive_key": "2086340408263770130",
  "summary": "4小时级别未现阴线前不做空，只做顺势多单波段；小币需待持仓量起来再放大仓位。",
  "conditions": "4小时K线为当时盘面观察举例，实际应用需核对标的持仓量与流动性。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-ath-staggered-tp · 2026-09-04 06:18

```json
{
  "id": "x-ath-staggered-tp",
  "platform": "x",
  "source_date": "2026-09-04 06:18",
  "source_url": "https://x.com/thankUcrypto/status/2095758457182020031",
  "archive_key": "2095758457182020031",
  "summary": "历史新高突破后不猜顶，以突破前高震荡位为新起点分档止盈并保留底仓。",
  "conditions": "20%、50%、70%与留3成仓位为该笔ZEC案例做法，不同资产波动率需调整比例。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-long-short-ratio-squeeze · 2025-03-29 03:47

```json
{
  "id": "x-long-short-ratio-squeeze",
  "platform": "x",
  "source_date": "2025-03-29 03:47",
  "source_url": "https://x.com/thankUcrypto/status/1905829161035600298",
  "archive_key": "1905829161035600298",
  "summary": "极端空头比例配合大资金多头持仓不动与圆弧底/收敛形态时，上涨可逐级触发空单止损推升价格。",
  "conditions": "需同时核对圆弧底/收敛结构与现货套保背景，不可仅凭单一空头比例推断挤空。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-path-dependence-and-ceiling · 2025-03-29 10:23

```json
{
  "id": "x-path-dependence-and-ceiling",
  "platform": "x",
  "source_date": "2025-03-29 10:23",
  "source_url": "https://x.com/thankUcrypto/status/1905928891296014569",
  "archive_key": "1905928891296014569",
  "summary": "警惕路径依赖与“不信邪”逆势摸空强币；同日另述5000万市值以下究极PVP及龙头抬升板块天花板。",
  "conditions": "结合 2025-03-29 同日 1905837387638518187 与 1905942089226956919 帖子理解板块容量与龙头上限。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-weekend-and-catchup-drop · 2026-10-22 11:55

```json
{
  "id": "x-weekend-and-catchup-drop",
  "platform": "x",
  "source_date": "2026-10-22 11:55",
  "source_url": "https://x.com/thankUcrypto/status/2113237843082682570",
  "archive_key": "2113237843082682570",
  "summary": "外盘普跌而加密被少量资金托在高位时，谨防数日内快速补跌；周末偏离回归需在周一股指期货开盘前平仓。",
  "conditions": "结合 2026-09-06 注意力分流减仓及 2026-10-24 周末插针开盘前平仓帖子，对照外盘同步走势核验。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-data-day-cross-asset-exit · 2026-11-13 14:08

```json
{
  "id": "x-data-day-cross-asset-exit",
  "platform": "x",
  "source_date": "2026-11-13 14:08",
  "source_url": "https://x.com/thankUcrypto/status/2121243901801701402",
  "archive_key": "2121243901801701402",
  "summary": "宏观数据日属流动性博弈，观察到对数据最敏感的黄金（XAU）向下插针时，带杠杆多单立即触发止盈离场。",
  "conditions": "该案例为 PPI 数据日实盘处理，跨市场最敏感标的随当期宏观主题变化。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-cycle-ma120-discipline · 2026-11-13 02:29

```json
{
  "id": "x-cycle-ma120-discipline",
  "platform": "x",
  "source_date": "2026-11-13 02:29",
  "source_url": "https://x.com/thankUcrypto/status/2121067893916041341",
  "archive_key": "2121067893916041341",
  "summary": "跌破日线MA120后警示逆周期死多；总结“赚钱赚认知的钱，亏钱返贫往往亏在周期”。",
  "conditions": "结合同日 2121079891747860719 对周期敬畏的表述，核对当前大周期均线与流动性位置。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-position-bias-and-positioning · 2026-03-31 17:17

```json
{
  "id": "x-position-bias-and-positioning",
  "platform": "x",
  "source_date": "2026-03-31 17:17",
  "source_url": "https://x.com/thankUcrypto/status/2039029392706568437",
  "archive_key": "2039029392706568437",
  "summary": "持仓决定对宏观消息的偏见解读；另结合高位利好兑现与低位利空出尽分析消息与价格位置的关系。",
  "conditions": "结合 2026-11-09 2119888081277124859 对“大家都觉得跌”与高低位消息定价的讨论使用。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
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

## x-cross-exchange-transfer-friction · 2023-10-24 16:20

```json
{
  "id": "x-cross-exchange-transfer-friction",
  "platform": "x",
  "source_date": "2023-10-24 16:20",
  "source_url": "https://x.com/thankUcrypto/status/1716731361309184043",
  "archive_key": "1716731361309184043",
  "summary": "Upbit MINA 高溢价案例：跨所套利与溢价判断须核对链上充值支持网络与主流所提币库存，通道受阻维持溢价而提币落地易砸盘。",
  "conditions": "来自 X 线程补全归档，具体充值网络与充提状态随交易所实时调整。",
  "verification": "第三方 X 补全归档全文阅读，原帖页面核验待补充"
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

## x-nvda-peer-earnings-preprice · 2026-04-30 14:11

```json
{
  "id": "x-nvda-peer-earnings-preprice",
  "platform": "x",
  "source_date": "2026-04-30 14:11",
  "source_url": "https://x.com/thankUcrypto/status/2049854247400095916",
  "archive_key": "2049854247400095916",
  "summary": "同行科技巨头财报暴露AI资本开支不确定性且英伟达相对走弱时，提前预判做空窗口而非等待其自身财报日。",
  "conditions": "结合 2026-05-04/05 2051295448024088773 与 2051716545953575300 空NVDA止盈且账号收益率重回2300%的自述，完整交割单待核验。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-nvda-chip-cost-basis-dip · 2026-11-10 10:03

```json
{
  "id": "x-nvda-chip-cost-basis-dip",
  "platform": "x",
  "source_date": "2026-11-10 10:03",
  "source_url": "https://x.com/thankUcrypto/status/2120094867930087807",
  "archive_key": "2120094867930087807",
  "summary": "抄底英伟达对比美光：回撤至一年区间起点、获利盘清零的头部核心标的优先于仍存大量获利盘的高位标的；同日下午见下游估值缩水与临近CPI即止盈。",
  "conditions": "结合同日 13:46 2120151172153778282 见ANT估值下调及CPI前平仓（“君子不立危墙”）共同阅读。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## x-nvda-leadership-and-sentiment · 2026-11-12 15:07

```json
{
  "id": "x-nvda-leadership-and-sentiment",
  "platform": "x",
  "source_date": "2026-11-12 15:07",
  "source_url": "https://x.com/thankUcrypto/status/2120896324006732148",
  "archive_key": "2120896324006732148",
  "summary": "核心人物罢免风险下区分“短期丧事喜办反弹”与“长期确定性丧失”；此前亦在 2026-11-08 捕捉其负面情绪踩踏波段。",
  "conditions": "结合 2026-11-08 2119551677149921371 与 2026-11-12 2120720964174696753 共同理解事件情绪踩踏与长期基本面破坏的差异。",
  "verification": "第三方原帖档案全文阅读，原帖页面逐条核验待补充"
}
```

## live-earnings-prepriced-and-fees · 42269917709001 · 2026-06-26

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
  "summary": "指出财报前已提前暴跌25%消化预期时财报后反易反弹，反之一直涨到财报前易Sell the news；另比较美股与大饼同等名义仓位的极低手续费差异。",
  "conditions": "同时结合 2026-05-27 40946255461841 第52段（230万美股42U手续费 vs 200万大饼4000U）及第25段做最强标的讨论。",
  "verification": "第三方字幕整理文本阅读，未逐句核听原声",
  "archive_url": "https://suoha888.github.io/Trader-Archives/thankucrypto/docs/lives/2026-06-26_42269917709001.md"
}
```

## x-kol-filter-no-traders · 2025-10-25 05:57

```json
{
  "id": "x-kol-filter-no-traders",
  "platform": "x",
  "source_date": "2025-10-25 05:57",
  "source_url": "https://x.com/thankUcrypto/status/1981963353473118590",
  "archive_key": "1981963353473118590",
  "summary": "买币过滤规则：当一个币没有任何真实交易员提及、却有一堆混圈子KOL大力输出，而自己又看不懂时，坚决不碰；区分解读代币筹码/走势的交易员声音与做融资/合作外在背调的KOL声音，且拒绝用交易所老板合照或二奢品采访背书。",
  "conditions": "同时结合 2026-11-30 X原帖 2127264506099429439（拒绝用合照做背书与二奢采访，“你认识谁不重要，谁认识你很重要”）。",
  "verification": "第三方原帖档案全文阅读，并交叉核对 2026-11-30 X 原帖页面"
}
```

## x-grid-black-swan-risk · 2025-10-22 21:52

```json
{
  "id": "x-grid-black-swan-risk",
  "platform": "x",
  "source_date": "2025-10-22 21:52",
  "source_url": "https://x.com/thankUcrypto/status/1980995614629630064",
  "archive_key": "1980995614629630064",
  "summary": "明确网格工具边界：网格适合在主观判断为窄幅震荡时高抛低吸，但强烈反对不懂交易的人无脑全天候开网格或加杠杆开合约网格，一次10.11级别黑天鹅即可吞掉长期利润并击穿本金。",
  "conditions": "x_supplement 补全归档条目；另可对照 2026-04-23 币安直播关于网格在黑天鹅区间流动性踩踏与无法撤单风险。",
  "verification": "第三方 X 补全档案全文阅读，原帖页面逐条核验待补充"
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

## x-merger-relative-winner · 2026-11-30 05:49

```json
{
  "id": "x-merger-relative-winner",
  "platform": "x",
  "source_date": "2026-11-30 05:49",
  "source_url": "https://x.com/thankUcrypto/status/2127158118710980855",
  "archive_key": "2127158118710980855",
  "summary": "并购与悲观市定价规则：就算是互利共赢的合并或事件，市场也会比较谁赢得更多；在风险市场整体悲观时，“赢了但赢得少了（或财报超预期不够多）也是输”。",
  "conditions": "结合 2026-11-30 讨论 SpaceX 与 TSLA 换股传闻对高市值合并甲方与弹性受益方的不对称定价，以及此前 AI 科技股财报后走法。",
  "verification": "X 原帖全文页面直读核验（2026-11-30）"
}
```

## x-wlfi-spiral-liquidation-short · 2026-11-30 09:19

```json
{
  "id": "x-wlfi-spiral-liquidation-short",
  "platform": "x",
  "source_date": "2026-11-30 09:19",
  "source_url": "https://x.com/thankUcrypto/status/2127210922192363998",
  "archive_key": "2127210922192363998",
  "summary": "第四类长周期空单战法（WLFI案例）：高估值标的遭遇做市商暴雷、确认大平台无战略托底、且仍有大量散户逆势抄底提供燃料时，用无爆仓风险的极低倍小仓（禁言群自述场内0.2x）长期拿空单“当理财/等春节领红包”，博弈螺旋清算。",
  "conditions": "需与“牛市摸强币大顶”严格隔离：该战法前提是基本面信用破产+零托底+低倍无爆仓敞口。结合 11-29 2126988291157483594 与 @kwkwonxbt 2127008439830540737 禁言群截图。",
  "verification": "X 原帖图文、引用原帖及禁言群截图交叉核验（2026-11-30）"
}
```

## x-msci-cross-market-pitfall · 2026-11-30 17:27

```json
{
  "id": "x-msci-cross-market-pitfall",
  "platform": "x",
  "source_date": "2026-11-30 17:27",
  "source_url": "https://x.com/thankUcrypto/status/2127333746810777627",
  "archive_key": "2127333746810777627",
  "summary": "跨市场同标的溢价与指数被动调仓踩坑自省：见韩美海力士溢价显著收敛（@RedHotK0042730 转群发言曾提4.5%溢价）并叠加主观偏空美股而选择单腿裸空韩海，撞上尾盘 MSCI 调仓被动买盘硬拉2.5%且美海未跟；自省标准配对做法应“多美海空韩海”。",
  "conditions": "结合同日 @RedHotK0042730 2127319551541129729 群聊溢价记录；提示做空或溢价回归交易必须提前排查指数成分调整与被动资金日。",
  "verification": "X 原帖全文及群聊截图交叉核验（2026-11-30）"
}
```

## x-a9-qqq-allocation · 2026-11-30 17:03

```json
{
  "id": "x-a9-qqq-allocation",
  "platform": "x",
  "source_date": "2026-11-30 17:03",
  "source_url": "https://x.com/thankUcrypto/status/2127327646338179117",
  "archive_key": "2127327646338179117",
  "summary": "准A9阶段最新资金架构：总资产近890.4万U（大A 300多万、海力士1X-2X波段三下约1300万，且坦言实际8成时间在亏钱）后主动降仓防复利反噬；仅留1M做主动交易（带单与自营各半），其余近8M的2/3配QQQ（仅回调风险时作保证金1x波段空，其余时间不动）与1/3做U本位理财及套利。",
  "conditions": "结合 2026-11-30 2127221015675863398（币安钱包余额8,904,008.80 U）、2127213225171464655（SKHYNIX 1X +138.58万U）与 @kwkwonxbt 2126130969115840664（11-27 迈入A9群聊：2X“火星人”低杠杆防返贫、5%分档到25%-30%平完大底仓）。",
  "verification": "X 原帖全文及实盘余额/仓位历史截图直读核验（2026-11-30）"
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
  "time_start": "43:44",
  "time_end": "73:30",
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
  "time_start": "13:50",
  "time_end": "31:13",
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

## x-evolution-and-leverage-diagnosis · 2026-12-01 18:15

```json
{
  "id": "x-evolution-and-leverage-diagnosis",
  "platform": "x",
  "source_date": "2026-12-01 18:15",
  "source_url": "https://x.com/thankUcrypto/status/2127708131069235568",
  "archive_key": "2127708131069235568",
  "summary": "明确“交易看跨版本进化能力，而非天赋”与拿不住仓位的真实归因：24年空名人币、25年震荡、26年做美股，不进化就停在旧周期；拿不住本质只有两点——仓位大影响生活或杠杆高怕反向爆仓，根治靠降仓降杠杆；同时驳斥“赚了归自己牛逼、亏了怪市场反人性”。",
  "conditions": "结合同帖聊天截图判断“流动性不爆炸溢出难有加密新牛市”，并与 2026-11-30 2127344619306574011 对比：除流动性外还需加密梦想比 AI 更大。",
  "verification": "X 原帖全文及3张微信聊天截图直读核验（2026-12-04）"
}
```

## x-mstr-credit-and-satoshi-paradox · 2026-11-30 21:02

```json
{
  "id": "x-mstr-credit-and-satoshi-paradox",
  "platform": "x",
  "source_date": "2026-11-30 21:02",
  "source_url": "https://x.com/thankUcrypto/status/2127387857824469177",
  "archive_key": "2127387857824469177",
  "summary": "大周期转向与协议/机构信用反身性框架：指出微策略（MSTR）回购自家 STRC 的支出数倍于买 BTC，一旦深熊现金耗尽（推演每周约2.3亿现金消耗与年底/春节前卖币触发点）或引发死亡螺旋；对比 USD1 靠银行强兑付，比特币靠去中心化信用并点出“中本聪地址量子升级悖论”，明确“量子只是催化剂，大周期到了”。",
  "conditions": "结合 2026-12-01 2127609234317816311（探65000–67000反弹力度）及 12-03~04 群聊实录（@sol_jingou 2128737279963500884、@kwkwonxbt 2128707218879176905 与 Metaplanet 信号），与 2025-06 对微策略/BTC 长牛观点构成周期演进对照。",
  "verification": "X 原帖全文、图文及12-03~04群聊截图交叉核验（2026-12-04）"
}
```

## x-liquidation-orderbook-shorting · 2026-12-02 00:33

```json
{
  "id": "x-liquidation-orderbook-shorting",
  "platform": "x",
  "source_date": "2026-12-02 00:33",
  "source_url": "https://x.com/kwkwonxbt/status/2127803161633292521",
  "archive_key": "2127803161633292521",
  "summary": "垂直逼空/爆仓插针做空盘口法则：明确极速挤空不存在预设固定做空点位（无法提前预知空头穿仓打穿到哪），应盯紧盘口买一/卖一订单簿上的强平买单规模（如800万至1000万强平单吃盘与平台接管仓位），等强平买盘接近消化完毕再空进去；同日实盘记有 $TRUMP 亏3万刀止损及海力士空单 -11.14万U 认亏。",
  "conditions": "源自 熬鹰资本-个人发言 群聊实录（@kwkwonxbt 2127803161633292521 与 2127941637297119265），海力士认亏及迅速切换多单另见 @wufang386 2127649379393978466。",
  "verification": "X 用户转发群聊截图及 TG 交易信号截图直读核验（2026-12-04）"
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
