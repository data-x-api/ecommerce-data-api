# 拼多多用量估算和小批验收

## 一千万是商品号还是请求？

按 2027-01-01 公开价估算。先用 DataXAPI `describe` 核对所选接口，若单价变化先更新估算和限价。空页、查无可能收费，按回执核对。

|每月输入|实际任务|月调用|月扣费上限|
|---|---|---:|---:|
|1,000 万个去重 ID|`pinduoduo.products.subsidy.list` 每批 50 个，$0.012/批|20 万|$2,400|
|1,000 万次补贴查询|同接口每批 1–50 个不同 ID|1,000 万|$120,000|
|1,000 万页关键词搜索|`pinduoduo.products.search` 每次一页，$0.012/页|1,000 万|$120,000|

按 50 个装满时，前两行调用量相差 **50 倍**。平均一批 25 个，第一行月费翻倍。搜索页的结果数量会变，先实测每页新增的有效商品数，别把页数换算成固定商品数。补贴标记为 `false` 包括未知状态，不能据此判定商品下架。

## 本地算钱和峰值

在本目录用 Node 22+ 运行。该模块也能在浏览器里导入，不上传参数、不访问网络。输入是每轮的 `count` 与每月轮数 `refreshes`（默认 1），默认按 30 天均摊。`peakMinutes` 填全月实际可用的发送分钟数，例如每天集中一小时填 1800。`secondsPerCall` 填自己实测的单次占用秒数。

```sh
node --input-type=module -e 'import {estimate} from "./capacity.mjs"; console.log(estimate({unit:"ids", count:10000000, batchSize:50, effectivePercent:95, peakMinutes:1800, secondsPerCall:2}))'
node --input-type=module -e 'import {estimate} from "./capacity.mjs"; console.log(estimate({unit:"calls", count:10000000}))'
node --input-type=module -e 'import {estimate} from "./capacity.mjs"; console.log(estimate({unit:"pages", count:10000, effectivePerPage:8, refreshes:30}))'
```

`monthlyUsd` 是标价扣费。`paymentScenario` 从零余额出发，按示例赠额档位先充 `full` 笔 `each`，最后一笔 `last`，共付 `cashUsd`。例如整笔 $2,000 若获 20% 赠额，可用 $2,400。以实际充值界面为准。`perThousandEffectiveUsd` 按所填有效率（ID 默认 100%）或每页去重后有效数估算，无法推算时为 null。`priceBook=null` 表示内置公开价快照。

付费账户的所有 Key 共享常规 300 RPM，建议并发 10。`concurrencyNeeded` 估算平均在途数，`aboveGuidance` 只做初筛。先确认每天的峰值时间窗、其他任务的占用、可等多久、交付字段和回执要求，再用小批核对 1、2、4 并发的排队及 p95/p99。估算不保证吞吐量。

## 跑一个离线验收批次

Linux 或 macOS，Python 3.9+，仅标准库。每行一个数字字符串，保留原行号。演示数据与模拟扣费只用于验证流程。

```sh
python3 -B -m unittest -v test_batch
printf '101\n102\n101\n' > demo-ids.txt
python3 batch.py demo-ids.txt --checkpoint demo.sqlite --concurrency 2 --max-budget 0.012
python3 batch.py demo-ids.txt --checkpoint demo.sqlite --concurrency 2 --max-budget 0.012
```

第二次只读已有完成记录。SQLite 的 `batches.record` 和终端每行 JSON 保存批号、ID → 输入行号映射、UUID、首发时间、各次请求号、条数、结果、累计请求耗时（毫秒）和美元实扣。逐 ID 对齐并验证布尔值后才标 `done`。使用本地私有目录，保留数据库和同名 .lock 文件，不要共享或提交。

## 确认预算后才用真实数据

设置环境变量 `DATAXAPI_API_KEY`。换用真实 ID 文件与单独的检查点。下面命令会产生费用，最多 100 个不同 ID，两批共 $0.024。程序先核对整单上限，超过预算不发请求。只做补贴查询，搜索不在本批次里。

```sh
python3 batch.py ids.txt --checkpoint orders.sqlite --concurrency 1 --max-budget 0.024 --live --yes
```

- 中断后用同一份输入、同一个检查点、同一把 Key、原预算重跑。换文件新跑可能重新付费。并发可选 1/2/4。已发请求可能继续完成，新的批次等当前一组结束再开始。
- 429 仅在明确未扣且允许重试时按 Retry-After 等待。首发 24 小时内复用同一 UUID、参数和限价，每批最多发三次。超出窗口、次数用尽、状态不明或结果不全，先按 UUID 查 `receipt`，只读已结算结果，停止发新单。`charged=null` 表示待核，不能按零记。
- 仍有 `unknown` 时，按 UUID 或请求号核对控制台记录。若后来已结算，再用原命令恢复并校验保存的结果。无法确认时保留检查点，不删除、不换键重买。
