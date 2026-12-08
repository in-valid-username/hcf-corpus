# Corpus review progress

- 分支：`corpus-review`，从基线提交 `645ab97e60547474e4fad1a4e1f0067f96e28022` 建立。
- 审校范围：`live/`、`blog/`、`incompleted/` 下全部 Markdown，包含所有 `-inc` 大小写变体，按仓库相对路径排序。
- 清单核对：递归 Git tree 未截断；与用户提供的基线统计一致：**1,076 份、67,130,744 字节**（`live/` 461 份，`blog/` 587 份，`incompleted/` 28 份）；差异：无。
- 累计逐字读完：**145 份，修改前共 54,981 字节，1,537 个原始物理行**。覆盖文件全部从第 1 行连续读至末行，未发生读取失败。
- 全量审校状态：**未完成**。还有 **931 份**未覆盖；全语料物理行总数待全部读取后汇总。
- 下一续接位置：`blog/2024-03-04_09-58.md`，从原始物理行 1、字符偏移 1 开始。
- 当前已读部分是按排序顺序的博客文件；未见大段机械重复输出。博客没有“某网友/户晨风”轮次标签可核验，未发现需要改名的文件。
- 已推送到本分支的正文修正提交：`7a3fb8e675fb2d2ef2114a3f986f76805efb96f4`、`cf516977026cd2df3d3c79d2ebd0cd50a3f6c66d`、`ffa58bfadf9114f0d4b0a07ee7be88f62af6d579`、`c51219e8393479d30513e56693d20b92d89de483`、`deeeca6d412d59d9dea72e8fcb5856e0133958cd`。

## 问题记录

| 类型 | 原文短引文（修改前） | 修正/范围 | 理由与相邻证据 | 置信度/状态 | 修改前链接 | 修正后链接 |
|---|---|---|---|---|---|---|
| 转写错字 | “很强的暴击犯罪欲望” | 第 8 行“暴击”改为“暴力” | 同句相邻内容是“购买了管制刀具”及“且已经有了实施计划”；“暴力犯罪欲望”符合语境，“暴击犯罪欲望”在此不通。 | 高；已修正 | [基线第 8 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-12_15-38.md#L8) | [修正提交](https://github.com/in-valid-username/hcf-corpus/blob/7a3fb8e675fb2d2ef2114a3f986f76805efb96f4/blog/2023-11-12_15-38.md#L8) |
| 用字错误 | “在成都共渡圣诞” | 第 3 行“共渡”改为“共度” | “共度圣诞”是“在成都共度圣诞”的正确搭配；属明确同音字误用。 | 高；已修正 | [基线第 3 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-21_09-26.md#L3) | [修正提交](https://github.com/in-valid-username/hcf-corpus/blob/cf516977026cd2df3d3c79d2ebd0cd50a3f6c66d/blog/2023-12-21_09-26.md#L3) |
| 用字错误 | “我能负担的起的” | 第 6 行“的”改为“得” | 固定结构为“负担得起”；这里只改正同音助词。 | 高；已修正 | [基线第 6 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-31_00-09.md#L6) | [修正提交](https://github.com/in-valid-username/hcf-corpus/blob/ffa58bfadf9114f0d4b0a07ee7be88f62af6d579/blog/2024-01-31_00-09.md#L6) |
| 用字错误 | “机器采购成本不正常的高” | 第 7 行“的”改为“地” | “地”作状语标记修饰形容词“高”；修正语法用字，不改变原意。 | 高；已修正 | [基线第 7 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-26_09-33.md#L7) | [修正提交](https://github.com/in-valid-username/hcf-corpus/blob/c51219e8393479d30513e56693d20b92d89de483/blog/2024-01-26_09-33.md#L7) |
| 用字错误 | “尽可能高效的运送更多的人” | 第 7 行“的”改为“地” | “地”作状语标记修饰“运送”；修正语法用字，不改变原意。 | 高；已修正 | [基线第 7 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-26_19-02.md#L7) | [修正提交](https://github.com/in-valid-username/hcf-corpus/blob/deeeca6d412d59d9dea72e8fcb5856e0133958cd/blog/2024-02-26_19-02.md#L7) |
| 大小写候选 | “必须是nFC的” | 第 3 行，未修改 | 果汁语境下可能是缩写 NFC 的大小写误写；也可能是源文本原样拼写，现有上下文不足以定案。 | 中；待人工核对 | [基线第 3 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-06_18-27.md#L3) | 保留原文 |

## 逐文件覆盖记录

以下行号均为基线上的原始物理行号；每份文件均从第 1 行连续读到所列末行，空行计入。单行较长文件按整行读完，无部分字符偏移。修改前字节数来自基线 Git tree。

| 原路径（基线链接） | 现路径 | 原始行覆盖 | 修改前字节 | 结果 |
|---|---|---:|---:|---|
| [blog/2023-04-08_11-58.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-04-08_11-58.md#L1) | blog/2023-04-08_11-58.md | 1–9 | 180 | 无须修改 |
| [blog/2023-08-11_09-07.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-08-11_09-07.md#L1) | blog/2023-08-11_09-07.md | 1–11 | 466 | 无须修改 |
| [blog/2023-08-12_14-02.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-08-12_14-02.md#L1) | blog/2023-08-12_14-02.md | 1–9 | 203 | 无须修改 |
| [blog/2023-08-12_16-54.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-08-12_16-54.md#L1) | blog/2023-08-12_16-54.md | 1–9 | 317 | 无须修改 |
| [blog/2023-08-14_14-02.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-08-14_14-02.md#L1) | blog/2023-08-14_14-02.md | 1–9 | 204 | 无须修改 |
| [blog/2023-08-27_15-53.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-08-27_15-53.md#L1) | blog/2023-08-27_15-53.md | 1–12 | 740 | 无须修改 |
| [blog/2023-08-29_10-23.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-08-29_10-23.md#L1) | blog/2023-08-29_10-23.md | 1–9 | 313 | 无须修改 |
| [blog/2023-09-02_08-35.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-09-02_08-35.md#L1) | blog/2023-09-02_08-35.md | 1–9 | 339 | 无须修改 |
| [blog/2023-09-03_07-30.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-09-03_07-30.md#L1) | blog/2023-09-03_07-30.md | 1–9 | 338 | 无须修改 |
| [blog/2023-09-15_16-16.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-09-15_16-16.md#L1) | blog/2023-09-15_16-16.md | 1–9 | 186 | 无须修改 |
| [blog/2023-09-16_13-08.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-09-16_13-08.md#L1) | blog/2023-09-16_13-08.md | 1–9 | 216 | 无须修改 |
| [blog/2023-09-28_13-49.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-09-28_13-49.md#L1) | blog/2023-09-28_13-49.md | 1–9 | 243 | 无须修改 |
| [blog/2023-10-02_00-06.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-02_00-06.md#L1) | blog/2023-10-02_00-06.md | 1–9 | 164 | 无须修改 |
| [blog/2023-10-07_19-41.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-07_19-41.md#L1) | blog/2023-10-07_19-41.md | 1–9 | 165 | 无须修改 |
| [blog/2023-10-13_12-46.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-13_12-46.md#L1) | blog/2023-10-13_12-46.md | 1–9 | 260 | 无须修改 |
| [blog/2023-10-17_09-14.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-17_09-14.md#L1) | blog/2023-10-17_09-14.md | 1–10 | 413 | 无须修改 |
| [blog/2023-10-19_11-25.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-19_11-25.md#L1) | blog/2023-10-19_11-25.md | 1–16 | 1090 | 无须修改 |
| [blog/2023-10-20_09-39.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-20_09-39.md#L1) | blog/2023-10-20_09-39.md | 1–9 | 279 | 无须修改 |
| [blog/2023-10-20_17-39.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-20_17-39.md#L1) | blog/2023-10-20_17-39.md | 1–9 | 162 | 无须修改 |
| [blog/2023-10-21_10-36.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-21_10-36.md#L1) | blog/2023-10-21_10-36.md | 1–13 | 580 | 无须修改 |
| [blog/2023-10-27_21-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-27_21-19.md#L1) | blog/2023-10-27_21-19.md | 1–9 | 446 | 无须修改 |
| [blog/2023-10-28_12-03.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-28_12-03.md#L1) | blog/2023-10-28_12-03.md | 1–9 | 177 | 无须修改 |
| [blog/2023-10-30_18-08.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-10-30_18-08.md#L1) | blog/2023-10-30_18-08.md | 1–14 | 613 | 无须修改 |
| [blog/2023-11-10_17-30.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-10_17-30.md#L1) | blog/2023-11-10_17-30.md | 1–12 | 688 | 无须修改 |
| [blog/2023-11-11_11-09.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-11_11-09.md#L1) | blog/2023-11-11_11-09.md | 1–11 | 455 | 无须修改 |
| [blog/2023-11-11_18-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-11_18-19.md#L1) | blog/2023-11-11_18-19.md | 1–9 | 172 | 无须修改 |
| [blog/2023-11-12_15-38.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-12_15-38.md#L1) | blog/2023-11-12_15-38.md | 1–19 | 1045 | 已修正 1 处（第 8 行） |
| [blog/2023-11-14_17-10.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-14_17-10.md#L1) | blog/2023-11-14_17-10.md | 1–9 | 375 | 无须修改 |
| [blog/2023-11-14_18-38.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-14_18-38.md#L1) | blog/2023-11-14_18-38.md | 1–10 | 344 | 无须修改 |
| [blog/2023-11-16_23-08.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-16_23-08.md#L1) | blog/2023-11-16_23-08.md | 1–9 | 175 | 无须修改 |
| [blog/2023-11-17_00-06.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-17_00-06.md#L1) | blog/2023-11-17_00-06.md | 1–9 | 202 | 无须修改 |
| [blog/2023-11-22_20-12.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-22_20-12.md#L1) | blog/2023-11-22_20-12.md | 1–9 | 166 | 无须修改 |
| [blog/2023-11-29_10-12.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-29_10-12.md#L1) | blog/2023-11-29_10-12.md | 1–11 | 456 | 无须修改 |
| [blog/2023-12-01_21-00.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-01_21-00.md#L1) | blog/2023-12-01_21-00.md | 1–9 | 187 | 无须修改 |
| [blog/2023-12-04_11-31.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-04_11-31.md#L1) | blog/2023-12-04_11-31.md | 1–9 | 221 | 无须修改 |
| [blog/2023-12-04_14-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-04_14-19.md#L1) | blog/2023-12-04_14-19.md | 1–11 | 373 | 无须修改 |
| [blog/2023-12-05_10-58.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-05_10-58.md#L1) | blog/2023-12-05_10-58.md | 1–9 | 322 | 无须修改 |
| [blog/2023-12-06_16-13.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-06_16-13.md#L1) | blog/2023-12-06_16-13.md | 1–11 | 493 | 无须修改 |
| [blog/2023-12-06_18-22.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-06_18-22.md#L1) | blog/2023-12-06_18-22.md | 1–13 | 842 | 无须修改 |
| [blog/2023-12-06_18-27.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-06_18-27.md#L1) | blog/2023-12-06_18-27.md | 1–9 | 286 | 存在大小写候选（第 3 行），待核对 |
| [blog/2023-12-08_14-49.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-08_14-49.md#L1) | blog/2023-12-08_14-49.md | 1–12 | 550 | 无须修改 |
| [blog/2023-12-10_17-43.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-10_17-43.md#L1) | blog/2023-12-10_17-43.md | 1–9 | 179 | 无须修改 |
| [blog/2023-12-11_11-17.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-11_11-17.md#L1) | blog/2023-12-11_11-17.md | 1–9 | 249 | 无须修改 |
| [blog/2023-12-11_14-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-11_14-44.md#L1) | blog/2023-12-11_14-44.md | 1–9 | 170 | 无须修改 |
| [blog/2023-12-15_11-04.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-15_11-04.md#L1) | blog/2023-12-15_11-04.md | 1–9 | 194 | 无须修改 |
| [blog/2023-12-15_14-20.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-15_14-20.md#L1) | blog/2023-12-15_14-20.md | 1–10 | 496 | 无须修改 |
| [blog/2023-12-15_14-39.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-15_14-39.md#L1) | blog/2023-12-15_14-39.md | 1–9 | 279 | 无须修改 |
| [blog/2023-12-15_15-46.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-15_15-46.md#L1) | blog/2023-12-15_15-46.md | 1–9 | 369 | 无须修改 |
| [blog/2023-12-15_21-58.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-15_21-58.md#L1) | blog/2023-12-15_21-58.md | 1–11 | 647 | 无须修改 |
| [blog/2023-12-17_15-16.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-17_15-16.md#L1) | blog/2023-12-17_15-16.md | 1–9 | 242 | 无须修改 |
| [blog/2023-12-17_22-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-17_22-44.md#L1) | blog/2023-12-17_22-44.md | 1–9 | 197 | 无须修改 |
| [blog/2023-12-19_15-52.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-19_15-52.md#L1) | blog/2023-12-19_15-52.md | 1–10 | 431 | 无须修改 |
| [blog/2023-12-20_18-37.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-20_18-37.md#L1) | blog/2023-12-20_18-37.md | 1–11 | 771 | 无须修改 |
| [blog/2023-12-21_09-26.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-21_09-26.md#L1) | blog/2023-12-21_09-26.md | 1–9 | 220 | 已修正 1 处（第 3 行） |
| [blog/2023-12-21_11-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-21_11-44.md#L1) | blog/2023-12-21_11-44.md | 1–9 | 344 | 无须修改 |
| [blog/2023-12-21_16-27.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-21_16-27.md#L1) | blog/2023-12-21_16-27.md | 1–9 | 245 | 无须修改 |
| [blog/2023-12-21_17-52.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-21_17-52.md#L1) | blog/2023-12-21_17-52.md | 1–9 | 241 | 无须修改 |
| [blog/2023-12-22_17-56.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-22_17-56.md#L1) | blog/2023-12-22_17-56.md | 1–9 | 182 | 无须修改 |
| [blog/2023-12-23_10-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-23_10-19.md#L1) | blog/2023-12-23_10-19.md | 1–9 | 250 | 无须修改 |
| [blog/2023-12-25_14-24.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-25_14-24.md#L1) | blog/2023-12-25_14-24.md | 1–9 | 202 | 无须修改 |
| [blog/2023-12-25_18-09.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-25_18-09.md#L1) | blog/2023-12-25_18-09.md | 1–11 | 515 | 无须修改 |
| [blog/2023-12-26_14-42.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-26_14-42.md#L1) | blog/2023-12-26_14-42.md | 1–9 | 216 | 无须修改 |
| [blog/2023-12-28_14-59.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-28_14-59.md#L1) | blog/2023-12-28_14-59.md | 1–9 | 229 | 无须修改 |
| [blog/2023-12-28_15-03.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-28_15-03.md#L1) | blog/2023-12-28_15-03.md | 1–9 | 309 | 无须修改 |
| [blog/2023-12-28_18-26.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-28_18-26.md#L1) | blog/2023-12-28_18-26.md | 1–12 | 675 | 无须修改 |
| [blog/2023-12-29_18-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-29_18-19.md#L1) | blog/2023-12-29_18-19.md | 1–9 | 166 | 无须修改 |
| [blog/2023-12-30_10-58.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-30_10-58.md#L1) | blog/2023-12-30_10-58.md | 1–9 | 304 | 无须修改 |
| [blog/2023-12-30_12-28.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-30_12-28.md#L1) | blog/2023-12-30_12-28.md | 1–9 | 312 | 无须修改 |
| [blog/2023-12-30_15-59.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-30_15-59.md#L1) | blog/2023-12-30_15-59.md | 1–10 | 421 | 无须修改 |
| [blog/2024-01-01_12-16.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-01_12-16.md#L1) | blog/2024-01-01_12-16.md | 1–10 | 316 | 无须修改 |
| [blog/2024-01-02_13-43.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-02_13-43.md#L1) | blog/2024-01-02_13-43.md | 1–9 | 229 | 无须修改 |
| [blog/2024-01-03_09-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-03_09-44.md#L1) | blog/2024-01-03_09-44.md | 1–9 | 267 | 无须修改 |
| [blog/2024-01-03_16-05.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-03_16-05.md#L1) | blog/2024-01-03_16-05.md | 1–9 | 306 | 无须修改 |
| [blog/2024-01-03_20-36.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-03_20-36.md#L1) | blog/2024-01-03_20-36.md | 1–15 | 727 | 无须修改 |
| [blog/2024-01-04_18-27.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-04_18-27.md#L1) | blog/2024-01-04_18-27.md | 1–11 | 381 | 无须修改 |
| [blog/2024-01-04_19-37.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-04_19-37.md#L1) | blog/2024-01-04_19-37.md | 1–9 | 218 | 无须修改 |
| [blog/2024-01-04_20-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-04_20-19.md#L1) | blog/2024-01-04_20-19.md | 1–16 | 950 | 无须修改 |
| [blog/2024-01-05_09-55.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-05_09-55.md#L1) | blog/2024-01-05_09-55.md | 1–13 | 525 | 无须修改 |
| [blog/2024-01-05_13-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-05_13-19.md#L1) | blog/2024-01-05_13-19.md | 1–9 | 306 | 无须修改 |
| [blog/2024-01-06_15-38.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-06_15-38.md#L1) | blog/2024-01-06_15-38.md | 1–12 | 194 | 无须修改 |
| [blog/2024-01-06_19-41.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-06_19-41.md#L1) | blog/2024-01-06_19-41.md | 1–13 | 216 | 无须修改 |
| [blog/2024-01-10_11-18.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-10_11-18.md#L1) | blog/2024-01-10_11-18.md | 1–9 | 199 | 无须修改 |
| [blog/2024-01-13_16-40.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-13_16-40.md#L1) | blog/2024-01-13_16-40.md | 1–9 | 777 | 无须修改 |
| [blog/2024-01-14_00-49.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-14_00-49.md#L1) | blog/2024-01-14_00-49.md | 1–9 | 276 | 无须修改 |
| [blog/2024-01-14_16-25.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-14_16-25.md#L1) | blog/2024-01-14_16-25.md | 1–9 | 212 | 无须修改 |
| [blog/2024-01-15_13-16.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-15_13-16.md#L1) | blog/2024-01-15_13-16.md | 1–9 | 186 | 无须修改 |
| [blog/2024-01-16_14-43.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-16_14-43.md#L1) | blog/2024-01-16_14-43.md | 1–11 | 381 | 无须修改 |
| [blog/2024-01-17_17-33.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-17_17-33.md#L1) | blog/2024-01-17_17-33.md | 1–10 | 271 | 无须修改 |
| [blog/2024-01-18_09-11.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-18_09-11.md#L1) | blog/2024-01-18_09-11.md | 1–9 | 284 | 无须修改 |
| [blog/2024-01-18_12-24.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-18_12-24.md#L1) | blog/2024-01-18_12-24.md | 1–16 | 275 | 无须修改 |
| [blog/2024-01-18_20-07.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-18_20-07.md#L1) | blog/2024-01-18_20-07.md | 1–9 | 850 | 无须修改 |
| [blog/2024-01-19_12-27.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-19_12-27.md#L1) | blog/2024-01-19_12-27.md | 1–11 | 193 | 无须修改 |
| [blog/2024-01-21_11-51.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-21_11-51.md#L1) | blog/2024-01-21_11-51.md | 1–9 | 446 | 无须修改 |
| [blog/2024-01-24_09-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-24_09-44.md#L1) | blog/2024-01-24_09-44.md | 1–9 | 211 | 无须修改 |
| [blog/2024-01-24_11-47.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-24_11-47.md#L1) | blog/2024-01-24_11-47.md | 1–14 | 450 | 无须修改 |
| [blog/2024-01-24_11-51.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-24_11-51.md#L1) | blog/2024-01-24_11-51.md | 1–15 | 717 | 无须修改 |
| [blog/2024-01-25_16-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-25_16-44.md#L1) | blog/2024-01-25_16-44.md | 1–9 | 254 | 无须修改 |
| [blog/2024-01-26_09-33.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-26_09-33.md#L1) | blog/2024-01-26_09-33.md | 1–14 | 650 | 已修正 1 处（第 7 行） |
| [blog/2024-01-27_13-36.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-27_13-36.md#L1) | blog/2024-01-27_13-36.md | 1–9 | 273 | 无须修改 |
| [blog/2024-01-27_16-49.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-27_16-49.md#L1) | blog/2024-01-27_16-49.md | 1–16 | 753 | 无须修改 |
| [blog/2024-01-29_14-21.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-29_14-21.md#L1) | blog/2024-01-29_14-21.md | 1–9 | 199 | 无须修改 |
| [blog/2024-01-29_17-25.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-29_17-25.md#L1) | blog/2024-01-29_17-25.md | 1–12 | 311 | 无须修改 |
| [blog/2024-01-29_17-30.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-29_17-30.md#L1) | blog/2024-01-29_17-30.md | 1–13 | 680 | 无须修改 |
| [blog/2024-01-30_09-02.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-30_09-02.md#L1) | blog/2024-01-30_09-02.md | 1–9 | 243 | 无须修改 |
| [blog/2024-01-30_12-35.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-30_12-35.md#L1) | blog/2024-01-30_12-35.md | 1–9 | 201 | 无须修改 |
| [blog/2024-01-30_13-15.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-30_13-15.md#L1) | blog/2024-01-30_13-15.md | 1–14 | 440 | 无须修改 |
| [blog/2024-01-31_00-09.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-31_00-09.md#L1) | blog/2024-01-31_00-09.md | 1–14 | 587 | 已修正 1 处（第 6 行） |
| [blog/2024-01-31_10-52.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-31_10-52.md#L1) | blog/2024-01-31_10-52.md | 1–9 | 251 | 无须修改 |
| [blog/2024-01-31_13-34.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-01-31_13-34.md#L1) | blog/2024-01-31_13-34.md | 1–15 | 668 | 无须修改 |
| [blog/2024-02-01_09-15.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-01_09-15.md#L1) | blog/2024-02-01_09-15.md | 1–9 | 292 | 无须修改 |
| [blog/2024-02-01_21-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-01_21-44.md#L1) | blog/2024-02-01_21-44.md | 1–9 | 210 | 无须修改 |
| [blog/2024-02-02_10-06.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-02_10-06.md#L1) | blog/2024-02-02_10-06.md | 1–19 | 1257 | 无须修改 |
| [blog/2024-02-03_18-17.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-03_18-17.md#L1) | blog/2024-02-03_18-17.md | 1–9 | 182 | 无须修改 |
| [blog/2024-02-04_13-43.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-04_13-43.md#L1) | blog/2024-02-04_13-43.md | 1–13 | 545 | 无须修改 |
| [blog/2024-02-04_17-42.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-04_17-42.md#L1) | blog/2024-02-04_17-42.md | 1–14 | 596 | 无须修改 |
| [blog/2024-02-05_15-13.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-05_15-13.md#L1) | blog/2024-02-05_15-13.md | 1–12 | 336 | 无须修改 |
| [blog/2024-02-06_09-19.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-06_09-19.md#L1) | blog/2024-02-06_09-19.md | 1–9 | 202 | 无须修改 |
| [blog/2024-02-08_01-06.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-08_01-06.md#L1) | blog/2024-02-08_01-06.md | 1–17 | 650 | 无须修改 |
| [blog/2024-02-09_09-50.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-09_09-50.md#L1) | blog/2024-02-09_09-50.md | 1–9 | 200 | 无须修改 |
| [blog/2024-02-10_11-16.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-10_11-16.md#L1) | blog/2024-02-10_11-16.md | 1–9 | 293 | 无须修改 |
| [blog/2024-02-11_10-46.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-11_10-46.md#L1) | blog/2024-02-11_10-46.md | 1–10 | 332 | 无须修改 |
| [blog/2024-02-12_09-47.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-12_09-47.md#L1) | blog/2024-02-12_09-47.md | 1–11 | 279 | 无须修改 |
| [blog/2024-02-13_09-03.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-13_09-03.md#L1) | blog/2024-02-13_09-03.md | 1–9 | 237 | 无须修改 |
| [blog/2024-02-14_12-04.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-14_12-04.md#L1) | blog/2024-02-14_12-04.md | 1–10 | 302 | 无须修改 |
| [blog/2024-02-14_12-27.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-14_12-27.md#L1) | blog/2024-02-14_12-27.md | 1–14 | 725 | 无须修改 |
| [blog/2024-02-14_20-28.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-14_20-28.md#L1) | blog/2024-02-14_20-28.md | 1–10 | 289 | 无须修改 |
| [blog/2024-02-15_18-39.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-15_18-39.md#L1) | blog/2024-02-15_18-39.md | 1–12 | 552 | 无须修改 |
| [blog/2024-02-16_12-16.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-16_12-16.md#L1) | blog/2024-02-16_12-16.md | 1–9 | 248 | 无须修改 |
| [blog/2024-02-17_18-37.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-17_18-37.md#L1) | blog/2024-02-17_18-37.md | 1–14 | 573 | 无须修改 |
| [blog/2024-02-19_13-46.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-19_13-46.md#L1) | blog/2024-02-19_13-46.md | 1–14 | 482 | 无须修改 |
| [blog/2024-02-19_17-12.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-19_17-12.md#L1) | blog/2024-02-19_17-12.md | 1–10 | 196 | 无须修改 |
| [blog/2024-02-21_10-06.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-21_10-06.md#L1) | blog/2024-02-21_10-06.md | 1–9 | 181 | 无须修改 |
| [blog/2024-02-21_18-58.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-21_18-58.md#L1) | blog/2024-02-21_18-58.md | 1–9 | 238 | 无须修改 |
| [blog/2024-02-22_17-07.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-22_17-07.md#L1) | blog/2024-02-22_17-07.md | 1–14 | 441 | 无须修改 |
| [blog/2024-02-23_17-48.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-23_17-48.md#L1) | blog/2024-02-23_17-48.md | 1–9 | 223 | 无须修改 |
| [blog/2024-02-26_09-54.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-26_09-54.md#L1) | blog/2024-02-26_09-54.md | 1–10 | 258 | 无须修改 |
| [blog/2024-02-26_15-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-26_15-44.md#L1) | blog/2024-02-26_15-44.md | 1–9 | 244 | 无须修改 |
| [blog/2024-02-26_19-02.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-26_19-02.md#L1) | blog/2024-02-26_19-02.md | 1–14 | 690 | 已修正 1 处（第 7 行） |
| [blog/2024-02-26_19-03.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-26_19-03.md#L1) | blog/2024-02-26_19-03.md | 1–9 | 255 | 无须修改 |
| [blog/2024-02-27_22-21.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-27_22-21.md#L1) | blog/2024-02-27_22-21.md | 1–11 | 426 | 无须修改 |
| [blog/2024-02-27_22-39.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-27_22-39.md#L1) | blog/2024-02-27_22-39.md | 1–19 | 1136 | 无须修改 |
| [blog/2024-02-29_16-46.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-02-29_16-46.md#L1) | blog/2024-02-29_16-46.md | 1–9 | 198 | 无须修改 |
| [blog/2024-03-01_13-37.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-03-01_13-37.md#L1) | blog/2024-03-01_13-37.md | 1–16 | 779 | 无须修改 |
| [blog/2024-03-02_15-25.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-03-02_15-25.md#L1) | blog/2024-03-02_15-25.md | 1–9 | 264 | 无须修改 |
| [blog/2024-03-03_20-12.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2024-03-03_20-12.md#L1) | blog/2024-03-03_20-12.md | 1–9 | 296 | 无须修改 |

## 后续运行说明

先读取本文件；从“下一续接位置”继续。所有行号和引文均以基线提交为准。每完成一批，更新逐文件覆盖表、问题记录及续接位置，并将正文修改与进度提交推送到同一分支。
