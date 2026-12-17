# 511010 分红准入候选与完整日报预演

候选只绑定[已复核公告](../2026-12-17-notice-reconciliation/README.md)的精确变更指纹和[两渠道证据](../2026-12-17-dividend-ledger/README.md)。17 日起缺失、换版、重复、响应或清单被改，或核验时刻早于北京时间 20:56:08.257521，均不得进入候选账本。既有价格、交易日历和冻结引擎保持不变。只识别目录字段修订，不能保证检测上游同一 URL 静默更换正文。

Ubuntu 临时副本从 16 日指针用 `run_daily.py --through 2026-12-17 --candidate 20261217T171412-b99d31b9-prices --official 20261217T171412-b99d31b9-official --prepare-only` 演练。首次 `20261217T210547-0f9725f0` 因临时副本遗漏原计划 sources.json 被拒，补入完整 docs/original-plan 后 `20261217T210559-6cc71fd9` 成功准备。18 个历史与 18 个前瞻组合，54 项风险指标对齐，31 日候选检查点与[三包只读重放](../2026-12-17-shadow-forward/README.md)完全相同。封存清单 SHA256 `b967111ed7627f208bcb439f0f690056dbdc6361e96bee52a35630f6d1993e5c`，四份证据共 124,512 字节，逐件匹配日报输入。临时指针与生产哈希一致，均未切换。首次本地旧测试默认 GBK 读取失败，`PYTHONPATH=src:scripts python -X utf8 -B -m unittest discover -s tests -p 'test_reviewed*.py'` 七项通过。

生产尚未部署。21:02 数据盘余 4,105,744,384 字节，不能由证据体积推断完整归档有余量。后续须核旧审核队列与新事件状态一致性、双盘归档兼容性、Git 原字节及发布回退；不得直接提升临时副本。
