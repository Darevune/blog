# 自主接续入口

2027 年沪深公告已检出；原定时巡检解析深交所的“周X”失败。[修复与证据](reports/2026-12-25-observation-coverage/calendar-2027.md)已在隔离环境验证，接续验证正式准入与跨年消费链，不回填旧失败记录。

[独立采集覆盖复算](reports/2026-12-25-observation-coverage/README.md)已核 11 月封存及 12 月开放覆盖，后续核 25 日独立采集回执；不与账户和扩围配对混计。

[原模拟账户连续性](reports/2026-12-25-forward-continuity/README.md)：截至 12 月 25 日，18 户累计 37 个估值交易日；历史前缀未变，与扩围配对进度分开记录。

12 月 25 日定时收盘已封存，三源价格 8/12；次晨登记未到，成对交易日仍 10/30。原 17:45 归档已覆盖第二期缺项并通过双盘实物恢复；接续核 26 日 08:15（北京时间）登记。详见[第十一日收盘核验](reports/2026-12-25-expansion-recheck/close-25.md)。

[第二期补价](reports/2026-12-25-expansion-recheck/README.md)已复验，不改原时点；续核后续原归档及新增定时回执。

[双盘容量观测](reports/2026-12-25-review-restore/capacity.md)：主盘约余 3.7 GiB；归档对象新增与文件系统净增长分开核算，暂不扩量。

[前两期完整双盘恢复](reports/2026-12-25-review-restore/dual-disk.md)两盘各恢复首期 632、第二期累计 1,094 个路径，四次复验通过；继续监测主盘余量。

逆回购接续 ETF 已建立模拟现金门槛；实测可用时点、成交报价与费用仍缺，不启用实盘或改变冻结账户。

[逆回购费用与可用性](reports/2026-12-25-repo-settlement/README.md#费用与资金可用性证据边界)已查规则，下一步核明确时点和真实报价；勿以当日可用推定开盘可用。

[逆回购费用情景](reports/2026-12-25-repo-settlement/README.md#费用情景)复跑通过；接续真实费用和可用时间核验，不将情景用于成交排名。

[逆回购日线字段复核](reports/2026-12-25-repo-settlement/README.md#可复跑的量额字段检查)已提供可复跑脚本；仍待时点报价与实际费用。25 日扩围尚未到收盘采集时间。

[逆回购共同窗日期审计](reports/2026-12-25-repo-settlement/README.md#共同窗占款天数审计)已核，官方日线各 439 日已核，后续补固定时点成交、费用与可用日，勿用名义期限或日线替代。

[逆回购定盘样例](reports/2026-12-25-repo-settlement/README.md#官方定盘样例不是成交利率)已核三日计息。现有定盘仅作参照，待补时点和费用证据。

[逆回购交收切片](reports/2026-12-25-repo-settlement/README.md)已完成，接续 204001/204007 时点行情、券商费用和资金可用规则；暂不做收益排名。

[假设现金对照](reports/2026-12-25-bond-compare/511260.md#假设现金利率对照)已重跑；下一步补可成交逆回购时点和资金可用性，不把情景利率作为市场数据。

[三只国债共同窗估值](reports/2026-12-25-bond-compare/511260.md)已加入十年期且独立对账；接续盘口与短期现金管理基准，不能视为成交收益。

[511260 非分红正文](reports/2026-12-25-bond-compare/511260.md#第-33-轮非分红公告正文)已审三份，下一步实现含分红同窗估值与独立复算，不将净价指数当作基金总收益。

[511260 场内分红](reports/2026-12-25-bond-compare/511260.md#场内分红逐份核对)五笔已摘录，四笔与期报一致。接续第五笔交叉证据、登记日交易资格和其他公司行动核验。

[511260 首批原件](reports/2026-12-25-bond-compare/511260.md)已封存并通过三源同窗价格核验；下一步逐份核分红并交叉验证公司行动，不提前算总收益。

[国债全天份额配对](reports/2026-12-25-bond-compare/README.md#日线拒单归因)已补齐两只各439日，下一步优先511260证据，盘口与实际成本仍单列未知。

[日线拒单归因](reports/2026-12-25-bond-compare/README.md#日线拒单归因)已核开盘至日高低空间和短债名义参与率；盘口仍未知，勿凭全天成交量证明开盘成交。

[国债整手执行诊断](reports/2026-12-25-bond-compare/README.md#20-万元整手执行诊断)双边完成仅 1/1/0，不能排名。接续实际成交成本证据和 511260；原验收不变。

[国债同窗成本敏感性](reports/2026-12-25-bond-compare/README.md#成本敏感性)重现零成本基准并对照六档费率。继续独立全窗核算、20万元整手成交模拟与511260证据验收。

[场内国债期限首轮对照](reports/2026-12-25-bond-compare/README.md)已完成 511160 与 511010 的收盘估值比较；下一步独立复算、核可执行成本，再补 511260。跨期恢复与双盘验收继续保留。

[12 月 25 日首两期隔离恢复](reports/2026-12-25-review-restore/README.md)已通过，第二期需叠加首期；下一步显式处理跨期依赖、核双盘和容量，再推进 40 万元场内稳健对照。原周期不变。

[独立留存工具](reports/2026-12-17-trigger-check/README.md)已核 17 日，票据存于主机非临时目录。18 日 17:45 后手动采证并另验双盘，未设置新定时器。

[原触发门槛核对](reports/2026-12-17-trigger-check/README.md)：13 日服务日志在，但未找到原定时触发观测；17 日正对照不可替代。勿越级上线。18 日归档后及时独立保存当日触发记录。

[扩围四日二次补核](reports/2026-12-17-expansion-slow/README.md)补齐 15 个缺口，无须重复采集；等待 18 日原登记，首期复盘须区分定时与事后。跨境旧展示固定截止已核。

[三接口行情截止已核](reports/2026-12-17-market-cutoffs/README.md)：默认 v8 限至 10 日、v9 至 11 日、前瞻展示分证券。勿拼接或越级替换，续核版本发布条件和扩围补价。

[只读工作台已重载](reports/2026-12-17-dashboard-reload/README.md)。勿重复重启，续核行情默认研究版本截止日及其他页面，未替换工作台版本。

[HB1 全量独立复算](reports/2026-12-17-hb1-audit/README.md)通过，不增加独立样本。继续核扩围行情缺口和工作台原址，次晨登记及双盘按原定时验收。

[HB1 国债未成交复核](reports/2026-12-17-hb1-fills/README.md)：191 次均因滑点后高于当日最高，全部与现金对照一致。继续独立核其他组合，原参数不变。

[HB1 结果](reports/2026-12-17-hb1/README.md)已算。主比较 440 个三年起点仅 1 个不重叠，下一步核 191 次国债未成交与其余组别；勿把全成交子集当整体。

[HB1 设计](reports/2026-12-17-hydro-bond-design/README.md)已在首次组合计算前登记。下一步按固定 27 组执行，原单股结果不变。

21:30 Ubuntu 健康定时实收：账户至 17 日、审核队列空，仅 `missed_schedule`，离线恢复不替代原定时成功。核下次原任务，勿清除失败。[水电全量复算及重复峰谷](reports/2026-12-17-hydro-audit/README.md)已核。

[水电逐日起点](reports/2026-12-17-hydro-rolling/README.md)已复现，接续独立全量复算与风险归因。定时登记及双盘验收仍按真实时点。

12 月 17 日 21:23 [四日补价](reports/2026-12-17-sohu-recheck/README.md)新增 4 个，另 15 个 HTTP 503；需低频跟进，不改原时点。正式登记仍待次晨。

12 月 17 日 21:19 [扩围四对定时回执已核](reports/2026-12-17-expansion-pairs/README.md)，17 日仅收盘，下一步核 18 日 08:15 原登记及首期复盘，另查剩余 19 个基金日价格缺口。

12 月 17 日 21:16 [生产离线恢复](reports/2026-12-17-offline-recovery/README.md)已发布至 17 日，原定时失败保留。核下一次健康实收、工作台读回、18 日双盘及扩围配对；勿重复恢复或重置失败。

12 月 17 日已完成[两盘各两个快照旧版 90 项落盘恢复](reports/2026-12-17-archive-readback/README.md)。候选归档补入分红加载器，仅小集演练。下一步核生产基线、备份与候选完整清单，不复制隐藏属性文件，工作台仍按顺序单独发布。

12 月 17 日 21:09 [副本发布与公告队列核对](reports/2026-12-17-distribution-queue/README.md)通过，生产仍是 16 日。下一步优先核归档格式、容量和隔离恢复，不提升临时副本。

12 月 17 日 21:05 [事件准入候选完整日报预演](reports/2026-12-17-distribution-admission/README.md)已准备未发布。下一步核审核队列、归档格式和容量，按 Git 原字节复核后再处理生产。临时失败记录已列明。

12 月 17 日[三包重放结果一致](reports/2026-12-17-shadow-forward/README.md)，仅进程内试验，未解除阻断。下一步正式事件需绑定双源证据、检测撤回与缺失、检查归档依赖与盘余量；不能直接部署试验脚本。

12 月 17 日 20:56 已完成[第三方分红表与分日账本预演](reports/2026-12-17-dividend-ledger/README.md)。下一步核生产事件准入与连续账户重放；预演不能补原日任务或真实到账。

12 月 17 日[三个公告包已重建](reports/2026-12-17-notice-reconciliation/README.md)，两份 510300 旧决定有效；仅 511010 需有影响事件核验。下一步核独立来源和分日会计，不得加入无影响名单。

12 月 17 日先处理 [511010 分红及收盘阻断](reports/2026-12-17-daily-gate/README.md)，账户截至 16 日。数据盘已用 99%，不得清除旧证据。原双盘恢复和扩围逐日配对仍须核实，下文日期为历史交接。

12 月 12 日 21:38 读到两盘各缺 3,742,977 字节正文，原版本 90 个文件均与 GitHub 基线一致。12 月 13 日仍以原定 17:45 双盘任务的真实回执和原路径恢复结果验收。[空间与增量实测](reports/2026-12-12-next-archive-capacity/README.md)

指数权重候选版已在独立 Ubuntu 完成人和 Agent 验收，保守可见时点为北京时间 12 月 12 日 21:17:56.162902。12 月 13 日 17:45 先等原定时双盘，各恢复原 90 件后才可单独启用既定 f8774588 版本。本次候选的生产切换还需以上线后的实际基线复核、单独发布及原址验收。观察计数继续凭真实交易日回执推进。[操作、截图和回执](reports/2026-12-12-index-weight-workbench/README.md)

9 月持仓对照新增三只基金的股票仓位拆分及 AMD 的指数权重。两份恒生指数公司日报系列已建立 12 月 4、7、11 日三个权重日的对照。将来核 12 月同日基金持仓时可引用这些日期，9 月两个港股指数的完整十项仍待原件。下一项运行验收仍按 12 月 13 日 17:45 原归档、17:50 续办执行。[季末分母](reports/2026-12-12-etf-index-weight-gaps/README.md) · [AMD 来源](reports/2026-12-12-spx-amd-index-weight/README.md) · [港股指数基线](reports/2026-12-12-hk-index-daily-weights/README.md)

次批 2,213 个历史窗口的收益与回撤复核、三只国债 ETF 两个期末的利率压力已单列。两项结果供人和 Agent 读取，30 日观察仍为 1/30、五日复盘 0/6。下一项是 12 月 13 日原 17:45 归档后的双盘恢复。[全部起点与示例净值图](reports/2026-12-12-next-cohort-return-risk/README.md) · [三只国债 ETF](reports/2026-12-12-government-rate-shocks/README.md)

本轮按当前对话最后确认的额度规则执行。可核实的剩余额度降至 5% 或以下时，保存进度并暂停目标。

第二批的最差期回放已在 GitHub 封存，独立 Ubuntu 上的 Agent、桌面及手机已验收。原网址目前仍提供 17:48 版本。当前首要交接是北京时间 12 月 13 日 17:45 原定时双盘归档：从两盘各按原路径恢复原版 90 件并逐一校对，成功后才可启用运行提交 `f877458863ab332bca16e324dd5798273fada774`。本对话已安排 17:50 一次性续办核验。随后按 12 月 14 日收盘与次日登记推进第 2 个真实交易日。[待启用操作和回执](reports/2026-12-12-next-worst-workbench/README.md) · [最差期七组同窗](reports/2026-12-12-next-cohort-worst/README.md)

当前从第二个真实交易日续办。12 月 12 日 17:45 原 Ubuntu 定时归档已成功，主盘及镜像各核 29,355 件，镜像另隔离恢复 3,906 件。17:48 原工作台已接入次批 7 组历史对照，研究原件的 GitHub 可见时间为北京时间 17:38:38.606133。次批的 90 件是在此次归档后部署，留待下一次原定时任务核对是否实际写入双盘。[17:45 实收](reports/2026-12-12-1745-archive/README.md) · [次批工作台和 Agent](reports/2026-12-12-next-cohort-workbench/README.md)

观察已记 1/30 个交易日、五日复盘 0/6。按已核境内日历，下一交易日是 12 月 14 日，先核 17:30 收盘回执和次日 08:15 登记，第一期预计核至 12 月 17 日。查不到的新公告、正式净值和盘中实际成交继续按原证据门槛处理。另外可从 229 个已到期的股票模拟查看分批费用和月末预算。操作额度按用户最后确认的剩余额度口径执行。[首日回执](reports/2026-12-12-expansion-first-paired-receipt/README.md) · [含分红的逐日股票模拟](reports/2026-12-12-stock-daily-entry/README.md)

## 此前交接记录

12 月 12 日 16:44 核验时，12 月 11 日收盘后取得的两批搜狐补采 30 件均已回到 Ubuntu 归档库存。运行目录缺历史离线工具的失败已留证，隔离 Ubuntu 从恢复原件复算候选汇总及 14 份同窗回放均通过。下一次核验请从原 17:45 双盘任务的实收清单逐件检查这 30 件，并按原定时器观察下一交易日。[恢复回执及 GitHub 复算方式](reports/2026-12-12-pilot-pairs-workbench/README.md#复算)

首批候选工作台与 Agent 已于北京时间 12 月 12 日 16:31 通过生产验收，桌面与两种手机宽度于 16:32 通过。14 组同窗的逐日净值、订单与 GitHub 原件一致，已发布结果可按 16:20:14 的研究原件公开时点复查。登记后 15:55 复核的公告目录和 15:56 同源非空对照均随版本封存。[候选窗口及回执](reports/2026-12-12-pilot-pairs-workbench/README.md) · [公告与正对照](reports/2026-12-12-pilot-post-register-notices/README.md)

30 日计数为 1/30、五日复盘 0/6，下一项是核原 17:45 双盘回执，以及下一真实交易日的收盘与跨日登记。四个候选的七个新增到期窗口有两个净年化达到 4%。可读新的 28 条账户路径时长、十个股票持仓情景和水电与四大行研究，继续按未见数据与原费用进行对照。[持有期与持续时间](reports/2026-12-12-pilot-pairs-workbench/DURATION.md) · [水电和银行研究](reports/2026-12-12-research-scope-expansion/HYDRO_BANK_RESEARCH.md)

以下为此前一轮的暂停与恢复记录。15:27 归档实际补五项，15:36 随两期国债补一项中报依赖，两次均已核实。继续等原 17:45 双盘任务真实封存，再独立核对该次清单。30 天仍自 12 月 11 日累计 1/30，第一期按真实收盘和登记推进。 [定时归档前的隔离复验](reports/2026-12-12-v9-archive-closure/README.md) · [扩展研究](reports/2026-12-12-research-scope-expansion/README.md)

08:44 额度达到 80%，按约定暂停。恢复时先处理 v9 自动归档漏掉的启用标记与两份依赖，再验证实际恢复闭环。隔离专项补丁和原实测已封存。[续接证据](reports/2026-12-12-v9-archive-checkpoint/README.md)

12 月 11 日 v9 和原工作台已正式验收。后续先核扩容原定时器下一实际交易日，积满五个已捕获日后封存首期复盘；2027 年排期继续等沪深两所正式休市原件。08:25 独立前瞻补采单独留证，正式公开批次等原 22:20 导出。 [v9 发布和独立核对](reports/2026-12-12-etf-v9-scheduled-release/README.md)

以同次实际登记封存的 v9 运行包和公告验证运行标记。生产 HTTP 与原前瞻对账后追加公开登记，再启用新版工作台并验收桌面、手机和 Agent。[真实 v9 运行包及比较](reports/2026-12-12-etf-v9-scheduled-release/README.md)

首日实际双回执已封存。已按封存截止从 GitHub 恢复 88 份原件及 6 份基线，三宽生产界面和 Agent 已核对。接下来以同一次登记接续四只原 ETF 的公告、准入和 v9 独立验收。五日复盘等实际交易日回执到齐。[首日实际回执](reports/2026-12-12-expansion-first-paired-receipt/README.md)

08:05 的两所日历巡检已封存，下一次按原排程 21:35。两所都发布并核验正式公告后，才补齐 2027 年待排的 15 个交易日。[08:05 实际巡检及两所原件](reports/2026-12-12-calendar-watch-0805/README.md)

08:15 实际双回执归档后，在可信 Git 恢复副本用 `--verify-package --git-commit --require-pair` 独立复核。普通复现可显示原单阶段证据，严格复验必须确认两个同次定时阶段。未封存中断的主请求或最终补采有独立完成凭证时，在原截止内随包恢复。[首日复验和中断证据](reports/2026-12-12-expansion-pair-fragment-recovery/README.md)

08:15 定时登记及后续公告正文复验通过后，从已封存 v8 统计逐项对照 v9 的 22 个新增窗口和两组未满期停牌对照。运行包清单 SHA256 同时核对准入、线上 options、读回回执与公开登记。次晨是项目核验时点；159920 基金份额合同为 T 日交收，公开实际清算份额继续待证。[v9 绑定与回放](reports/2026-12-12-etf-v9-runtime-binding/README.md) · [份额时点原件](reports/2026-12-12-159920-csdc-share-settlement-boundary/README.md)

首批四只的底层证券流通限制可在工作台基金持仓页核对。Agent 查 `holdings-restrictions`，可按带时区的 `observedAt` 重现证据时点。限制表只给受限金额，实际受限股数仍为空。研究期的 ETF 二级成交和精确可成交量沿用对应证据。[季报原件与复算](reports/2026-12-12-expansion-pilot-underlying-liquidity/README.md)

工作台「候选回测准入」有首批四只的「首批候选的盘口与执行证据」。Agent 同样可查 `pilot-execution` 并传入带时区的 `observedAt`。补证时需按指定交易时段、订单时间、队列和数量核对。晚到的官方做市公告另存真实收报时点。[接口与首批证据](docs/ETF_EXPANSION_RESEARCH.md)

首期五日复盘必须按其封存截止重算包成员、前序日期与尝试数。新封存使用第三版的研究可见时点，保留截止内的原始终态与坏清单供诊断。实际首日的 Git 恢复已通过，等待 08:15 实际登记并完成五个真实交易日后再封首期。[恢复实测](reports/2026-12-12-first-review-portable-check/README.md)

08:15 到时可展开工作台「Ubuntu 当前采集进程」，用同一 InvocationID 对照定时触发、启动、退出和实际封存。旧回执照常按数据时点读回，双终态和损坏清单继续阻断。[接入与复验](reports/2026-12-12-expansion-runtime-integrity/README.md)

08:15 的实际登记结束后，用同一回执准备 v9 及正式公告复核。公告采集异常会封存 `failure.json` 与原响应，按 `--verify` 可验其哈希与登记。运行包另复放 22 个到期窗口，保存逐日收盘点计数；缺档继续阻断。[打包复核](reports/2026-12-12-etf-v9-runtime-preflight/README.md) · [失败归档](reports/2026-12-12-etf-v9-notice-refresh/README.md)

上证红利的成分与行业接口不能补足 9 月末逐只指数权重。首批四只做市公告与其他时点的报价样本分别留证，下次仅用实际同期覆盖完整的盘中证据更新准入。[上证红利原件](reports/2026-12-12-sse-dividend-index-interface-control/README.md) · [报价和范围](reports/2026-12-12-expansion-pilot-execution-controls/README.md)

工作台「组合穿透」及 Agent `holdings-direct-ah` 已接入四组中报同发行人持仓。研究此范围时按同日直接披露和身份原件对账。九月全量及跨市场间接敞口仍待相应证据。[同发行人持仓与验收](reports/2026-12-12-ah-direct-workbench/README.md)

v9 同起点比较发布前，用归档的 22 个真实 v8 到期窗口核对工作台与 Agent 的最大回撤、峰谷和恢复字段。12 月 11 日正式结果依照真实回执生成。持仓继续按报告期和分母复核，标普 AMD 只保存一位小数及十月排序，159920 公开规模保留与最终清算分开的证据。[回撤复算](reports/2026-12-12-v8-maturity-drawdowns/README.md) · [标普发行人](reports/2026-12-12-spx-issuer-weight-controls/README.md) · [恒生结算及登记](reports/2026-12-12-szse-159920-settlement-source-controls/README.md)

首个跨日登记到齐后，将双回执包放入可信 Git 基线恢复，先按自身原截止复算，再做 v9 服务已就绪、公开登记待完成的中间验收。使用首日报告内的前瞻基线，核对原 18 户和独立观察。[首日恢复及验收](reports/2026-12-12-etf-first-day-portable-recheck/README.md) · [美股原行业口径](reports/2026-12-12-us-etf-sector-coverage-change/README.md)

真实登记完成后，沿用隔离打包和运行标记工具。工作台先保持 v8；收到正式 v9 回包并追加读回登记后，再启用 v9 构建。159920 已有 12 月 11 日的逐份公开规模报表，实际最终清算份额仍待当日原件。[运行接入与验收](reports/2026-12-12-etf-v9-runtime-preflight/README.md) · [深交所份额](reports/2026-12-12-159920-share-units/README.md)

登记后的公告刷新与候选绑定通过后，以同一候选重新生成默认报告，运行 v9 对照入口核对七模型、四基准的两个持有期。结果和实际证据一同封存后再进行正式发布。[同起点复算和命令](reports/2026-12-12-etf-v9-isolated-change/README.md)

12 月 11 日 v9 候选的六份目录和四份公告在 03:25 复查一致。正式 08:15 登记完成后，须再次取得目录及正文，从同一实际登记回执复算并绑定候选。任何新增、撤下、正文修订或取证失败均留证待审。[命令与原回执](reports/2026-12-12-etf-v9-notice-refresh/README.md)

以后交易日的补价和正文复核按实际收报入分日登记，工作台、Agent 与五日复盘共同用原截止重算。周报首次封存后，用相同的已读回 Git 基线叠加发布包，核对运行原件、基线文件和原截止。12 月 11 日首个跨日登记仍按北京时间 08:15 实际回执验收。[逐日登记与复算](reports/2026-12-12-etf-daily-evidence/README.md) · [五日运行验收](reports/2026-12-11-expansion-review-publication/README.md)

08:15 实际登记封存后，先用候选工具与计算验收确认四只 ETF 的准入，再以同一封存候选生成隔离默认报告。随后用工作台脚本验证登记和独立发布两个阶段，并准备不可覆盖的候选登记。v8 四份报告已复算一致，生产三宽与 Agent 的登记前状态已对账。[默认报告与命令](reports/2026-12-12-etf-v9-isolated-defaults/README.md) · [工作台验收](reports/2026-12-12-expansion-first-pair-browser-preflight/README.md) · [回证与登记](reports/2026-12-12-etf-release-registry-preflight/README.md)

工作台和 Agent 已上线 2,608 对共同窗口的回撤恢复，生产与三宽验收完毕。同批修复了季报并发冷启动的重复校验，隔离四并发同样结果耗时由 67.91 秒降到 4.70 秒。[恢复验收](reports/2026-12-12-recovery-workbench/README.md) · [冷启动复核](reports/2026-12-12-expansion-cold-start/README.md)

正式 v9 前的隔离计算已准备好。已发布 v8 的标普拦单、国债分红、账户净值和逐步回放均与生产对齐，12 月 11 日候选继续等待真实登记。[计算验收](reports/2026-12-12-etf-v9-isolated-calculation/README.md)

自定义配比下的 03088 穿透已上线和复验，原生产回滚和成功回执均已归档。市场与行业敞口可查该转投的十家公司、行业与剩余未分配部分。[实测记录](reports/2026-12-12-custom-03088-lookthrough/README.md)

真实 08:15 登记后，先用现有工具封存候选，再由隔离预登记入口复核日期、回执摘要、价格和量额。当前已实测返回等待登记，生产 v9 待实际准入和 GitHub 读回。[预登记入口与验收](reports/2026-12-12-expansion-register-readiness/README.md)

12 月 11 日四只 ETF 原始输入已在隔离端逐字节复核，北京时间 02:19–02:20 的六个官方目录与前一晚一致。正式登记留待 08:15，候选回放与生产版次的验证依赖分开。[登记前准备与接入检查](reports/2026-12-12-expansion-register-readiness/README.md)

前瞻里程碑 Agent 已与 GitHub 恢复端对齐时钟来源。25 份历史回执和 75 个核验时点复验通过，实际生产重新读回 53 个关联 HTTP 响应及 15 个定时器。[发布与回归](reports/2026-12-12-forward-clock-runtime/README.md)

工作台与 Agent 已上线 03088 九月前十、行业和组合贡献，原六月全量另保留。GitHub 读回、隔离恢复和桌面手机均通过。[工作台验收](reports/2026-12-12-hk-03088-september-workbench/README.md)

华夏香港 03088 的 9 月末事实表已复核前十大持股和行业，前十合计 73.01%，对应既定组合的间接敞口 0.070981%。与 513180 同日直接持股前十按公司逐项配对。完整持仓继续待原件。[9 月事实表及复算](reports/2026-12-12-hk-03088-september-top10/README.md)

工作台「ETF 持仓穿透 → 组合穿透」已上线 03088 中报逐券明细，Agent 使用 `holdings-nested-hk`，逐证券可核对直接持仓和经 03088 转投的贡献。9 月末仍待同日全量持仓。[线上验证](reports/2026-12-12-hk-03088-nested-workbench/README.md)

513180 转投的 03088 已取得港交所 2026 年 6 月末投资组合原件。复算可按证券合并 513180 的直接及转投贡献，并区分 6 月已核与 9 月逐券待核的时点。[03088 中报穿透](reports/2026-12-12-hk-03088-interim-lookthrough/README.md)

Ubuntu 收盘采集已上线新版备用窗口，已从生产原件复算 12 月 11 日 17:30 的正式回执。接续先核对 08:15 实际登记，再以新版首次 17:30 的回执检查追加查询命中及失败。正式计数使用当批实收。[收盘备用窗口与上线](reports/2026-12-12-expansion-close-fallback/README.md)

已从证监会公开披露复核 511130 三份 XBRL 报告。三个报告期的基准收益与正式报告一致，走势图是图片，实际日频精度仍待正式 950175 序列。仅用收盘字段的诊断范围和综合涨跌字段的假设范围各自保留。[官方公开实例](reports/2026-12-12-950175-official-source-followup/README.md) · [综合舍入约束](reports/2026-12-12-950175-rounding-consistency/README.md)

纳指 513100 的目标日新增腾讯量额和东财分段接口核对，精确成交额仍待正式全日原件。30 年国债 511130 的舍入核验明确了可能范围，高精度 950175 原件仍待取得。08:05 与 08:15 继续按各自实际定时回执核验。[量额续查](reports/2026-12-12-513100-turnover-further-check/README.md) · [舍入核验](reports/2026-12-12-950175-rounding-consistency/README.md)

标普 500 和纳指 100 的中报直接权益已在工作台「组合穿透」与 Agent 接入。同日可以切换完整披露的 88 只共同证券与前列披露的 9 只，查看已核实的 Alphabet 股类关系和各自的组合贡献。间接持仓与同期独立指数权重仍未知。[工作台与证据日期](reports/2026-12-12-us-h1-direct-workbench/README.md)

工作台「组合穿透」可复查四只境内 ETF 的中报全部直接股票。Agent `holdings-direct-domestic` 与页面共用封存结果、分母和真实证据就绪时间。沪深 300 和中证 500 的组合可按证券查看两边投资类别与贡献。[工作台、时点与逐券复查](reports/2026-12-12-cn-h1-direct-workbench/README.md)

工作台「组合穿透」新增两只港股 ETF 的中报全部直持及逐券组合贡献。Agent `holdings-direct` 可按带时区时点复查，核对完成前返回待核元信息。[19 只共同证券和可用时点](reports/2026-12-12-hk-h1-direct-workbench/README.md)

已从实际 GitHub 头提交全量恢复工作台。原 18 户各 27 次估值、独立公开记录 15 批、v8 及两类候选回放均可在隔离 Ubuntu 读回。首份正式标签的旧清单继续绑定原提交，两份后续更新的前端文件已按自身版本核验。首个定时登记仍是起算前的待验环节。[完整恢复与原件](reports/2026-12-12-latest-github-workbench-recovery/README.md)

港股两份中报全披露的直持股已另存逐只组合贡献。纳指 513100 的目标日公开大宗交易无该基金记录，仍须独立取得全日精确金额。[中报直持](reports/2026-12-12-hk-h1-full-direct-equity/README.md) · [大宗补证](reports/2026-12-12-513100-block-trade-control/README.md)

候选回测准入分列历史配对 7/8、日频跟踪 7/8、两项具备 6/8、两种期限均有历史结果且有日频跟踪 5/8。30 日验收工具分列按时、逾时、失败、漏采、独立对账和终期证据；首日仍待实际登记。[准入及运行验收](reports/2026-12-12-expansion-acceptance-evidence/README.md)

先核对北京时间 12 月 12 日 08:15 的正式扩容登记。登记前已从 Git 独立恢复 12 月 11 日四只 ETF 的输入，行情与公告证据可复算。23:39 两融仍缺 12 月 11 日，23:41 六只基金公告目录无新增。实际定时回执到齐后再验证新历史版。[登记前证据](reports/2026-12-11-etf-preregister-readback/README.md)

中证500的发行商前十表不能确认 9 月 30 日，恒生和恒生科技仍缺目标日原表，指数同期覆盖保持 3/8。[中证500](reports/2026-12-11-csi500-dws-september-weights/README.md) · [恒生指数来源](reports/2026-12-11-hk-quarter-provider-audit/README.md)

真实五日复盘封存后，用 `scripts/prepare_etf_expansion_receipts.py --period` 复算并准备发布包。归档保留当期失败、重试及封存截止，现已用 12 月 11 日首个定时收盘实测 79 个 GitHub 原件的读回。第一期窗口继续等实际配对和五日回执。[工具与验收](reports/2026-12-11-expansion-review-publication/README.md)

工作台「基金持仓」新增中报与三季报对照，Agent 同读 `/api/v1/research/etf-expansion/holdings-change`。12 只基金和五组固定配比均可离线复算。单期未列的证券或重复公司保留未知。同期指数权重仍是 3/8。[跨季持仓与复算](reports/2026-12-11-etf-holdings-quarter-change/README.md)

12 月 11 日 23:16 已补齐 510300 和 511010 同日的清算份额及净值，沪市两融继续缺日。159920 晚间份额仍待次晨正式清算。先复核次晨 08:15 的扩容登记，再按真实就绪时间处理前瞻与历史准入。30 年国债跟踪继续保留未知，公开 Excel 已证实只有两位小数。[晚间取证](reports/2026-12-11-etf-late-clearing-evidence/README.md) · [30 年国债精度证据](reports/2026-12-11-950175-public-precision/README.md)

八只新增候选中，七只已复算 2026 上半年日频跟踪误差。30 年国债的公开指数点位与中报有舍入差，继续等待高精度原件。五个同期指数前十仍待合格权重原件。[跟踪复算与缺口](reports/2026-12-11-etf-tracking-supplement/README.md)

12 月 10 日和 11 日的 22:20 独立夜间批次及第二盘备份已按实际回执核验。独立观察的公开证据续到第 15 批，原 18 户读回续到 12 月 11 日。扩容首对定时证据仍等待次晨 08:15 登记。[夜间批次与复算](reports/2026-12-11-night-publication/README.md)

纳指 ETF 新增 2023-01-03 至 2025-04-03 的 544 交易日同窗配对，已验证三源价格、量额和事件。与标普股债各形成 303 个一年、60 个两年结果，工作台和 Agent 可切期限并回放。2025-04-07 继续阻断完整历史。[缺口前对照与复算](reports/2026-12-11-nasdaq-pre-gap/README.md)

12 月 10 日至 11 日的跨境 ETF 收盘变化已加入工作台和 Agent。两只港股 ETF 可将收盘差逐份拆成净值变动与折溢价变动，标普和纳指仍缺 12 月 11 日正式净值。[跨境价格拆分](reports/2026-12-11-cross-border-close-attribution/README.md)

八只候选的 2025 年报、2026 年中报已逐份核对基金净值和基准收益。上证红利 2025 年报披露日跟踪误差 0.059%。工作台「候选回测准入」和 Agent 可分别查询报告期披露和半年日频复算。[两期报告与复算](reports/2026-12-11-etf-tracking-disclosures/README.md)

工作台首日取证可查看计划、实际收报和原回执 ID。五日复盘封存后可核对共同窗口分母。Agent 持仓可传 `observedAt` 复查当时已取得并核验的季报，界面分别显示请求发起和实际收报。[时点及复盘规则](docs/ETF_EXPANSION_RESEARCH.md)

纳指 ETF 的缺口后连续区间已单独复核收盘、量额和公告，与标普股债对照可复算 167 个一年窗口。工作台和 Agent 可展开最低盈亏同窗回放。4 月 7 日仍阻断完整历史，30 日验收起点仍需核对实际跨日登记。[纳指与标普同窗研究](reports/2026-12-11-nasdaq-post-gap/README.md)

国债穿透证据新增 13 期 ISIN 及同季末银行间收盘估值。工作台和 Agent 可以比较逐市场代码贡献、具名仓位的加权剩余期限及银行间估值修正久期。整仓久期和未逐只披露部分保留未知。跨日登记仍须依赖北京时间次日 08:15 的实际回执。[国债穿透与利率敏感度](reports/2026-12-11-etf-government-exposure/README.md)

11 月 20 日至 12 月 10 日两版已按原规则逐窗比较。308 个新增满期窗口中，30 笔模拟开盘单被 12 月 1 日的标普临停拦截，只有一期改变是否达到年化 4%。工作台和 Agent 可打开成交请求、条件差额及逐日归因。[14 日对照与回放](reports/2026-12-11-nov20-dec10-version-change/README.md)

已接入 12 月 9 日与 10 日版的同口径到期窗口和开盘停牌诊断。22 个新增到期窗口的停牌拦单数为零，两笔标普拦单出现在前一日建立的短期账户。工作台与 Agent 可打开实际规则和条件对照。12 月 11 日新版仍须等待真实跨日登记。[到期窗口和停牌复算](reports/2026-12-11-dec10-version-change/README.md)

工作台和 Agent 新增跨境净值与折溢价查询。12 月 11 日晚核对恒生与恒生科技同估值日净值，并补上纳指 12 月 10 日正式净值以及两日港元参考汇率。盘后正式净值和 15:00 可用状态分别记录。真实跨日登记仍按次日 08:15 的回执核验。[跨境时点和原件](reports/2026-12-11-etf-cross-border-timing/README.md)

扩容整段验收已有只读命令 `scripts/verify_etf_expansion_run.py`，按同一时点核对生产与隔离恢复副本。实测 12 月 11 日首个定时收盘的 72 个响应，复算一致。已保障 Windows 导出时两份补证报告的原字节。30 日和六份复盘继续等待实际收报。[整段验收和首日恢复](reports/2026-12-11-expansion-run-acceptance/README.md)

扩容历史准入按 Git 版次保存生产读回证据。v7 的八个新增交易日已经逐日核对，按实际读回时点展示原四只 ETF 的历史准入。12 月 11 日继续等 08:15 定时登记及独立发布验收。[版本证据与接续](reports/2026-12-11-expansion-release-registry/README.md)

扩容工作台和 Agent 可查看核验日历支持的 30 日排期。当前预览 15 日，后 15 日等 2027 年双所证据，实际首日仍待定时收盘和登记匹配。[跨年排期与生产验收](reports/2026-12-11-expansion-calendar-plan/README.md) · [两所日历巡检](reports/2026-12-11-calendar-precheck-evening/README.md)

先核验 12 月 12 日 08:15 扩容定时登记。到齐后从现行源目录准备定时配对包，将新登记原件导入可信 Git 副本，运行候选工具。随后核对开盘限制、旧版历史不变及独立发布。[镜像、复盘和候选证据](reports/2026-12-11-expansion-recovery-and-review/README.md)

扩容组合穿透可在工作台及 Agent 按原配比或自定义权重复算季报披露。首日定时登记仍按 12 月 12 日 08:15 时点核对。[组合敞口与线上核验](reports/2026-12-11-etf-lookthrough-release/README.md) · [境内指数复核](reports/2026-12-11-csi-q3-three-index-source-check/README.md) · [香港指数复核](reports/2026-12-11-hk-quarter-index-direct-audit/README.md)

扩容逐日准入已能按真实时点从收报、补证与发布读取。先核对 12 月 12 日 08:15 原定时登记和首日计数，再按公告及停复牌门槛判断 12 月 11 日能否另立历史版。[逐日准入与复算](reports/2026-12-11-expansion-admission-ledger/README.md) · [行业与公司复核](reports/2026-12-11-cross-market-company-sector/README.md) · [纳指 ETF 量额证据](reports/2026-12-11-513100-official-turnover-proof/README.md)

12 月 11 日收盘跨批次三源价格已补齐 12/12，恒生科技原件来自 18:25 的搜狐同源补采。17:30 原定时回执保留 7/12。四 ETF 独立新历史版继续等待 12 月 12 日 08:15 实际登记。[收盘补证复算](reports/2026-12-11-expansion-close-complete/README.md)

工作台和 Agent 已接入 25 份最深回撤同窗回放。26 个候选或基准选择逐项复算双方前高、谷底、恢复及模拟订单。同期指数前十补至 3/8，新增两家发行方披露的标普500指数表。[最深回撤回放](reports/2026-12-11-expansion-drawdown-replays/README.md) · [标普500同期指数表](reports/2026-12-11-spx-quarter-index-weights/README.md)

12 月 11 日四只原 ETF 已对账三源价格、量额、历史锚点、境内日更及完整公告。12 月 12 日 08:15 当批实际封存后，用 `scripts/verify_dec11_replay_inputs.py --register <归档目录> --output <新报告>` 对标普与纳指的登记做正对照。只有合格的资料才用于新历史版。当前历史版仍截至 12 月 10 日。[四 ETF 对账](reports/2026-12-11-replay-input-check/README.md)

同期指数前十大已核 2/8，新增沪深300。标普 ETF 12 月 10 日同估值日净值与两日人民币市场参考汇率已入档，境内收盘时能否看到该份净值仍未知。工作台同日对照、Agent 和五日封存引用同一批证据。[沪深300](reports/2026-12-11-csi-q3-weight-evidence/README.md) · [跨境盘后取证](reports/2026-12-11-us-etf-nav-after-close/README.md) · [上线验收](reports/2026-12-11-expansion-source-release/README.md)

12 月 11 日新版登记已部署。次晨 08:15 运行时同查沪市全表、513500 和 513100 的定向登记。深市基金的独立逐日登记仍未知。首对完成才建立 30 日的实际起点，五日报告按独立日历和封存回执核对。[登记正对照与跨年日历](reports/2026-12-11-expansion-register-v2/README.md)

等登记期间已完成 12 只基金净资产覆盖、候选同窗对比及工作台更新。查询窗口一年的共同分母为七组各 226，两年为六组各 171。公式、原件和发布回执可逐项查询。[净资产覆盖](reports/2026-12-11-etf-holdings-nav-coverage/README.md) · [同窗报告](reports/2026-12-11-expansion-pair-scope/README.md) · [上线验收](reports/2026-12-11-expansion-reconciliation-release/README.md)

12 月 11 日扩容收盘的跨批次价格证据已核对至 11/12。新补中证1000和 1–3 年国债，另从原件复用五年国债和黄金。恒生科技仍缺搜狐，正式定时回执保持 7/12。每日准入待实际跨日登记和执行约束核查。[补采原件和复算](reports/2026-12-11-expansion-close-sohu-followup/README.md)

12 月 11 日 17:30 首次扩容定时收盘已封存。三源价格 7/12，量额及目录各 12/12。首日登记仍等 12 月 12 日 08:15，随后核对实际日期、逐基金停复牌与公告，补证范围按既有准入标准复核。[首个定时收盘及恢复验收](reports/2026-12-11-expansion-first-scheduled-close/README.md)

原 18 户 12 月 10 日 17:10 的正式运行已独立复算，并补齐公开指针及本次全部原件，账户合计 468 条估值。当日新增模拟成交为零。[公开同步报告](reports/2026-12-11-forward-dec10-publication/README.md)

恒生科技、30 年国债和黄金的封存证据通过本轮配对回测，工作台累计七组，纳斯达克100仍保留量额缺口。原首批版本和结果继续可查。观察期继续等 17:30 和次晨 08:15 的首次真实回执。[同起点数据、回撤与最差窗口](reports/2026-12-11-expansion-next-pairs/README.md)

五交易日复盘由原扩容调用在合格期末封存。先在 Ubuntu 核对首个 17:30 收盘和次日 08:15 登记，再查第一期真实报告。浏览器展开和 Agent 详情使用实际封存时间，同期报价不齐与正式准入另列。[运行验收口径](docs/ETF_EXPANSION_RESEARCH.md#五交易日运行复盘) · [线上验收](reports/2026-12-11-expansion-weekly-review/README.md)

12 月 11 日 17:10 的原 18 户定时通过三源，已公开正式检查点，共 27 个前瞻交易日、486 条收盘估值，当天零笔模拟成交。16:10、16:40 两轮仍按各自时点查失败原件。扩容于 17:30 独立取证。[正式发布](reports/2026-12-11-forward-after-close/README.md) · [早轮失败证据](reports/2026-12-11-forward-afternoon-retries/README.md)

12 月 10、11 日两只跨境 ETF 的上交所日终 IOPV 已核回。日线无播发秒数，回测时点、同日净值和 513100 的历史 0.40 元量额差仍按证据门槛处理。七个股票指数的 9 月 30 日期因来源携带较晚日期或缺原件继续未知。[跨境数据复核](reports/2026-12-11-expansion-cross-border-followup/README.md) · [指数成分跟进](reports/2026-12-11-etf-index-followup/README.md)

12 只 ETF 的持仓和组合穿透、候选历史同窗回测、运行台账已接入工作台及 Agent。「候选回测准入」可逐只查看 4 只原基准、7 只获准历史对照和 1 只受阻基金。短国债 511160 没有到期的两年窗口。纳指 513100 的 2025 年 4 月 7 日官方分钟补查为空，继续等待可精确核对全日量额的官方原件。下一轮核实真实收盘采集与次日登记是否配对封存，再沿 30 日证据时间表推进。[逐只核验](reports/2026-12-11-expansion-qualification/README.md) · [纳指补查](reports/2026-12-11-513100-official-minute-readback/README.md)

当前执行[ETF 扩容与 30 个交易日验收](docs/ETF_EXPANSION_RESEARCH.md)。12 月 10 日四 ETF 历史版、12 只基金季度实际持仓及首轮指数证据已经复核。连续运行从新版扩容服务的首对真实定时回执起算，先核对 17:30 收盘、次日 08:15 登记及各候选的独立准入。[启动与试跑](reports/2026-12-11-etf-expansion-kickoff/README.md)

新版工作台已部署至 Ubuntu 原网址。四只 ETF 历史回测的最新准入版为 `verified-2026-12-10`，使用 `/api/v8`。原 12 月 9 日版、11 月 27 日版、低换手研究和前瞻 18 户仍按各自入口查询。[原上线验收](reports/2026-12-11-workbench-release/README.md) · [12 月 10 日准入与复算](reports/2026-12-11-dec10-replay/README.md)

低换手研究的扩样、六组重算、逐日成本归因、工作台和 Agent 查询见[结题报告与复算入口](reports/2026-12-10-low-turnover/README.md)。本轮固定九组，无新增阈值。继续该研究时，应先确认正式准入的新样本可用时点。

入场与持有项目的[目标与验收](docs/ENTRY_HOLD_RESEARCH.md)及九组模型[回测](reports/2026-12-10-entry-hold/README.md)已单独记录。

工作台「政策与市场研究」的 GitHub 公开证据区已显示读回范围与文件数，同一时点的 Agent 返回同样字段。当前第 13 批正式登记显示 42 个目录类文件，回到 12 月 9 日 00:00 可查第 12 批的 39 个文件。[页面与接口验收](reports/2026-12-10-workbench-readback-scope/README.md)

工作台同步现已复核完整 GitHub 读回的文件清单摘要。Ubuntu 隔离演练中，错误摘要在安装前被阻断，真实回执能从第 12 批接续到第 13 批。下次正式发布使用同一校验入口。[同步验收](reports/2026-12-10-workbench-publication-guard/README.md)

GitHub 结题取证会区分目录级读回和包含原件的完整读回。第 13 批已重新从原提交核验 2,615 个文件，并保存文件清单摘要及真实复核时点。历史 42 文件的登记继续按原时点查询。[完整读回验收](reports/2026-12-10-public-readback-inventory/README.md)

结题报告现已绑定 12 个月采集分母和逐日台账。只核查结题周年以前的应采日，并与样本台账逐日核对状态、首份合格归档和就绪时间。第 13 批的 8 个现有应采日已对账。[全年覆盖验收](reports/2026-12-10-annual-collection-coverage/README.md)

中期复盘现在从独立研究起点逐日核验至半年截止，并与封存采集汇总对账。第 13 批按这一范围实测 8 个应采日、7 日合格，12 月 9 日仍为部分归档。首 20 日的启动验收继续提供原入口。[整段采集复算](reports/2026-12-10-midterm-collection-coverage/README.md)

公开复算已按交易日历追查每个到期的非重叠收益对照窗口，核对缺预测、缺标签和费档会计异常。第 13 批四组的这类窗口均为零，正式样本外和原 18 户继续按各自时间表积累。[收益对照覆盖验收](reports/2026-12-10-economic-coverage-audit/README.md)

公开复算现已独立核对评估状态和成绩字段。第 13 批的四组仍处于观察期，各有 0 个配对，均未出分。12 月 10 日继续跟随原定两融补采与第五个五日标签回执。[原证据与门槛复算](reports/2026-12-10-assessment-outcome-gates/README.md)

18 户当前摘要已与 12 月 9 日的原发布逐户核对。结题复算会独立验证收益、回撤恢复、费用和同费档对照，并拦截未到期年化结果。三个周年仍在积累。[前瞻进度与验收](reports/2026-12-10-forward-progress-audit/README.md)

首折的四个训练候选已对上原盘前特征、独立五日会计与 Agent 同时点进度。政策和全量组均保留原决策缺证。12 月 4、7、8、9 日入场窗口仍等待各自的末日收盘与标签回执。[逐行对账](reports/2026-12-10-first-fold-candidate-evidence/README.md)

夜间验证可从原 systemd 备份日志定位实际快照，并与已读回 GitHub 的夜间批次比对。第 13 批 106 份回执对上，未发现就绪却漏导出的回执。后续按各批实际备份和读回回执接续。[复算入口](reports/2026-12-10-night-backup-reconciliation/README.md)

夜间严格验收已绑定封存前对账引用的批次哈希、真实截止和当时可见的盘前与开盘原件。第五窗现有 4/5 个合格收盘，末日仍按 12 月 10 日收盘准入与 20:15 标签回执核对。[对照及故障验收](reports/2026-12-10-preseal-public-prefix/README.md)

工作台首屏已上线三项数据日期。18 户估值截至 12 月 9 日，四 ETF 回测行情截至 11 月 27 日，独立研究最近合格资料是 12 月 8 日。各项独立读取，12 月 9 日采集保留未合格状态。[工作台和 Agent 对账](reports/2026-12-10-workbench-data-status/README.md)

12 月 10 日财政部独立补查已完成跨盘恢复。台账用实际就绪时点重放两批收报，正文为第 117 号令同一版本。正式 V1 仍用原注册来源，12 月 9 日沪市两融等待既有 08:25、08:34 回执。[独立版本台账](reports/2026-12-10-mof-policy-version-timeline/README.md)

GitHub 原字节的冻结历史复算和工作台构建对照已完成。第 13 批公开证据按原时点复算，原 18 户检查点截至 12 月 9 日。前瞻预测集成测试已补齐封存字段。[全量回归与复算](reports/2026-12-10-full-regression/README.md)

样本外逐日台账新增按季度核对已配对、封存预测待核标签和已知未来窗口。第 13 批正式配对仍为零，2027 年日历缺证时配对上限留空。[门槛及复算](reports/2026-12-10-pair-capacity/README.md)

新版工作台已用从 GitHub 导出的项目原字节单独恢复。已对账第 12 至第 13 批读回边界、第四窗标签、连续采集及原 18 户。三件已演进文件回查原 Git 历史后补齐版本登记。[独立恢复和验收](reports/2026-12-10-github-workbench-recovery/README.md)

工作台和同一时点的 Agent 已上线实际决定归档状态。第 13 批验收显示 8 日实际决定时已齐、1 日决定待核验。[桌面、手机和线上读回](reports/2026-12-10-collection-cutoff-workbench/README.md)

公开评估与结题已核验每折训练封存，包括样本不足未生成预测的档案，并对照交易日历复算纳入和排除。当前三折均未到截止，首折量价、ETF 和两融各已有 4 个到期候选。[训练证据与隔离验收](reports/2026-12-10-training-cohort-audit/README.md)

新增按任意日期复核 08:25 首采、08:34 补采及实际盘前决定的工具。已从第 13 批逐次复核 24 次真实调用，12 月 10 日用原日志接续验收。[命令和实际验收](reports/2026-12-10-morning-retry-gate/README.md)

12 月 10 日 02:35 两融复查补做精确日期及前日对照。12 月 9 日仍缺同日数据，12 月 8 日正对照正常，继续以 08:25、08:34 实际回执核验。[官方原件](reports/2026-12-10-margin-date-controls/README.md)

连续性复算及中期报告增加实际盘前决定和 08:55 两个时点的完整归档对账。第 13 批已过截止的 8 日均赶上实际决定，12 月 9 日窗口继续随原排程核对。[逐日证据与 Agent 对照](reports/2026-12-10-collection-actual-cutoff/README.md)

原 18 户周年核验增加成交笔数、分项费用和最大回撤恢复时点。12 月 9 日的 450 条估值已复算，隔离验收用 12 月 3 日正式发布检查周年截断。实际 6、12、24 个月均在积累。[账户回执与验收](reports/2026-12-10-forward-anniversary-accounting/README.md)

中期和结题已接入政策事件原文对账。第 13 批公开证据中唯一正式审核事件早于独立研究起点，观察期间新增的已审核事件和政策组配对事件均为零。[官方原文、评估和 Agent 核对](reports/2026-12-10-policy-event-accounting/README.md)

正式五日标签发布验收要求封存前对账的取证截止严格早于标签计算截止。输入版本变化、账目差异和时间不符均保留具体原因并阻断验收。第五窗待 12 月 10 日收盘取证和原定标签任务后按此复核。

中期及结题复算已对账样本外分母，分别列出明确跨季度日期、日历待核尾部和可评估窗口。第 13 批的四个训练候选与逐日回执相符，另四个窗口待到期。[同一截止的样本核验](reports/2026-12-10-fold-sample-accounting/README.md)

后续 Windows GitHub 读回用 `--clock-host ubuntu-server` 取得已同步的 UTC。账户和独立整链已用真实 Git 对象只读复验，原回执继续按原时点保留。[两类复核与时间证据](reports/2026-12-10-readback-clock-reference/README.md)

发布接续新增 Ubuntu 与 GitHub 的三阶段只读对账。可定位封存待发布、原件已有但读回未登记或回执尚未同步。当前 13 个独立批次及 23 次正式账户发布均已核对。[实际 Git 历史复验](reports/2026-12-10-publication-progress-audit/README.md)

两端墙钟往返复核约差 42 秒。Ubuntu 定时记录、Windows 的 Git 核验记录仍按各自原时点保存，跨主机发布用时等待同一时钟基准核验。[时钟读数](reports/2026-12-10-publication-progress-audit/clock-comparison.json)

公开归档已能逐次复演锚点证据对五个分组的实际影响。12 月 9 日晚的部分归档只让量价基线可用，12 月 10 日正式结果继续按早间回执核对。[分组时点和原证据](reports/2026-12-10-variant-readiness/README.md)

原 18 户 23 份正式发布已全部登记 GitHub 读回。新增 20 份按实际读回时点补录，23 份回执及 944 个来源文件隔离恢复通过。后续正式发布继续逐日登记。[历史补登与 Ubuntu 对账](reports/2026-12-10-forward-account-readback-backfill/README.md)

GitHub 读回已覆盖公开批次声明的全部证据文件，第 13 批实测核验 2,615 件。目录被新批次替换时保留前版原字节，已登记旧时点仍可复算。[完整读回与失败样例](reports/2026-12-10-verified-public-evidence-blobs/README.md)

工作台首页先展示独立研究的起点、样本外首折、半年和一年时间表，并分组显示配对日、季度与政策事件门槛。Agent 链接保留页面原查询时点，原 18 户单列。[桌面、手机和上线验收](reports/2026-12-10-research-milestones-workbench/README.md)

结题历史查询已按评估截止及 GitHub 读回时点筛选原 18 户，并锁定账本发布操作。月结和中期可按同一 GitHub 公开时点接口复算，冻结评估口径保留。[实际时点边界](reports/2026-12-10-closeout-cross-ledger-readback/README.md)

盘前回执按实际决策截止复核收报与依赖就绪时间。8 次历史正式决策、83 项有值输入和 5 项未知均按原证据复算，两种晚 1 微秒的隔离样例均被拒绝。[时钟边界与复算](reports/2026-12-10-decision-evidence-cutoff-guard/README.md)

五日标签已用正式归档做晚到价格、分红及双冲突演练。旧标签和训练向量按原截止复算一致，标签就绪前后训练门槛按微秒验收。[修订与冻结证据](reports/2026-12-10-label-correction-boundaries/README.md)

工作台的 18 户复盘与 Agent 已共用 GitHub 读回状态，分别显示 Ubuntu 就绪与远端核验时刻。后续账户发布完成后继续登记独立回执并读取同源页面。[界面及原时点验收](reports/2026-12-10-forward-readback-workbench/README.md)

原 18 户增加正式发布后的 GitHub 读回登记命令。12 月 9 日、12 月 8 日及 11 月 24 日检查点已有绑定操作的标准回执，实际读回时点和隔离恢复均通过。[登记方式及验收](reports/2026-12-10-forward-readback-registration/README.md)

原 18 户已核对 23 次带指针的正式发布，记录 11 月 24–26 日补发时点并完成 143 个绑定文件的单独 GitHub 读回。账户截至 12 月 9 日，每户 25 次估值。继续按原周年和定时取证接续。[账户发布与读回复算](reports/2026-12-10-forward-publication-anchors/README.md)

结题复算已能按 GitHub 实际读回时点选取证据。第 13 批读回前后首折可核候选由 3 增至 4，旧三项原输入及标签复算一致。12 月 10 日 00:07 复查 9 日两融仍缺，接续核对 08:25 与 08:34 回执。[公开时钟与跨日回执](reports/2026-12-10-closeout-public-readback/README.md)

工作台和 Agent 的逐日台账已显示两只 ETF 和沪市两融实际引用的归档及收报时间。8 日 24 项来源与原证据对上，首次合格归档与决策引用分别核对。[界面和线上验收](reports/2026-12-10-anchor-input-provenance/README.md)

周末三次补采已核对首次就绪与周一实际引用版本。公告目录顺序和行号差异不增加事件或样本，两个周末四日均未进入训练或评估台账。[逐版本复算](reports/2026-12-09-weekend-capture-dedup/README.md)

沪市两融 8 次盘前输入的原始响应和证据时钟已对账。两次周六首次齐备，实际引用周一补采。后续继续在原截止下核对 12 月 9 日两融及 12 月 10 日盘前回执。[逐日核验和复算入口](reports/2026-12-09-margin-input-chronology/README.md)

12 月 9 日夜间已为四个持有中窗口保存前段原件、订单和权益。最早的 12 月 4 日窗口已核四个收盘，待 12 月 10 日末日行情及正式标签，随后可用比较工具核对前段修订。23:29 两融复查与 22:40 原件相同，次晨照原排程补采。[已持有部分和复算入口](reports/2026-12-09-holding-window-prefix/README.md)

12 月 9 日 23:25 完成隔离恢复演练。17:45 整库镜像与主盘的 26,178 个文件一致，22:20 独立备份恢复第 13 批及四份标签，叠加 GitHub 发布文件后可读取 18 户检查点与逐日样本台账。原定任务继续运行。[完整恢复及接口证据](reports/2026-12-09-workbench-isolated-recovery/README.md)

工作台前瞻覆盖的日详情新增逐日样本台账，Agent 同时点查询可串起当日采集、盘前前一交易日、五日标签、预测和评估资格。第 13 批恢复、线上 API 及桌面和手机验收均通过。[使用方式与归档复算](reports/2026-12-09-sample-ledger-workbench/README.md)

第 13 批的四个正式五日窗口已完成三档费用的逐日归因，60 个差额与共享接口一致。去重覆盖 8 个交易日，样本外配对仍为零。12 月 2 日和 3 日基准费的国债买单卡在日内价格上限，持仓差异与佣金滑点分项可查。[费用、订单和重叠日](reports/2026-12-09-label-overlap-and-costs/README.md)

证监会治理行动进展与两份征求意见已接入工作台和 Agent 的政策覆盖审计。原文、实收、登记和反馈截止分别可查。正式独立事件仍为 1，12 月 9 日封存计数仍为零。[同源接口与桌面手机验收](reports/2026-12-09-csrc-review-workbench/README.md)

12 月 9 日 22:40 已在独立诊断中取得两只 ETF 同日清算份额，并对上已核验净值；沪市同日两融继续缺证。12 月 10 日 08:25、08:34 两个定时采集仍按原规则核对。[晚到披露与实际就绪时间](reports/2026-12-09-2240-cleared-shares/README.md)

从 GitHub 第 13 批复算 8 日盘前决策的 83 项输入，另有 5 个政策值按原缺口保留未知。12 月 7–9 日在冻结范围内政策覆盖齐备，计数均为零。工作台和 Agent 共用接口已逐日核对回执与可用组，并核验 12 月 4 日和 9 日归档时点。[逐项时钟与共享接口复验](reports/2026-12-09-original-cutoff-input-audit/README.md)

已逐日核验 11 月 28 日至 12 月 9 日的 24 次盘前采集服务。12 次 08:25 都取得目标日合格归档，去重为 8 个交易日。12 次 08:34 均真实运行并按已有合格归档跳过。12 月 9 日收盘数据仍待 12 月 10 日按原时点补采。[运行日志与公开证据复算](reports/2026-12-09-observation-retry-continuity/README.md)

07:45 模型检查和 08:53 预测的 20 次真实调用已核对。8 个交易日的合格盘前决策都在预测服务启动前封存，原定任务全部处于训练积累。两天休市按交易日历跳过预测。首折量价、ETF 和两融各 4/40，政策与组合各 0/40。[实际调用与按时点复算](reports/2026-12-09-scheduled-model-forecast/README.md)

12 月 9 日 22:20 按原定排程封存第 13 批公开证据，9 份新增回执与此前核验一致。第二盘恢复逐文件对上公开重建，GitHub、工作台和 Agent 已读回。22:00 补查核到 511010 同日单位净值 141.739 元，两只 ETF 的清算份额和沪市同日两融继续按次晨 08:55 截止核对。[批次、恢复与披露缺口](reports/2026-12-09-night-publication/README.md)

上一阶段按用户要求以 20 轮为上限，复验和 GitHub 读回后暂停 Codex 长期目标。[逐轮清单与水位](reports/2026-12-09-20-round-checkpoint/README.md)

12 月 9 日目标恢复后先复核 Ubuntu 定时回执。日间工作台改版继续使用原版接口与证据。收盘后按同一发布流程核对 18 户更新、20:15 标签和 22:20 导出，并以实际归档时间作为复算边界。[工作台改版](docs/WORKBENCH_PLAN.md#2026-12-09-操作界面调整)

12 月 9 日 20:15 第四个五日标签已正式封存，36 条权益标记与封存前复算一致。工作台与 Agent 在实际就绪时显示第 4 个到期结果，量价、ETF 与两融首折可用日各增至 4。[正式标签及恢复](reports/2026-12-09-fourth-formal-label/README.md)

12 月 9 日 20:45 例行评估已核验。第四窗属于初期训练，四组样本外配对仍为 0，配对日期、覆盖折和独立事件门槛继续累计。[评估前后时点复算](reports/2026-12-09-assessment-progress/README.md)

12 月 9 日 21:05 月度检查已核验。12 月预览合格取证 6/7 日、合格决策 7 日、五日标签 3 份。12 月 8 日缺口已次晨按时补齐，12 月 9 日缺口继续按下一交易日 08:55 截止核对。[月内覆盖与按日缺口](reports/2026-12-09-monthly-progress/README.md)

12 月 9 日 21:35 跨年日历巡检已核验。24 次原定调用都与归档对上，其中 19 次继承的计时器时间与实际时段有差异。两所本轮未检出 2027 年正式通知。四个跨年五日窗口和 12 月月报封存日继续等待正式日历。[日历巡检和时钟](reports/2026-12-09-calendar-poll-continuity/README.md)

12 月 9 日 19:40 原定独立采集已部分归档，华泰柏瑞当日 510300 净值 4.0716 元为新增。该时点缺两只 ETF 的清算份额、511010 当日净值和沪市两融。当天完整的独立取证按次晨原排程补采。[正式回执、双盘恢复与逐源对照](reports/2026-12-09-1940-independent-observation/README.md)

12 月 9 日 17:10 原定采集通过。18 户已推进至 25 次估值，共 450 条。第四个五日窗口用该次收盘完成封存前复算，随后已对上 20:15 的正式标签。[收盘与账户](reports/2026-12-09-forward-publication/README.md) · [第四窗对账](reports/2026-12-09-forward-publication/preseal.json)

前三份五日正式标签的逐日归因已用 12 月 8 日夜间批次复算。后续窗口公开后沿用 `--label-accounting YYYY-MM-DD --label-pnl` 按入场日查询。[核算方法与现有结果](reports/2026-12-09-sealed-label-pnl/README.md)

12 月 9 日 18:10 定时沪市广度已通过，18:35 原定任务复用同一快照。两次回执均按实际时点验收，工作台和 Agent 同源状态一致。正式行情已经公开，可断网复算 2,316 只可比股票及同日成交额。次日对照按下一交易日行情准入接续。[两次回执与离线对账](reports/2026-12-09-breadth-closing-reconciliation/README.md)

12 月 9 日 16:10 与 16:40 两轮均因搜狐缺当日行阻断，实际执行六次，原始回执已复验。[首轮](reports/2026-12-09-first-close-attempts/README.md) · [第二轮与 16:30 诊断](reports/2026-12-09-second-close-attempts/README.md)

12 月 9 日 17:00 沿用原行情 URL 复查，搜狐首次在这组诊断中返回两只 ETF 当日行情，开高低收与上交所前一轮证据逐字段一致。正式账户接续仍以定时三源采集准入为准。[17:00 诊断原件](data/snapshots/2026-12-09-sohu-availability-170000/result.json)

12 月 9 日的早间补采、盘前输入与开盘回执已在 Ubuntu 从原件复验，并随当日 22:20 正式夜间批次复算。[早间复验记录](reports/2026-12-09-morning-evidence-replay/README.md)

12 月 9 日 18:37–18:38 隔离复查已取得上交所当日成交额。两融汇总、明细和下载表，以及两只 ETF 的当日清算份额和净值仍缺。19:40 正式归档后可按相同字段复核首个合格时点。[逐源原件和复算](reports/2026-12-09-pre-evening-disclosure/README.md)

17:32 取得的 12 月 8 日上海两融下载表已对账至 2,020 只证券。接续时按晚间批次恢复 08:25 补采和 08:52 决策，并可重跑对应的融资买入占比与两只 ETF 估算净申购。[逐券与盘前输入复核](reports/2026-12-09-margin-dec08-crosscheck/README.md)

12 月 9 日盘前政策值已用 5 个区间、14 次规定采集复核。下午补证已独立保存经济会议通稿、公司治理进展和两份征求意见稿，按各自实际收报时点登记。晚间公开后可从同一批次复算原盘前零值。[政策原时点与新增补证](reports/2026-12-09-policy-clock-audit/README.md)

12 月 9 日晚间补查已确认财政部官网与条法司目录公开第 117 号令，现有政策采集只使用已登记的两个入口。117 号正文按 18:40 实收，2027 年 1 月 1 日施行。后续可在独立版本核对财政部目录覆盖和首次发现时间，原 V1 历史按原证据复算。[来源缺口和全文审计](reports/2026-12-09-policy-source-gap-review/README.md)

工作台与 Agent 已能在同一政策队列查看第 117 号令的审计、原文与官方目录。诊断于 18:48:44.485766 起可查，正式独立事件数仍沿用原证据，归档运行按原排程接续。[线上时点与恢复清单](reports/2026-12-09-policy-source-gap-workbench/README.md)

财政部两份首页可用独立采集器重复核验。12 月 9 日 19:07 首次用该工具实采，两源命中同一第 117 号令，正文与 18:40 原件一致。后续可按实际收报比较新版本和未知，并继续按原 V1 归档核对正式输入。[原件、复算和双盘回执](reports/2026-12-09-mof-policy-shadow-collector/README.md)

从第四个五日窗口起，可在末日行情准入后用同一个工具生成封存前对账。正式夜间候选使用 `--require-preseal-match` 核对，遇到待封存、版本差异或数值差异时保留 JSON 状态与退出码。[封存前复算](reports/2026-12-09-reusable-preseal/README.md) · [夜间发布核验](reports/2026-12-09-release-preseal-gate/README.md)

12 月 7–8 日各六次已执行采集被阻断、两次重启请求未启动进程。两天均在 17:10 完成最终三源准入，赶在 20:15 前。[正式回执与日志](reports/2026-12-09-close-source-retries/README.md)

18 户风险已复算至 12 月 9 日，三段已解除的单日预警维持原记录，期末无开启的预警区间。252 日指标仍缺 228 个日收益区间。[当前复算](reports/2026-12-09-next-close-review/README.md) · [首次触发和解除](reports/2026-12-09-forward-risk-window/README.md)

12 月 8 日公开证据恢复已复验完整副本及四种失败。继续按实际批次水位恢复，失败时核对具体回执或原件。[复现与失败原因](reports/2026-12-09-public-evidence-fail-closed/README.md)

首折样本容量可从工作台「首折训练准入进度」与同源 Agent 请求查看。各组仍按冻结门槛积累样本。[上线验收](reports/2026-12-09-training-calendar-workbench/README.md)

首折已知日历可以完整安排 20 个五日窗口，含政策两组的 5 个早期起点已知缺政策输入。后续实际训练以正式日历、各组封存输入和真实标签为准。[已知样本上限](reports/2026-12-09-first-fold-known-calendar-capacity/README.md)

四期沪市广度已依实际回执对齐次日 08:52，均接上已准入的次日日线。12 月 8 日两次定时失败和当晚人工回执按原时点保留。后续试点继续按原排程积累。[双盘与公开复算](reports/2026-12-09-next-close-review/README.md)

加强后的量价审计逐日比对上交所原始收盘价，已复算 7 次盘前决策的 49 项输入。封存策略和真实决策仍沿用原口径。[复算和回执](reports/2026-12-09-baseline-price-clock/README.md)

14 个 ETF 盘前输入已从公开原件重算。原件和依赖均在各自证据截止前，计算和归档核验均在 08:55 前完成；12 月 8 日决策使用 12 月 7 日估值。[时点和输入复核](reports/2026-12-09-fund-flow-decision-clock/README.md)

独立前瞻的两次开盘取证已复算到 12 月 8 日。7 天的两只 ETF 开盘价及前收均对到账，开盘与日线按各自真实可用时点处理。[逐日归档和边界](reports/2026-12-09-opening-timeline-replay/README.md)

已用公开链重放 12 月 3 日与 8 日两次来源版本快照，旧 226 条记录和时点均一致。12 月 8 日的缺失字段依实际补收和归档时点判定。[数值与响应版本](reports/2026-12-09-source-versions-extension/README.md)

已将 18 户成交范围敏感性复算到 12 月 8 日。股债各半基准费账户相对原账本仍少 28.51 元；另外五户的差额因 511010 原仓位不同而扩大。[两版逐日对照](reports/2026-12-09-forward-range-extension/README.md)

11 月正式月报与 12 月预览已回读并逐字段复算。研究账本的三份五日结果中，12 月入场有两份，11 月 30 日入场的一份晚于 11 月月报截止。[时点与回执对账](reports/2026-12-09-monthly-label-reconciliation/README.md)

Ubuntu 14 个定时器和 16 份服务定义与 Git 对齐，运行入口与共享源码的具体版差已核对。该次审计保留了 12 月 8 日广度定时失败的原回执。[真实单元和源码对照](reports/2026-12-09-runtime-deployment-audit/README.md)

工作台活动目录可从可信 Git 检出用 `verify_project.py --live-root` 核验，已对 12 月 8 日账户检查点和真实运行目录实测。历史发布和归档恢复各使用原核验方式。[命令与实测](reports/2026-12-09-live-runtime-verification/README.md)

工作台首页可查看前瞻研究清单。资料采集与盘前输入各用自己的应到日期，五日结果区分到期核验和持有中，样本外按四组分别报配对日。[清单与验收](reports/2026-12-09-workbench-research-checklist/README.md)

12 月 8 日沪市广度可从公开包恢复三次原采集，复算 2,315 只可比股票，并核对两次定时阻断和人工通过的各自时点。[公开证据与复现](reports/2026-12-09-breadth-public-replay/README.md)

经济会议标题候选已离线复算 35 份封存目录，找到 1 个 V1 漏检链接。原封存输入继续用于正式研究，候选报告可按公开批次和真实时点复算。[候选规则与复算](reports/2026-12-09-policy-agenda-shadow-audit/README.md)

首折训练准入进度已接入工作台与 Agent。当前量价基线候选、ETF 与两融均为 3 日，政策与组合均为 0 日，各组正式训练门槛为 40 日。[首折准入进度与时点验收](reports/2026-12-09-first-fold-training-coverage/README.md)

沪市两融复核扩展至 12 月 3 日、4 日、7 日，官方 XLS 与封存 API 对齐 36,360 个逐券字段。7 次正式盘前融资买入占比均可从原时点复算，余额对账差额和 12 月 8 日缺证继续保留。[两融原件和复算](reports/2026-12-09-margin-workbook-extension/README.md)

12 月 8 日正式夜间备份已从第二盘隔离恢复，12 批原件和 97 条夜间回执均通过核验。2,637 个台账文件和 975 个归档文件与公开证据逐字节一致，最新例行评估已重放。[第二盘恢复与对账](reports/2026-12-09-dec08-second-disk-recovery/README.md)

12 月 9 日零点隔离补查已核验 12 月 8 日两只 ETF 的清算份额和净值，沪市两融仍缺当日汇总和逐券明细。原始证据已保留，正式补采排在 08:25。[收报时点与官方原件](reports/2026-12-09-0000-dec08-disclosure/README.md)

前 3 个正式五日标签已按相同本金和费用对照股债各半与纯债，18 个情景及 108 条权益标记复算一致。12 月 2 日纯债基准费窗口因买单超出日内价格范围而全程持有现金。[逐窗配置和费用核对](reports/2026-12-08-mature-label-comparison/README.md)

工作台与 Agent 的政策审核页会标出已核实的标题漏检，显示原目录归档、正文补收和审计登记时间。12 月 8 日原封存值为 0，复核记录独立可查。[原件与复算](reports/2026-12-08-policy-coverage-audit/README.md)

12 月 7–8 日政策输入已从公开归档复算，两个封存日按原口径均为 5/5 区间、事件数 0。12 月 8 日存在已证实的标题漏检，相关正文于当晚补收，保留原决策并单列真实收报时间。[政策复算与漏检证据](reports/2026-12-08-policy-coverage-audit/README.md)

12 月 8 日沪市广度因全天停牌在闭市行情中使用 `E010` 而阻断。两次原始定时归档已从第二盘恢复并独立复算，2,315 只可比股票中上涨 2,127 只。原阻断回执保留。[停牌证据与复算](reports/2026-12-08-breadth-suspension-audit/README.md)

12 月 8 日盘后统一发布已通过隔离恢复与复算。原 18 户截至 12 月 8 日，独立公开证据覆盖 12 个夜间批次；3 个五交易日标签均已复算，正式样本外成对预测仍为 0。12 月 8 日独立采集仍部分缺证。[发布与复算](reports/2026-12-08-forward-observation-publication/README.md)

首个五交易日标签已正式封存。六个配置与费用情景的 36 条权益标记与独立会计对上。股债各半基准费净收益 −0.79416%，最大回撤 1.19367%，当前样本外成对预测为 0。[正式标签与复算](reports/2026-12-04-first-formal-five-session-label/README.md)

12 月 4 日 19:40 独立定时采集取得 510300 当日单位净值 4.0814 元。两只 ETF 份额、511010 净值及当日两融仍缺。最后一个政策区间完成首次采集，截止 12 月 7 日 08:55。[正式回执及原件](reports/2026-12-04-1940-independent-observation/README.md)

已实测主盘正式证据和验收副本占用，夜间发布验收可按单次命令在第二盘隔离恢复。原 18 户候选的 264 个文件及 57 份公开归档已走通。[两盘实测及验收命令](reports/2026-12-04-verification-storage-headroom/README.md)

夜间发布验收已接入封存前对账。取得 20:15 正式标签和 22:20 导出回执后，在同一候选运行 `--label-journal` 与 `--preseal-expectation`，复核证据版次、六个情景和逐日权益。[验收和命令](reports/2026-12-04-release-preseal-accounting/README.md)

五日公开核验可逐项比对正式标签与封存前对账，并记录版本变化或数值偏差。当前公开批次还未包含正式标签。[回执比较和测试](reports/2026-12-04-preseal-comparison-tool/README.md)

12 月 4 日 18:39 人工复查已取得沪市同口径成交额。两融、两只 ETF 当日份额及净值仍待披露。10 份现有政策原文与旧版一致，另有一份首页缺链的原文直取哈希一致。[18:39 官方披露核验](reports/2026-12-04-pre-evening-official-sources/README.md)

沪市广度 18:35 复用 18:10 的同一份快照。工作台和 Agent 已分别显示首次核验与最近复核，实际回执前后一微秒验收通过。[镜像复核时点验收](reports/2026-12-04-breadth-recheck-clock/README.md)

沪市广度试点首轮定时采集与双盘恢复通过。2,315 只可比股票中上涨占比 10.02%。工作台和 Agent 在实际镜像核验后同时读取这一日结果。[首次正式广度验收](reports/2026-12-04-first-scheduled-breadth/README.md)

12 月 4 日 17:45 的双盘归档已通过同 ID 镜像和隔离恢复。恢复 22,794 个文件，504 个当日发布原件与 GitHub 完全一致，18 户账本复算到 12 月 4 日。[实际归档和恢复验收](reports/2026-12-04-scheduled-archive-restore/README.md)

首个五日窗口已用公开独立归档和末日正式行情完成封存前对账。两种配置、三档费用的 36 条权益标记均一致，另列末日两只 ETF 价格贡献。正式标签仍按 20:15 回执核验。[首窗封存前对账](reports/2026-12-04-first-label-preseal/README.md)

12 月 4 日 17:10:15 三源合格后发布 18 户检查点，396 条估值独立复算通过。首窗已核验五个收盘，待 20:15 标签和 22:20 夜间导出。[末轮核验和发布](reports/2026-12-04-forward-publication/README.md)

16:40 一轮三次采集仍因搜狐两只 ETF 缺当日行被阻断。16:21 和 16:32 两次同源日期范围对照均未取得当天行，18 户仍截至 12 月 3 日，五日窗口 4/5。[第二轮收盘与同源诊断](reports/2026-12-04-second-close-attempts/README.md)

12 月 4 日 16:10 至 16:14 的三次正式收盘采集均因搜狐两只 ETF 缺当日行情被阻断。已逐版保存失败，18 户仍截至 12 月 3 日，五日窗口 4/5。继续核对 16:40、17:10 的正式回执。[首轮原件与复算](reports/2026-12-04-first-close-attempts/README.md)

18 户的成交边界敏感性已逐日拆到两只 ETF。股债各半基准费账户相差 −28.51 元，全部来自 511010 的持仓、建仓时机与佣金差。Agent 可用原复算脚本加 `--attribution` 读取。[逐日对账](reports/2026-12-04-forward-range-attribution/README.md)

已从 GitHub 干净副本复算 5 次盘前决定、10 份开盘回执和 18 户 378 条估值。查实 Windows 两份 Vue 源文件的换行会改变构建字节，统一 LF 后两端 22 个产物一致。[干净副本与上线验收](reports/2026-12-04-cross-host-release-replay/README.md)

五日窗口首末边界可从公开归档逐段独立核对。2026 年已知训练日历含 20 个完整日历窗口，12 月 28–31 日待跨年证据。15:23 的沪深查询仍在等待 2027 年公告。两份运行副本已通过历史公告不同标题的回放。[边界与双源验收](reports/2026-12-04-calendar-window-boundaries/README.md)

15:11 收盘后复核两只 ETF 的上交所目录和最新正文。510300 是底层持仓获配，511010 是增加一级申赎代理，均无本次账户记账调整。巨潮覆盖缺口和发行方跳转原样留证，行情继续等 16:10 正式回执。[公告原件与核验](reports/2026-12-04-after-close-notice-audit/README.md)

首窗可在看板和 Agent 逐日核对行情和分红版本。前收与前四个持有日一致，末日继续按 16:00 行情准入和 20:15 标签实际封存核验。[版本与时点验收](reports/2026-12-04-label-input-versions/README.md)

工作台和 Agent 已共用逐日来源首次就绪及实际盘前准入。晚间对照固化首 5 次，后续日期按新回执更新逐日记录。[上线与时点验收](reports/2026-12-04-source-timing-workbench/README.md)

首 5 个行情日已复算当晚与实际盘前的输入差异。两只 ETF 份额净值和沪市两融次晨到齐，使 ETF 与两融模型各有 5 次赶上盘前。首日 19:40 归档缺定时器时点证明，保留未知。后续按同一口径累计至首 20 个应采日。[逐日准入对照](reports/2026-12-04-source-decision-timing/README.md)

结题复算新增训练与预测引用的盘前特征原件核验。量价、政策、ETF 份额净值及沪市两融均按原证据截止重建。同一份盘前决策在一轮内只重算一次。[原件复算与验收](reports/2026-12-04-model-decision-feature-audit/README.md)

结题复算已核对预测及政策排除所引用的模型训练标签。每条训练行按原证据时点独立复算净收益、回撤和三档费用，并保留原回执引用。现有公开证据的正式训练标签引用仍为 0。[复算与验收](reports/2026-12-04-training-label-origin-audit/README.md)

14:18 复查上交所两只 ETF 公告目录及 11 份预登记政策正文，均与前一份已核对原件一致。核对两份广东机构警示函全文。12 月 7 日政策窗口现有 4/5 区间完成，尚有六次正式取证。[原件、调度和首窗状态](reports/2026-12-04-late-preclose-evidence/README.md)

工作台新增公开证据回看，Agent 同时点 JSON 与页面共用历史目录和读回回执。追加批次时保留上一版原字节，整库备份跟随归档。[历史回看和发布验收](reports/2026-12-04-public-readback-history/README.md)

整库归档已按工作台公开目录纳入基础包、追加批次和对应的 GitHub 读回回执，并从第二盘独立恢复复核。旧快照缺少的 834 个文件已在新快照中核验。[双盘快照及恢复验收](reports/2026-12-04-public-archive-recovery/README.md)

工作台公开目录可用独立命令在 GitHub 读回后增量同步。四批真实归档已通过隔离补齐、缺证阻断、损坏阻断和中断后接续验收。[同步与恢复验收](reports/2026-12-04-public-catalog-sync/README.md)

上线工作台和 Agent 已显示同一个 GitHub 公开证据截止。Ubuntu 的公开目录已补齐到 12 月 3 日 22:20，12 月 4 日早间补采显示实际归档时间。[读回证明与上线验收](reports/2026-12-04-public-evidence-workbench/README.md)

证监会首页下午新增两条厦门辖区链接，全文和公示附件已核验，预登记 11 份正文均与既有审核一致。[首页及地方资料复核](reports/2026-12-04-policy-afternoon-recheck/README.md)

18 户起始检查点和最早绑定发布已与后续账本接续验证，并进入结题复算。[起始账本和发布时间](reports/2026-12-04-forward-opening-history/README.md)

收盘日志已核对五日 36 次行情操作和 10 次 systemd 拒绝启动，分别保留原回执与管理器时间。[服务与行情回执对账](reports/2026-12-04-daily-service-journal/README.md)

按 20:15 统一复核 21 个交易日的收盘证据。16 日当晚准时、3 日公告核验后补发、2 日留待早期证据核对。[截止时点及原件](reports/2026-12-04-close-deadline-readiness/README.md)

已补发 11 月 27 日定时失败的 280 个原始文件。统一发布可按历史日期回扫遗漏回执。[回执与行情核验](reports/2026-12-04-forward-failure-history/README.md)

统一发布可核对候选、Git 暂存和指定提交的证据原字节。283 个真实文件的隔离演练复算通过。[发布 Git 字节验收](reports/2026-12-04-release-git-evidence/README.md)

整库恢复预检已计入目录块，并与独立研究共用。最新双盘快照隔离恢复 21,350 个文件，18 户检查点核对通过。[容量与恢复验收](reports/2026-12-04-restore-directory-capacity/README.md)

前瞻覆盖直接显示最新合格交易日及来源数值，工作台和 Agent 以同一归档时点读取。[数值及时间边界验收](reports/2026-12-04-qualified-source-workbench/README.md)

结题经济对照逐组比较同一非重叠窗口，列出目标配比、净收益、最大回撤、佣金和滑点差额。[四组同窗核验](reports/2026-12-04-economic-paired-effects/README.md)

从 GitHub 提交原字节提取的新副本通过 600 项测试、冻结结果离线复现及七批证据恢复。[全量验收](reports/2026-12-04-clean-checkout-reproduction/README.md)

12 月 4 日 12:07 复查三处政策目录及 11 份已匹配正文，全部和公开审核原件一致。新增正文版本逐项核验入口。[午间复核](reports/2026-12-04-policy-midday-reconciliation/README.md)

原 18 户周年指标可从已核对权益独立重算，结题明细保留 4% 和 5% 净年化门槛核验。[实际账本和隔离验收](reports/2026-12-04-forward-anniversary-audit/README.md)

独立恢复预检计入备份包和展开台账的全部空间与 inode。第二盘真实快照已还原并对齐计数。[容量预检及恢复验收](reports/2026-12-04-independent-restore-capacity/README.md)

独立夜间证据核验复用同一包内的对象哈希，七份真实批次的完整校验输出一致。当前链长和读取量已有实测基线。[核验耗时与恢复](reports/2026-12-04-night-export-performance/README.md)

12 月 4 日 11:42 两处交易所查询未发现 2027 年年度通知。2026 年双源正对照与现用日历的 7 段休市安排一致。[原件及证据](reports/2026-12-04-calendar-midday-recheck/README.md)

当前进度已按在线读数和 GitHub 同时点对账，分别列出采集、决策、标签、样本外比较和 18 户账户的验收条件。[当前进度](docs/CURRENT_STATUS.md)

统一发布验收可附上原标签服务日志，按每个夜间批次回查实际调用、已封存结果和到期缺口。[定时日志对照](reports/2026-12-04-release-label-journal/README.md)

首 20 个交易日的连续性可从 GitHub 原件直接复算。最新公开截止有 4 日按时合格，今日盘前 Ubuntu 和 Agent 对上 5 日。[连续性验收](reports/2026-12-04-public-continuity/README.md)

结题复算会按所选评估时点核对中期复盘，并记录首次发布的归档哈希、截止和当时缺口。[中期回执验收](reports/2026-12-04-closeout-midterm-receipt/README.md)

结题复算可指定原公开批次清单哈希，并核对该批可见的评估归档。后续夜间发布不会进入这次复算。[固定公开批次验收](reports/2026-12-04-closeout-publication-pin/README.md)

公开归档新增中期复算入口，按首份正式归档的固定截止重建覆盖，并核对后续副本。正式截止为 2027 年 5 月 28 日 00:00，北京时间。[中期复算](reports/2026-12-04-public-midterm-audit/README.md)

沪深交易所 11:03 查询仍未发现 2027 年年度休市公告。工作台和 Agent 已列出 12 月 28–31 日的四个待核定跨年窗口，以及 12 月月报的封存依赖。[跨年日历验收](reports/2026-12-04-cross-year-calendar-workbench/README.md)

结题经济对照已独立核对预选不重叠窗口、预测仓位、三档费用和现金缺值。隔离样例复算四组 432 项配置及费用结果，生产仍待样本。[经济对照验收](reports/2026-12-04-economic-window-audit/README.md)

结题验收从逐日预测、标签及完整交易日历独立重算配对误差区间。合成样例保留 28 个缺失日，四组端点均对上。正式评估仍处于观察期。[区间复算](reports/2026-12-04-block-interval-audit/README.md)

样本外政策排除已记录事件 ID、当日预测回执及更早验证段出处。正式 12 月 3 日评估在公开归档和 Ubuntu 均复算一致，目前没有样本外成对日期。[政策排除证据](reports/2026-12-04-policy-exclusion-evidence/README.md)

盘前决策和预测状态按已校验的计算时点与实际归档分别回看。12 月 4 日 08:52 决策已完成线上边界验收，封存和准入原件一致。[时点验收](reports/2026-12-04-decision-forecast-archive-clock/README.md)

月度覆盖已在工作台和 Agent 接入北京时间回看。页面分别显示采集、盘前决策、五日标签、预测和成对样本，JSON 链接保留时点。线上桌面、手机及接口已验收。[月度回看](reports/2026-12-04-monthly-workbench-asof/README.md)

公开归档可按原时间复算 11 月月结，并把合格采集日、盘前准入、标签、预测和样本外成对日分开计数。11 月为 2 个合格采集日、1 个合格盘前决策日、0 个成对样本。[月度复算](reports/2026-12-04-public-monthly-coverage-audit/README.md)

第二盘备份与恢复逐条核对夜间回执。生产按需快照恢复了 62 份证据快照，60 条夜间回执全部对上，另保留当天新增的 5 条。Ubuntu 已同步备份所需归档库。[备份与恢复验收](reports/2026-12-04-backup-night-receipt-coverage/README.md)

夜间发布复核可以按调用 ID 对上标签服务日志。11 月 30 日至 12 月 3 日四次实跑均正常完成，当晚均无到期窗口。后续缺归档可追到具体原因。[逐晚核验](reports/2026-12-04-label-run-audit/README.md)

五日标签的历史查询已按计算时点与正式归档时点区分待封存、归档中和已封存。线上工作台和 Agent 已复查首窗的真实历史输入。[时点核验](reports/2026-12-04-label-archive-clock/README.md)

12 月 4 日 09:45 两只 ETF 的上交所公告目录与上次封存一致。09:47 重取 510300 两份已审正文，原件逐字节一致。收盘后仍按正式采集证据核验准入。[目录、正文和时间戳](reports/2026-12-04-preclose-catalog-audit/README.md)

12 月 4 日上午复查三处政策目录，候选仍为 11 条。独立核对证监会第 12 号公告的公布与施行时点，并修正只读复算的北京时间跨日边界。[目录与原文核验](reports/2026-12-04-policy-discovery-recheck/README.md)

12 月 4 日两次定时开盘已归档并隔离复核。510300 开盘 4.152 元，511010 开盘 141.591 元，两只参考价均对上前收。正式日线对账接续盘后准入。[开盘原件与复算](reports/2026-12-04-scheduled-opening/README.md)

12 月 4 日 08:52 正式决策的 10 项输入已隔离复算。政策区间为 4/5，08:53 模型任务返回样本积累。08:55 首五个采集日均按时合格。[封存与查证](reports/2026-12-04-scheduled-decision/README.md)

12 月 4 日 08:25 的正式定时补采核验通过，12 月 3 日成为第 5 个合格采集日。08:05 的巡检仍未找到 2027 年交易所公告。已从盘前证据包与公开链复算正式归档时点。[实际归档验收](reports/2026-12-04-scheduled-preopen-recapture/README.md)

12 月 4 日 07:38 人工复查取得 12 月 3 日完整两融与两只 ETF 份额净值。两融占比复算为 9.38253%，余额有 17 元差额。公开申赎清单估值日仍滞后一日。前瞻准入接续核对定时封存。[原件与复算](reports/2026-12-04-preopen-margin-recovered/README.md)

生产目录的旧发布清单仍有 20 项差异，已逐项对照 Git 版本及双盘快照。新增正式恢复验收，21,287 个文件、冻结引擎和截至 12 月 3 日的账户检查点通过复核。[恢复证据](reports/2026-12-04-runtime-archive-integrity/README.md)

两份正式快照的双盘复验按内容去重读取，逐盘校验字节降约 69%，第二盘已独立恢复 21,287 个文件。主盘隔离验证目录占用已合并盘点。[核验明细](reports/2026-12-04-archive-verification-scaling/README.md)

双盘已逐文件复核两份正式归档的存储增量。12 月 4 日 07:14 复查上交所两融仍缺 12 月 3 日记录，保留原响应。[双盘增量及复查](reports/2026-12-04-archive-object-growth/README.md)

五日标签可核验正式补发中的较早收盘，逐日比对三源并保留补发实际时点。旧回执沿用原版取证。[补发收盘证据](reports/2026-12-04-label-catchup-close-evidence/README.md)

原 18 户周年复盘已能从首份覆盖到期估值日的合并补发账本中截取指标，保留实际发布出处。[周年估值与补发核验](reports/2026-12-04-forward-milestone-catchup/README.md)

同日的清算份额、净值、成交额和沪市融资可按收报及归档时点逐版核对。已复算 25 次采集的 226 条数值记录。[来源版本核验](reports/2026-12-04-same-date-source-versions/README.md)

结题逐折误差可从预测和标签原件独立复算。按每折的成对日加权，核对封存的总体误差及入样门槛。[逐季度误差验收](reports/2026-12-04-fold-error-audit/README.md)

统一发布已按实际封存时点截取夜间批次顺序前缀。提前启动时把晚封存批次留给下一次，候选验收会复查这条边界。[发布时点验收](reports/2026-12-04-release-observation-clock/README.md)

公开评估逐日引用已核对实际模型组和政策事件 ID。12 月 4 日 06:33 人工复查仍缺 12 月 3 日两融，原件已封存。[预测引用和盘前两融核验](reports/2026-12-04-forecast-citation-audit/README.md)

沪深官方查询未找到 2027 年公告。五日标签已加入两处日历按时点比对，并演练单边部署阻断。[跨年标签和日历核验](reports/2026-12-04-cross-year-label-calendar/README.md)

已复核两盘余量和最新快照的恢复条件，四份重复隔离验收副本逐字节核对后释放约 427 MiB。正式证据的两盘读回及现有定时回执继续核验。[容量及恢复预检](reports/2026-12-04-volume-headroom/README.md)

夜间独立研究备份已接入工作台与 Agent 的同源运行健康。生产当前等待 12 月 4 日 22:20 后的首次自动备份，隔离成功回执已与第二盘快照核对。[备份健康验收](reports/2026-12-04-independent-backup-health/README.md)

独立研究跨盘备份已接入生产夜间导出成功联动。隔离环境核验真实 systemd 调用及恢复，生产首份自动回执待 12 月 4 日 22:20 定时导出后读回。[自动备份验收](reports/2026-12-04-scheduled-independent-recovery/README.md)

独立研究台账已在第二盘单独封存并从新目录恢复。25 份采集回执、57 个证据快照、7 个原始夜间批次逐项核验。[独立研究跨盘恢复](reports/2026-12-04-independent-recovery/README.md)

正式五日标签的批次发布和结题复算已接入独立权益核验。完整结果逐档核对原始末日回执与逐日会计，缺证回执继续保留。首个正式标签待实际收盘与 20:15 定时归档。[标签发布验收](reports/2026-12-04-label-release-accounting/README.md)

首个五日窗口已按真实开盘和前四日收盘复算两种配置、三档费用的权益。第五日继续等正式收盘和标签回执，独立会计核验可在归档发布后按原时点接续。[首窗权益复核](reports/2026-12-04-first-label-mark-audit/README.md)

政策复算新增五区间事件归属。已审核事件按可用时点落入区间，只有核验完整的区间才显示数值。12 月 7 日预览中唯一已审事件已在窗口以前可用，其余两段仍待七次取证。[政策区间事件复核](reports/2026-12-04-policy-interval-events/README.md)

七个夜间批次的公开回执已与 Ubuntu 和服务日志逐项核对，隔离恢复 57 个证据快照。新增批次时间线可追查触发、证据截止和封存时刻。[夜间导出复核](reports/2026-12-04-public-batch-timeline/README.md)

结题逐日对账已独立复核每组门槛缺口及预测、标签的实际时间。结题表同时列出四组缺口和三档费用。最新公开证据仍在初期训练阶段。[结题门槛复核](reports/2026-12-04-closeout-gate-audit/README.md)

12 月 4 日 05:16 复查上交所两融下载表。12 月 1 日、2 日的 4,039 行与接口一致，融资余额差额已按共同覆盖证券逐项定位。12 月 3 日下载仍为 404，继续核验 08:25 的实际归档。[两融下载表复核](reports/2026-12-04-margin-workbook-crosscheck/README.md)

12 月 4 日 05:02 至 05:06 已人工复查 12 月 3 日。两融仍缺目标日，510300 管理人短暂空响应后恢复，两只 ETF 的交易所清单仍返回 12 月 2 日估值。正式采集接续按 08:25、08:34 的实际回执核对，公开清单按 08:30 披露后复查。[盘前原件与核验](reports/2026-12-04-preopen-official-recheck/README.md)

沪市广度试点的日期进度已接到工作台和 Agent。首轮正式取证后，用同一交易日与截止时点核对定时启动、原件封存和镜像回执。[广度进度验收](reports/2026-12-04-breadth-coverage-workbench/README.md)

沪市广度试点加入隔离的收盘定时采集。首次正式触发后，核对北京时间 18:10 回执和当天闭市证据。18:35 按同日证据决定补采或复核。[收盘取证试点](reports/2026-12-04-scheduled-sse-breadth-pilot/README.md)

12 月 3 日沪市广度试点已逐只对齐行情、股票名录和停牌记录。下一次试点按真实收盘时间采集最新交易日，随样本积累评估独立登记。[沪市市场广度试点](reports/2026-12-04-sse-market-breadth-pilot/README.md)

七次公开评估可逐份恢复封存源码，并与当前检出版本逐文件比较。协议或冻结实验实现不同时复算拒绝通过，已核验的归档仍可恢复至新目录。[评估源码与恢复验收](reports/2026-12-04-evaluation-source-recovery/README.md)

12 月 4 日 03:54 生产归档自动触发，主盘和第二盘复核同一快照的 21,204 个文件。工作台「独立研究运行健康」和 Agent 可查快照、镜像回执与第二盘容量。常规 17:45 定时继续按实际回执复核。[运行读回和复核](reports/2026-12-04-live-archive-mirror-health/README.md)

政策因子的 4 份盘前封存已逐次对账。11 月 27 日晚间的 Ubuntu 服务日志和归档引用一致，旧环境触发时钟仍不符。12 月 7 日最早可覆盖完整窗口，先核对其前七次定时取证和审核，再判断可用性。[政策取证明细](reports/2026-12-04-policy-poll-provenance/README.md)

已用 Backtrader 复现原 18 户并独立完成成交价范围敏感性。11 月 6 日的八笔和 12 月 1 日衍生的三笔均有逐日证据。后续可用 `compare_forward_fill_range.py --as-of` 按正式发布截止复核实际影响。[成交价敏感性](reports/2026-12-04-forward-fill-range-sensitivity/README.md)

已从 GitHub 独立复算原 18 户 378 条账本和 24 笔模拟成交。11 月 6 日有 8 笔国债 ETF 模拟买入价高于当日最高，随账本复算保留。后续账户发布可用 `audit_forward_ledger.py --as-of` 继续按原时点核对。[十八户账本和成交复核](reports/2026-12-04-forward-accounting-audit/README.md)

首个五日窗口已能在工作台和 Agent 查看逐日行情。盘前前收、4 个已核验持有日及两只 ETF 开盘对账均有原件；第 5 日及正式标签按 12 月 4 日实际发布和封存时点接续。[五日证据进度](reports/2026-12-04-label-input-readiness/README.md)

已从 GitHub 对上四个交易日的独立采集、盘前引用、五日窗口及封存评估。夜间正式批次入库后，用 `--sample-ledger` 补查 12 月 4 日的实际补采、标签及评估引用。[逐日样本对账](reports/2026-12-04-study-sample-ledger/README.md)

公开证据已独立复算四份盘前决策的 28 项量价输入。后续批次可用 `--baseline-audit` 按真实截止核对 21 个收盘、除息金额、二十日成交额分母及实际封存时点。[量价基线复算](reports/2026-12-04-baseline-input-audit/README.md)

工作台首页及 Agent 已同查原 18 户逐源收盘回执。12 月 3 日显示六次搜狐缺日及 17:10 的三源发布，12 月 4 日收盘前显示等待。继续按实际回执核对后续日期。[收盘行情面板](reports/2026-12-04-daily-source-workbench/README.md)

收盘定时采集已逐源复算 11 月 30 日至 12 月 3 日。每天六次早段运行均缺搜狐当日日线，17:10 取得三源合格行情后发布。下一次收盘继续按真实请求与操作回执核对。[逐源收盘复盘](reports/2026-12-04-daily-source-timing/README.md)

工作台与 Agent 已同查三个样本外区间及各自的交易日历状态。当前属于初期训练阶段，首个区间从 2027-02-28 起。三段日历未核验齐全时，日历可容纳的配对日期上限留空。[样本外时间表](reports/2026-12-04-evaluation-schedule/README.md)

已从正式封存复算四份盘前决策的 8 个 ETF 份额净值输入。12 月 4 日 02:05 复查 511010，管理人已返回 12 月 3 日估值，上交所公开清单仍为 12 月 2 日估值。12 月 3 日正式准入继续核对 08:25 回执。[份额净值复算](reports/2026-12-04-fund-flow-audit/README.md)

11 月 30 日、12 月 1–3 日两只 ETF 的开盘价和前收盘已逐日对照正式日线。新增 `--opening-audit` 可回查开盘归档和日线各自的可用时点。首份正式五日标签仍待 12 月 4 日第五个收盘及定时归档。[开盘对账](reports/2026-12-04-opening-price-audit/README.md)

第二盘已保有 12 月 1、2、3 日三个正式整库节点，12 月 2 日从第二盘隔离恢复并读回检查点。下次镜像可先以 `mirror-preflight` 核对增量字节和 inode。按原时点继续核对采集和标签。[历史节点验收](reports/2026-12-04-historical-archive-mirror/README.md)

官方要闻分页的日期字符串和毫秒时间存在 8 小时差，正文披露又有自己的时间。已从公开归档逐篇复核冻结样本采用正文时间与实际审核时点，生产队列仍为 11 个已审版本、0 个待审。此次对照留作来源证据。[政策披露时间核验](reports/2026-12-04-policy-disclosure-time/README.md)

夜间发布验收已加入标签到期覆盖。12 月 4 日 22:20 批次发布前，核对 `windowCoverage.dueWithoutVerifiedAttempt` 和 `unresolved`，分别追查缺归档与已封存的缺证。使用真实标签时点与同次服务回执判定原因。[到期窗口验收](reports/2026-12-04-label-maturity-audit/README.md)

已从封存原件复算沪市两融余额差额和 4 个盘前融资买入占比。12 月 1 日、2 日的余额差额集中在连续覆盖的证券，业务原因仍未知。12 月 3 日两融待 08:25 定时采集，五日标签待正式证据齐备后封存。[余额对账与复现](reports/2026-12-04-margin-balance-reconciliation/README.md)

[两融披露口径与实际就绪时间](reports/2026-12-04-margin-disclosure-timing/README.md)已复算 4 个通过样本和 1 个待核验样本。晚间和次晨按实际收报时点登记，使用 `--margin-timing` 可复核盘前可用性。

[12 月 3 日夜间来源复查](reports/2026-12-04-overnight-official-sources/README.md)确认两只 ETF 的清算份额与净值在 12 月 4 日 00:59 已可核验，沪市两融仍缺 12 月 3 日，正式准入等待 08:25 定时回执。

[前瞻证据的统一发布验收](reports/2026-12-04-combined-release-acceptance/README.md)已用 12 月 1–3 日实际封存增量复验。12 月 4 日夜间批次就绪后，在合并了账户原件和独立证据的待发布副本运行 `--verify-prepared`。

[五日标签实际定时时点](reports/2026-12-04-label-timer-evidence/README.md)已同步到产出服务和 Agent。核验首份正式标签时，同时对照批次的 `timerEvidence`、系统服务日志和原计算证据截止。

[第二文件系统的归档镜像](reports/2026-12-04-cross-volume-recovery/README.md)已核验 12 月 3 日正式整库和公开独立链。归档盘空间紧张时，可按正式快照 ID 在独立恢复存储执行镜像和恢复预检。

[夜间标签批次核验](reports/2026-12-04-label-batch-audit/README.md)已接到发布验收。12 月 4 日正式回执出来后，在合并了正式账户行情和独立证据的待发布副本运行 `--label-batch`，同批缺证和补齐回执都逐份核对。

[工作台五日标签明细](reports/2026-12-04-label-workbench/README.md)已上线。可查看各配置和费用情景的收盘权益、开盘订单与证据来源。12 月 4 日正式标签封存后，对照同日 Agent 和归档回执核验。

[模型与预测归档复算](reports/2026-12-04-model-forecast-evidence/README.md)已验证模型和预测按实际封存时点导出、恢复并复算。正式评估引用出现后，运行 `--evaluation` 核对原始训练时点及排除明细。

[证据盘七日余量](reports/2026-12-03-storage-capacity-history/README.md)已接入现有健康页与 Agent，可按封存回执核对连续的空间变化。

[长期容量与两类归档恢复](reports/2026-12-03-storage-and-restore-preflight/README.md)已从 12 月 3 日定时整库及 GitHub 独立批次隔离恢复。下次恢复可先按目标文件系统核对实际容量。

[合并准备夜间公开证据](reports/2026-12-03-combined-release-preparation/README.md)已用真实历史补发核验。12 月 4 日夜间核实实际标签与导出回执后，可一次准备独立证据、原 18 户账本和失败回执。

[工作台与 Agent 的逐日政策覆盖](reports/2026-12-03-policy-interval-coverage/README.md)已核验 11 月 30 日至 12 月 3 日。12 月 4 日仍包含 11 月 27 日晚间缺口。12 月 7 日归档后按原口径核对周末及盘前实际取证。

[结题逐项复算引用标签](reports/2026-12-03-closeout-label-evidence/README.md)已接上公开评估，后续每次发布正式标签后可检查单日原始结果，结题再批量核对实际引用。

[五日标签的 GitHub 按时点复算](reports/2026-12-03-public-five-session-label-replay/README.md)已用公开原件演练。12 月 4 日真实定时归档发布后，用 `--decision-day 2026-11-30` 重跑，并对照逐日资产标记、费用和缺口。

[12 月 3 日公开批次、月结和 18 户账本复验](reports/2026-12-03-forward-evidence-catchup/README.md)已复算四份盘前决策。12 月 3 日独立采集仍缺份额净值和两融，等 12 月 4 日 08:25 复采。首个五日窗口同日收盘后到期，按 20:15 的实际回执续接。

[公开评估按时点复算](reports/2026-11-30-public-evaluation-replay/README.md)已用 11 月 29 日真实晚间批次核验。接续可直接复算夜间发布中的观察期评估。

[11 月 30 日 19:40 独立研究定时归档](reports/2026-11-30-1940-independent-observation/README.md)已完成真实定时核验、部分归档恢复和接口时点复查，三项来源缺口继续保留。

[跨年日历与五日窗口](reports/2026-11-30-calendar-cross-year-gates/README.md)已复查 2027 年官方公告入口，量化 12 月末四个跨年窗口及月末封存的日历缺口。

[11 月 30 日 18:30 盘后来源](reports/2026-11-30-pre-observation-sources/README.md)已封存原始响应，记录同日份额、净值和两融尚待披露时的可得范围。

[五日标签到期进度](reports/2026-11-30-label-maturity-queue/README.md)已接到工作台与 Agent，下一到期和已到期待核验分别显示。

[夜间导出定时来源](reports/2026-11-30-observation-export-manager/README.md)已接入 systemd 管理器时钟，同步保留原环境时间与导出截止。

[公开独立研究的按时点复算](reports/2026-11-30-public-research-cutoff/README.md)已加入 --as-of，核对公开截止和真实盘前、开盘回执的微秒边界。

[11 月 30 日 17:45 归档恢复](reports/2026-11-30-scheduled-forward-restore/README.md)已从定时快照恢复 19,012 个文件，核实最新 18 户检查点和前六次失败的原始证据。

[每日触发时点复核](reports/2026-11-30-forward-timer-manager/README.md)已保存 systemd 管理器实际时点与本次服务调用身份，隔离验证陈旧环境时钟和自动重试。

[11 月 30 日前瞻账户](reports/2026-11-30-forward-publication/README.md)已在 17:10 定时核验后三源准入，18 户各增加 1 个估值日，0 笔模拟成交。共有 18 个估值日、17 个收益区间。

[定时采集失败证据发布](reports/2026-11-30-forward-failure-publication/README.md)已复核 11 月 30 日前六次失败，支持按交易日独立暂存原始回执及行情，核对定时身份、账户指针和逐文件哈希。

[工作台与 Agent 的采集窗口](reports/2026-11-30-observation-collection-window/README.md)已区分等候首轮、窗口内继续采集和过截止未见归档；下一交易日历未核验时显示截止未知。

[11 月 30 日首次收盘采集](reports/2026-11-30-initial-forward-attempts/README.md)保留 16:10 至 16:14 的三次定时回执与缺日证据。该批次仍以 11 月 27 日的 18 户检查点为准。

[从 GitHub 提交字节独立复验](reports/2026-11-30-github-only-replay/README.md)已恢复公开证据链和 18 户账本，记录 Windows 导出时的换行校验与正确命令。

[前瞻发布证据打包](reports/2026-11-30-forward-publication-staging/README.md)可独立重放当前定时发布，逐文件核对原始行情、日报和 18 户检查点。

[4%～5% 净年化目标的账户证据](reports/2026-11-30-forward-return-evidence/README.md)已进入结题报告。用原 18 户的正式发布核对 6、12、24 个月周年结果、同期纯债和现金对照、回撤恢复及累计费用。

[首个合格定时归档](reports/2026-11-28-first-qualified-observation/README.md)已于 11 月 28 日北京时间 08:25:04.935958 核验，交易数据归属 11 月 27 日。按 11 月 28 日起算，中期复盘为 2027-05-28，结题周年为 2027-11-28。[首个休市日实测](reports/2026-11-28-first-origin-runtime/README.md)已核对 08:34 跳过补采，以及盘前和两轮开盘任务的休市处理。11 月 30 日正式盘前封存和开盘取证已通过隔离恢复复算，等待当晚定时批次。

[公开证据逐日复验](reports/2026-11-30-public-session-audit/README.md)可从已发布批次恢复指定交易日，按原时点复算盘前决策和开盘回执。

从[当前进度](docs/CURRENT_STATUS.md#政策与市场数据验收)核对第 35–42 项的验收证据与剩余事项。观察起点及合格样本以独立归档回执为准。

[证据存储容量巡检](reports/2026-11-28-observation-storage-health/README.md)跟随 15 分钟健康记录。工作台与 Agent 可查看实际剩余空间、inode 和同一磁盘承载的证据目录。

[容量巡检归档恢复](reports/2026-11-28-storage-health-restore/README.md)已核对 13:19 的维护归档。新版工作台文件及 13:15 的巡检回执已隔离恢复，继续核对 17:45 的计划归档。

[自动收录在用工作台构建](reports/2026-11-28-workbench-archive-manifest/README.md)让整库归档和看板共用同一个 Vite 文件清单。归档会同时保存清单、入口和构建引用的文件。

[新逻辑的自动补跑回执](reports/2026-11-28-workbench-archive-runtime/README.md)已恢复工作台文件、共享归档代码和容量巡检。继续核对 17:45 的正常计划批次。

[17:45 计划归档验收](reports/2026-11-28-scheduled-archive-acceptance/README.md)已完成。归档中的全部文件通过验证，已隔离恢复看板、健康回执和 11 月 27 日的前瞻账户检查点。接续核对 22:20 独立前瞻证据批次。

[11 月 28–29 日证据批次和 30 日盘前实测](reports/2026-11-30-resumed-observation-publication/README.md)已核验。11 月 30 日的 10 项盘前输入和两份开盘取证已复验，随后核对当日收盘检查点、夜间导出和首个五日标签。

[盘前证据的独立恢复依赖](reports/2026-11-30-decision-restore-dependency/README.md)记录首个正式决策归档的恢复缺项和补齐证据。归档校验模块现在仅在整库清点时加载工作台登记模块。

工作台和 Agent 的运行健康已接入[交易日历巡检](reports/2026-11-28-calendar-watch-health/README.md)，可核对 08:05 与 21:35 的计划及实际退出。跨年准入以交易所原文为准。

[采集尝试的时点和来源证据](reports/2026-11-28-attempt-qualification-evidence/README.md)已接入工作台与 Agent。最新手工复查的两融缺口和上一轮定时尝试的时钟缺证可追溯到原件。

[GitHub 批次发布准备](reports/2026-11-28-publication-preparation/README.md)已接到独立夜间证据链，按真实回执生成缺少的增量和公开目录，已用首份生产批次完成读回复算。

[盘前 08:34 补采](reports/2026-11-28-predecision-retry/README.md)增加一次仅针对最新未合格日的取证。11 月 28 日 02:56 的人工原始归档仍缺 11 月 27 日两融。

[公开证据结题入口](reports/2026-11-28-observation-closeout/README.md)已可从 GitHub 恢复独立评估并按原时点复算，接上同期的原 18 户实际发布。正式结题随完整观察期推进。

[独立研究中期复盘](reports/2026-11-28-midterm-review/README.md)已接入例行评估归档。满六个月后以周年日北京时间 00:00 为证据截止，工作台和 Agent 同查。

[整库归档清单压缩](reports/2026-11-28-compressed-archive-manifest/README.md)已用 16,883 项的生产快照验证两种格式与相同快照 ID。新清单压缩约 80%，归档文件可按原命令核验与恢复。

[原 18 户凌晨归档恢复](reports/2026-11-28-forward-archive-readback/README.md)已实际恢复 11 月 28 日 01:16 生产快照，检查点与 Ubuntu 和 GitHub 一致。

[盘前封存特征复算](reports/2026-11-28-decision-replay/README.md)补齐了按原始截止和计算时间核对输入、证据与各版准入状态的入口。已用生产隔离副本和公开证据分别复算 9 个已就绪字段。

[GitHub 证据链核验与恢复](reports/2026-11-28-observation-publication-catalog/README.md)已核对基础包和首批定时增量，可逐批比较 Ubuntu 与公开发布，并从 GitHub 复算原时点报告。

[政策事件去重复验](reports/2026-11-28-policy-event-identity/README.md)已核对原文修订、转载与审核时点。工作台和 Agent 同查事件原文。首批 11 个已审核版本归为 1 个独立事件与 1 条关联公告，政策覆盖仍为 0/5 个区间。

[18 户到期检查点与回执](reports/2026-11-28-forward-milestone-publication/README.md)按首次正式发布的到期原件核算，并逐项核对后来账本的同一时期。工作台和 Agent 同查。

[工作台与 Agent 的跨年日历证据](reports/2026-11-28-exchange-calendar-evidence-view/README.md)展示定时归档、手工复核和正式登记状态。2027 年仍待两家交易所原文。

[年度休市公告自动发现](reports/2026-11-28-exchange-calendar-discovery/README.md)接上沪深交易所两条正式渠道。2026 正对照复算一致，2027 保留待核验状态。

[五日标签统一绑定盘前决策](reports/2026-11-28-observation-label-decision-binding/README.md)按实际封存时间同步标签调度、覆盖接口和工作台。错版标签保留并等待正确的核验结果。

[盘前输入对无响应重试的处理](reports/2026-11-28-observation-transport-recovery/README.md)按两次归档校验依据，展示可安全沿用的单项和失败来源。真实盘前探查当前有 9 项可核验。

[夜间导出水位保护](reports/2026-11-28-observation-export-watermark/README.md)可识别最新批次目录整批丢失。已用首批生产数据和 GitHub 原件验证按原水位恢复。

[夜间证据包全链核验](reports/2026-11-28-observation-export-audit/README.md)在每次增量前检查所有旧包对象，出现损坏时保留失败记录。首个生产包已隔离恢复，单日与来源响应按原时点复算一致。

[沪市两融明细按实际分页采集](reports/2026-11-28-sse-margin-pagination/README.md)保留所有必需明细页及失败响应。11 月 28 日 00:16 复核，11 月 27 日两融仍缺，11 月 26 日完成两页及汇总核验。

[首个合格归档的起算登记](reports/2026-11-28-observation-origin-pin/README.md)保存首份回执的原始字节，并纳入夜间证据包。回执缺失或变化须先恢复原证据。

[五交易日预登记](PROTOCOL_OBSERVATION_V1.md)已接上[真实归档特征组装](reports/2026-11-27-observation-inputs/README.md)和[政策候选审核与覆盖核验](reports/2026-11-27-policy-review/README.md)。首批 10 份中归并出 1 个独立事件，决策区间覆盖不足时政策输入留空。[08:55 前自动封存](reports/2026-11-27-decision-seal/README.md)已通过两次真实数据试跑和恢复。[看板与 Agent 决策覆盖](reports/2026-11-27-decision-coverage/README.md)已同源。[开盘取证与五交易日标签](reports/2026-11-27-five-session-labels/README.md)已接通定时任务。[标签覆盖](reports/2026-11-27-label-coverage/README.md)已接到看板和 Agent。[训练与预测封存](reports/2026-11-27-model-forecast/README.md)已接通并通过隔离演练。[训练和预测进度](reports/2026-11-27-forecast-coverage/README.md)已接到看板和 Agent。[样本外统计和经济对照](reports/2026-11-27-oos-evaluation/README.md)已接通。[评估覆盖](reports/2026-11-27-evaluation-coverage/README.md)可在看板和 Agent 同查。[月度覆盖与连续缺口](reports/2026-11-27-monthly-coverage/README.md)已接入。[跨年日历接续](reports/2026-11-27-calendar-handoff/README.md)已完成双源解析及新年度准入演练，等待 2027 年正式证据。[晚间政策审核、定时证据与首次标签检查](reports/2026-11-27-policy-runtime/README.md)记录了关联公告及实际定时证据。[晚间审核生产回读](reports/2026-11-27-policy-followup-verified/README.md)确认 11 个已审版本、1 个独立事件及 1 条关联公告。[盘前和开盘时点](reports/2026-11-27-morning-clock/README.md)已完成双触发隔离验收。[首次例行评估](reports/2026-11-27-first-live-evaluation/README.md)已通过回读、按时点重算及恢复。首日[单日原始响应与披露时点](reports/2026-11-27-source-availability/README.md)在看板与 Agent 同查。[独立前瞻证据包](reports/2026-11-27-portable-observation/README.md)已导出，可从 GitHub 恢复同一截至时点的采集、审核和评估台账。21:05 首次月度检查已由 systemd 实际触发并成功退出，11 月尚待封存。[首 20 个应采交易日连续性](reports/2026-11-27-observation-continuity/README.md)已可按实际回执核查。[政策待审队列](reports/2026-11-27-policy-queue/README.md)已按原文版本连通看板和 Agent。[报送截止前后取证](reports/2026-11-27-after-filing/README.md)取得 11 月 27 日国债 ETF 单位净值，并保存按时点复核证据。[证据增量定时导出](reports/2026-11-27-observation-export/README.md)已启用，每日 22:20。[首批自动封存](reports/2026-11-27-automatic-portable-observation/README.md)已在 Ubuntu 运行并完成证据复算。[22:23 清算份额补齐与两融下载对照](reports/2026-11-27-cleared-shares/README.md)已归档。[前瞻起算定时归档核验](reports/2026-11-27-observation-origin/README.md)已接入。资料完整、systemd 计划时点及归档对象均须通过核对后，才以实际归档日作为观察起点。 [11 月 27 日前瞻检查点与收盘输入复验](reports/2026-11-27-forward-publication/README.md)已对齐 GitHub 默认检查点并核对盘前研究可引用的收盘证据。[空重试与盘前已有证据](reports/2026-11-27-retry-evidence/README.md)已验证空失败后仍能按原时点使用同日资料。[月结并入夜间归档](reports/2026-11-27-monthly-export/README.md)已用真实采集证据完成隔离恢复。[结题证据分流](reports/2026-11-27-final-evidence-gate/README.md)已补上损坏归档与有效缺证样本的区分。[18 户按真实发布时点回看](reports/2026-11-27-forward-asof/README.md)已用实际补发和当天发布回执核验。[独立研究运行健康](reports/2026-11-27-independent-runtime-health/README.md)可查看九项计划及实际运行。[政策部分缺证时的原文待审](reports/2026-11-27-policy-partial-review/README.md)可在工作台与 Agent 同查。首日准入已核验。接续核对 11 月 30 日盘前封存、12 月 1 日首份月结及其夜间增量。

工作台 `/workbench/#/policy` 和 Agent `/api/v1/research/policy-pilot` 可核对政策事件与首批官方市场样本。两事件缺历史收报及处理时间，历史时点查询保留空结果。[首期验收、口径与后续](reports/2026-11-27-policy-pilot/README.md)

已核对模拟交易、前瞻、风控、回测与运维共 34 项。[功能清单与验收证据](reports/2026-11-27-system-audit/README.md)

11 月 27 日四只 ETF 的行情、成交量与公告已核验，并在跨 UTC 日期登记复验后准入独立回测版。[准入和证据](reports/2026-11-30-nov27-replay/README.md)

[新版工作台和前瞻账本的整库恢复](reports/2026-11-30-workbench-forward-restore/README.md)已核对 18 户检查点、回测准入及线上页面文件。

11 月 24–26 日的 18 户前瞻账户已逐日重放并恢复，该阶段建立了 11 月 26 日版。[审核、日报与回测准入](reports/2026-11-27-admission/README.md)

11 月 23 日的四只 ETF 已准入独立回测版本，18 个前瞻账户完成第 13 个交易日。[11 月 24 日核验报告](reports/2026-11-24-admission/README.md)

2026-11-23：[11月12日与20日版结果对比](reports/2026-11-23-six-session-change/README.md)覆盖七个模型、四组基准与132个新增到期结果。三次标普开盘停牌对满期结果影响为零，六笔未满期建仓拦单另列。看板入口为 `/workbench/#/changes/nov20`，Agent 使用 v3 对比接口。

2026-11-22：[六日回测准入](reports/2026-11-22-admission/README.md)已将四只 ETF 的独立数据版本及 K 线延至 11-20；11-12、10-30 版可复现。前瞻至 11-20，18 户共 12 个交易日。

2026-11-20 上午：[四只 ETF 收盘行情](reports/2026-11-20-quote-refresh/README.md)已三源核对至 11-19，固定回测仍至 11-12；后续补公告、停复牌、分红折算与成交量证据。

2026-11-19：新增[策略中心](reports/2026-11-19-strategy-catalog/README.md)，7 个模型与 4 个市场基准可搜索并按报告参数回放。[二维关系图](reports/2026-11-19-strategy-graph/README.md)现已接入，可按因子、模型和实验逐层查看并直接回放。

先核对GitHub redesign-pc最新提交、Ubuntu活动指针及封存记录，不依赖旧聊天。仓库项目目录为docs/quantitative-investment/etf-research，独立Ubuntu运行副本为/home/ubuntu/projects/etf-research-git-snapshot/docs/quantitative-investment/etf-research。

## 当前事实

- [当前进度](docs/CURRENT_STATUS.md)集中列出原 18 户、独立采集、五日标签和模型的最新核验及下一条正式证据。原 18 户按 [6、12、24 个月复盘口径](reports/2026-11-27-forward-milestones/README.md)独立观察。最新四 ETF 回测仍使用 [11 月 27 日版](reports/2026-11-30-nov27-replay/README.md)。
- [新版工作台](docs/WORKBENCH_PLAN.md)使用Vue/TypeScript/Vite，人工和Agent共用参数。服务根路径及/workbench/为新版，/market.html与/backtest.html保留旧入口。内网地址http://10.1.1.120:18766，未确认公网部署。
- [321个ADX落后窗口](reports/2026-11-12-adx-shortfall/README.md)已逐窗对账。270个短空档窗口只覆盖两次实际事件；事后取消诊断不能作为可执行规则。
- 多源行情、公告、日历、分红核验继续阻断不合格更新，不覆盖旧快照，不使用真实资金。

2026-11-13：[近期版准入报告](reports/2026-11-13-recent-data/README.md)固定数据版本verified-2026-11-12，v2 API与v1隔离，旧方案迁移保持冻结数据。后续扩展须新增证据版本、保留旧快照与接口复现边界；不原地改动此版日期或默默切换已保存方案。

2026-11-13补充：[新增9天的版本对比](reports/2026-11-13-data-change/README.md)已在/workbench/#/changes上线。七种境内模型与四组跨市场基准各增9个一年/两年窗口；旧到期结果与最差盈亏不变，新增停牌对这些满期统计影响0。另列短期拦单对照，严禁将其计入满期成绩或当作现实可成交收益。

2026-11-14补充：[新增9个两年窗口归因](reports/2026-11-14-new-window-attribution/README.md)固定上轮9个新增两年窗口，多因子3期达标、一次建仓0期；加回原成交成本为6期/0期。按ETF、全债状态和逐日账户拆分，看板/workbench/#/changes/attribution与Agent同源。前瞻已自动接续至11-13，不混入本次11-12版本分析。

## 接手顺序

1. 读取AGENTS、README、PROJECT_PLAN、DATA_SOURCES、docs/PLAN_ALIGNMENT、config/research.json、PROTOCOL_V1。核对远端和当前北京时间。
2. 在项目目录执行 `python verify_snapshot.py` 和 `python scripts/verify_project.py`。项目校验脚本会读取当前提交指定的静态清单，并检查在用账户检查点和发布证据。复核历史版本时，在对应 Git 提交运行同一命令。
3. 核实三个用户定时器与site/health_status.json。静态Git文档不代表主机当前状态；未满252收益的风险指标留空，前瞻不借历史补齐。
4. 前端改动先在隔离目录/端口验证，npm ci、npm test、npm run build；维护frontend源码与site/workbench构建产物、归档清单和静态清单。只构建不运行测试不能称验收完成。
5. 研究下一步按PROJECT_PLAN执行：少量新规则先立协议、保留原版与失败区间。已观察历史不能重新标记成未见样本。
6. 若有新的完整交易日，北京时间16:00后采集新快照，多源价格、独立日历、分红与公告全部通过才续接旧检查点。执行check_session_transition.py --day YYYY-MM-DD --require-timer。时间到不等于来源已合格。

## 部署与持久化

- 独立Ubuntu，禁止回退WSL。运行Python为/home/ubuntu/projects/etf-research-py312/bin/python。
- 部署前按[运行闭环手册](docs/OPERATIONS_CLOSURE.md)暂停daily/health/archive三个timer，等服务结束，先取回新增公开证据。只部署本轮文件；config/active_run.json、site/operation_status.json、site/health_status.json不能用旧Git副本覆盖。
- 验证后重启本项目dashboard服务、恢复三个timer，检查enabled/active、页面/API和活动账户哈希。不得动其他服务。
- 独立研究服务有单独的运行目录。更新共享模块时，按[独立研究运行目录](docs/OPERATIONS_CLOSURE.md#独立研究运行目录)核对实际加载路径和 Git 文件对象 ID，并读回定时运行回执。
- config/research.json控制固定监控输入，不是冻结策略总开关。新前瞻报告必须显式使用新检查点。
- 完成后中文提交到原分支、推送、远端读回核验。交付使用GitHub链接，不提供本地备份路径；不提交凭据和私人资料。

旧完整接续保留于 [历史接续](docs/history/20261112-before-workbench-CONTINUATION.md)；原计划归档位于docs/original-plan。此项目是重建后持续保存的版本。
