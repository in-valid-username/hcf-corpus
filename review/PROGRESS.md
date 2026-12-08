# Corpus review progress

- 分支：`corpus-review`，从基线提交 `645ab97e60547474e4fad1a4e1f0067f96e28022` 建立。
- 审校范围：`live/`、`blog/`、`incompleted/` 中所有 Markdown 文件，按仓库相对路径排序。
- 清单核对：Git tree 未截断；文件数与用户提供数值一致。合计 **1,076 份、67,130,744 字节**（`live/` 461 份，`blog/` 587 份，`incompleted/` 28 份）。差异：无。
- 本批已逐字读完：**45 份、16,238 个修改前字节、456 个原始物理行**。已读文件无读取失败。
- 全量审校状态：**未完成**。尚有 **1,031 份**未覆盖。
- 下一续接位置：`blog/2023-12-15_14-20.md`，从原始物理行 1、字符偏移 1 开始。
- 本批结果：博客短文中未见大段机械重复输出；无轮次标签可供校正。原路径与现路径相同，无改名。
- 分支已含一项正文修正提交 `7a3fb8e675fb2d2ef2114a3f986f76805efb96f4`；本进度记录将在单独提交中保存。

## 问题记录

| 类型 | 原文短引文（修改前） | 修正/范围 | 理由与相邻证据 | 置信度/状态 | 修改前链接 | 修正后链接 |
|---|---|---|---|---|---|---|
| 转写错字 | “他有很强的暴击犯罪欲望” | 第 8 行将“暴击”改为“暴力” | 同句前文为“购买了管制刀具”，后文为“且已经有了实施计划”；“暴力犯罪欲望”与语境相符，“暴击犯罪欲望”在此不通。 | 高；已修正 | [基线第 8 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-12_15-38.md#L8) | [修正提交第 8 行](https://github.com/in-valid-username/hcf-corpus/blob/7a3fb8e675fb2d2ef2114a3f986f76805efb96f4/blog/2023-11-12_15-38.md#L8) |
| 大小写候选 | “必须是nFC的” | 第 3 行，未修改 | 果汁语境下可能是常见缩写 NFC 的大小写误写；也可能是源文本原样拼写，现有上下文不足以定案。 | 中；待人工核对 | [基线第 3 行](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-06_18-27.md#L3) | 保留原文 |

## 逐文件覆盖记录

以下行号均为基线上的原始物理行号；每份文件均从第 1 行连续读到所列末行，空行计入。单行较长文件按整行读完，无部分字符偏移。

| 原路径 | 现路径 | 原始行覆盖 | 修改前字节 | 结果 |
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
| [blog/2023-11-12_15-38.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-11-12_15-38.md#L1) | blog/2023-11-12_15-38.md | 1–19 | 1045 | 一处高置信度错字，已修正 |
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
| [blog/2023-12-06_18-27.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-06_18-27.md#L1) | blog/2023-12-06_18-27.md | 1–9 | 286 | 无须修改 |
| [blog/2023-12-08_14-49.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-08_14-49.md#L1) | blog/2023-12-08_14-49.md | 1–12 | 550 | 无须修改 |
| [blog/2023-12-10_17-43.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-10_17-43.md#L1) | blog/2023-12-10_17-43.md | 1–9 | 179 | 无须修改 |
| [blog/2023-12-11_11-17.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-11_11-17.md#L1) | blog/2023-12-11_11-17.md | 1–9 | 249 | 无须修改 |
| [blog/2023-12-11_14-44.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-11_14-44.md#L1) | blog/2023-12-11_14-44.md | 1–9 | 170 | 无须修改 |
| [blog/2023-12-15_11-04.md](https://github.com/in-valid-username/hcf-corpus/blob/645ab97e60547474e4fad1a4e1f0067f96e28022/blog/2023-12-15_11-04.md#L1) | blog/2023-12-15_11-04.md | 1–9 | 194 | 无须修改 |

## 后续运行说明

先读取本文件；从“下一续接位置”继续。仍以基线文件为审校对象，对已经修正的文件只按本记录引用原文证据，不将审校分支上的行号误作原始行号。每完成一批，更新逐文件覆盖表、问题记录和续接位置，并将修改与进度提交到同一分支。
