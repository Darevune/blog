# 上证50与A50：研究对象及数据准入

## 估值时点原型

收盘 PE 的发布时间不得早于上海时间 15:00；达到 15:00 不意味着数据一定已公开，仍需真实发布时间，并严格早于决策时点。新增 UTC 表示的盘前记录拒绝测试。

来源复核：[中证上证50 factsheet](https://www.csindex.com.cn/uploads/indices/detail/files/zh_CN/15_000016_Fact_Sheet_cn.pdf)提供滚动市盈率点值；[CEIC 日频目录](https://www.ceicdata.com/zh-hans/china/shanghai-stock-exchange-pe-and-pb-ratio-daily)不足以证明逐日首次发布时间或修订历史。独立查验发现旧 XLS 地址返回 HTML 而非工作簿。三者均未准入，不默认收盘或次日开盘可用。

同一交易日、同一发布时间的冲突，即使已有较新修订也拒绝；测试枚举三条记录的六种输入顺序。

`valuation.py` 对单一口径 PE 用预先指定的历史交易日计算中秩分位（低于当前值的数量加并列数量的一半，再除以历史日数）。只用严格早于决策时点公布的版本，修订不回填旧决策；缺失或无效 PE 不输出分位。`python -B test_valuation.py` 测试未来修订、同秒、缺日及冲突。仅用合成证据，尚未决定实际 PE 口径、窗口长度或采集历史原件。

上证50先以 000016（价格）、H00016（全收益）区分指数口径，510050 为场内候选，不将指数收盘当作基金成交价。依据[上交所指数列表](https://www.sse.com.cn/market/sseindex/indexlist/)及[510050三季报](https://www.sse.com.cn/disclosure/fund/announcement/c/new/2026-10-27/510050_20261027_DO1O.pdf)。

A50 尚未确定。中证 A50（930050）只作为候选，不代表用户已选定，不与富时或 MSCI A50 拼接。[中证指数调样公告](https://www.csindex.com.cn/csindex-home/announcement/queryAnnouncementById?id=15471)显示 2024-12-13 收市后更换七只样本。建库至少分别保存公告时间与生效时间：公告可已知而旧权重仍有效；不能以当前成分回填历史。指数发布前回溯、发布后历史和 ETF 上市后行情分别统计。

首项交付：统一口径取得历史日频估值及当时可见时间，冻结 PE 算法、滚动分位和交易日历。随后检验一次买入、固定时间投入、估值分批的同预算模拟；稳健资金至少 20 万元，不挪作补仓，权益投入不超过 20 万元，持仓市值超限规则待另行确认。未采集估值原件，未产生收益结论，未改变既有账户。
