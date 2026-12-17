# 工作台归档门槛：可恢复不等于原触发已证实

12 月 17 日在 Ubuntu 临时目录只读运行[原门槛](../2026-12-12-next-worst-workbench/previous_archive_gate.py)。原 13 日检查返回 `The last date is a different timer occurrence`。固定要求的 D-Bus LastTriggerUSec 已滚动，在约定的发布回执目录未找到当时记录，另查项目目录下小型 JSON 也未命中对应时点。不能据此断言没有归档。

13 日服务日志记录 17:45:00.574288 启动、17:46:31.998452 输出归档结果，29,617 件，快照 `d1cbca5e6fbd3d1ae8a361d7e56775b123a4fc9d66f394f786de72796e7b9ae6`。这些记录及双盘恢复不等同于原触发时间，不从日志倒填。

正对照：同模块单独观测 17 日，触发 1797500700572935、启动 1797500700578636（Unix 微秒），同实例 service_evidence 通过；未用它替换 13 日。未修改定时器、版本顺序或发布门槛。下一步在下一次触发覆盖前保存 18 日的独立观测供新归档验收；旧发布仍需找回原票据或另行明确新验收协议。

## 单独留存与核验

17 日已将当天实际观测保存到主机独立回执目录，SHA256 `fa1505fbacc13bdf7af922d20185adf5a6bb262d739989522c0c1e8509aa374b`。原实例 17:46:44.148114 完成，镜像回执 verified，32,768 件。重复写入、13 日补记和 18 日提前记录均被拒，之后只读复核一致。此工具不自动运行，不修改服务，不替代双盘实物恢复。

在 Ubuntu 带原检查模块的项目副本中，原任务启动后、下一次触发前运行；若任务尚未完成，票据仍保留，完成后只执行第二条核验命令。

```bash
store="$HOME/projects/etf-research-deployment-receipts/trigger-only"
tool=reports/2026-12-17-trigger-check/retain.py
python3 -B "$tool" 2026-12-18 "$store"
python3 -B "$tool" 2026-12-18 "$store" --verify
```
