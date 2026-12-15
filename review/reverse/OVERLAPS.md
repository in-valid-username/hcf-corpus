# 已知并行重叠审校

## #970 `live/2025-04-12-INC.md`

- 共同基线文件 blob：`fb1672bf25d7ed2821a4de27b45b51467f6984c1`。两个分支均有逐字覆盖 L1–L1053/EOF 的完整报告，修改前原文95,017字节、1,053个物理行；均保留 `-INC` 标记。
- 倒序记录：[逐文件报告](https://github.com/in-valid-username/hcf-corpus/blob/80f5e101fd2ff73a5d6e94c6fcbd964b19f3140e/review/reverse/970-live-2025-04-12-INC.md#L1)；正文提交 `80f5e101fd2ff73a5d6e94c6fcbd964b19f3140e`，正文 blob `7f9e19814dc0ae611797b6e8add703224744fdfc`。
- 正序记录：[逐文件报告](https://github.com/in-valid-username/hcf-corpus/blob/f37a36210acc48699d76837467ffb6f74a80a1c3/review/2025-04-12-INC.md#L1)；正文提交 `fe6f143c07df8994e4dc4c05ab698720d2413313`，正文 blob `037a2652f29382a5eae73eff9401aabb385b4600`。
- 两边都删除了基线L149的机械重复“对，”输出，也都将L895“成人化率”改为“城镇化率”。两份报告均认为全文件已覆盖。
- 两个最终正文 blob 不同。已核实的分歧包括：
  - 正序改L5“摩米”为“小米”，倒序保留原文。
  - 正序改L53“审考”为“省考”、将“记了”改“寄了”；倒序将这些保留待核。
  - 正序在L117“连之前”中补“麦”，倒序保留原文。
  - L129“切片人/切片员”两边采用不同转写。
  - 倒序改L917“裁缝人”为“遣返”；正序报告将其留待核。
- 上列是已发现的核对点，不视为完整差异清单。后续合并前应同时对照两份报告和各自正文；本倒序任务没有从正序分支摘取、重放或合并修改。


## #961 `live/2025-04-01-INC.md`

- 共同基线 blob：`e3ca363101dcf4abdfbc02bd555d3bd05742032e`；基线149,798字节、1,735个物理行。倒序已逐字覆盖L1–L1735/EOF并提交修订和逐文件报告；倒序正文提交 `90f58565c4e9010ca4505b0092728db88d14e55b`，blob `35bb9370073cb7859466c29f9a8e9e64d36598e4`。
- 正序快照 [`af13d22683eb71b539b3901c22f4c509a2686949`](https://github.com/in-valid-username/hcf-corpus/commit/af13d22683eb71b539b3901c22f4c509a2686949) 的 `review/PROGRESS.md#L21` 也确认 #961 L1–L1735/EOF 已读完；该快照未包含正序逐文件报告。正序源文件提交 `583eed8a7cde96f9dce28a21386b920ecba34d4a`，blob `73f0d505f5d94afcc08cb1ada2593782b02739f9`。截至后续远程头 [`2b42c2f45474492c034b96fc58a6bcd92ee2a51f`](https://github.com/in-valid-username/hcf-corpus/commit/2b42c2f45474492c034b96fc58a6bcd92ee2a51f)，正序当前审阅已推进到 #960 L1–L1220；该进度记录见 [`review/PROGRESS.md#L21`](https://github.com/in-valid-username/hcf-corpus/blob/2b42c2f45474492c034b96fc58a6bcd92ee2a51f/review/PROGRESS.md#L21)。
- 两个 #961 正文 blob 不同；正序相对倒序的Git差异统计为77行增加、79行删除。没有逐项核验两边修改的语义等价性；合并前须结合正序最终报告和倒序报告逐项对照，尤其核验倒序删除的末尾整轮重复与正序处理决定。
