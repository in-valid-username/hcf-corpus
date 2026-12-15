# 户晨风语料库

本仓库存放直播转录、微博正文及历次审校证据。原稿保留 Markdown，训练用途的整理单独记在 [curation/v2](curation/v2/README.md)。现有原稿基线为 [3aa31df9](https://github.com/in-valid-username/hcf-corpus/tree/3aa31df902858f7adb2fcb0c75dfc84e63a0b690)。

**清洗专用分支 `curation/v2-dialogue`**　[可复制的任务提示词](curation/v2/PROMPTS.md#all) · [处理规则](curation/v2/RULES.md) · [八组工作量](curation/v2/plan/summary.tsv) · [每份原稿归属](curation/v2/plan/files.tsv)

## 目录与命名

| 位置 | 内容 | 如何使用 |
|---|---|---|
| [live](live/) | 461 场，`YYYY-MM-DD.md` 或 `YYYY-MM-DD-INC.md` | 每个非空物理行可能有多个 `户晨风：` 或 `某网友：` 标签。`-INC` 表示整场有缺失，可靠的内段仍有价值。`2023-08-xx-UNK.md` 保留未知日期 |
| [blog](blog/) | 587 篇，`YYYY-MM-DD_HH-MM.md` | 只取“微博正文”后的代码围栏。保留原换行。时间、来源和互动计数仅供追溯 |
| [incompleted](incompleted/) | 8 个不完整日期组 | 由 28 份原稿合并。参看[来源行映射](review/incompleted/source-to-final-map.csv)。默认隔离 |
| [review](review/) | 旧版审校记录和来源证据 | 记录沿用各自当年的基线和行号。排查疑点时参考，训练时排除 |
| [curation/v2/plan](curation/v2/plan/) | 固定清单、文件摘要、分页与复核线索 | 只读。源文件名及行号不随工作进度改变 |
| `curation/v2/results/A01/` 到 `A08/` | 每页一条审校记录。整稿完成后 ready 子目录生成一场一文件、一次连麦一条的 JSONL | 每个 Agent 只写自己的目录。结构标注和少量勘误可以单独回退 |

## 版本约定

- 原稿使用 UTF-8、LF。保留现有文件名、空行、说话人标签、历史转录习惯及旧审校路径。行号从 1 开始。新批次另立清单，避免让现有页号失效。
- 训练输入只能从指定清单构建。不要递归抓取全仓库 Markdown 或 JSONL，避免把旧稿、审校解释、任务提示和进度记录用于训练。
- 清洗工具、记录和成品仅提交到 `curation/v2-dialogue`，保持 `main` 不变。复现实验时固定提交号、原稿 SHA-256、阶段及导出文件摘要。v1 原始提交与 v2 工作区分开使用。
- 转录可能包含个人信息、未经核实的陈述、转述和错误归属。仅限经授权的私有环境。不得将原文放入公开日志、外部检索、公开分支或第三方在线转换工具。

## 快速查看

在仓库根目录运行以下命令。审校工具仅用 Python 3.10 或以上版本的标准库。查看、校验和导出都不会自动推送。

```bash
python3 -B curation/v2/review.py status
python3 -B curation/v2/review.py check
python3 -B curation/v2/review.py next A01 --stage all
```

`status` 各列为累计进度。`check` 校验原稿、分页、已交记录和动作格式。只有加上 `--complete --stage 阶段` 才要求达到该阶段覆盖率。格式通过仍需语义抽查。
