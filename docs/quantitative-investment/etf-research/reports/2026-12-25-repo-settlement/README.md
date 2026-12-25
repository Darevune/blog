# 上交所逆回购计息与交收验证

按[通用质押式回购指引](https://www.sse.com.cn/lawandrules/sselawsrules/bond/trading/currency/c/10119189/files/8f4e1ad431b346a4a141ac124aefa7aa.docx)，到期日遇休市顺延，实际占款按首次交收日含、到期交收日不含计自然日，本金乘年利率乘实际天数除以 365。按[交易所节假日示例](https://www.sse.com.cn/aboutus/mediacenter/hotandd/c/c_20170519_4313753.shtml)，周四一日回购可实际计息五天，不等于每次一日回购都如此。

`python -B check.py` 校验该示例、固定七天案例以及日历不足拒绝。20 万元、3% 和五天所得 82.19 元仅为计算验证，不含费用，不是历史成交。到期交易日和到期交收日分列，不承诺券商资金可用或可取时间。实际利率、撮合时间、可成交数量、佣金与资金可用时间待取得；不以日最高利率或 DR007 替代。
