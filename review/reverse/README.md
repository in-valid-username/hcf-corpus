# 倒序语料审校

- 共同基线：`645ab97e60547474e4fad1a4e1f0067f96e28022`。
- 固定清单：[`MANIFEST.tsv`](MANIFEST.tsv)，含原始路径、blob、字节数和物理行数。
- 顺序：基线仓库相对路径按 UTF-8 字节序升序排列后完全反转；文件内容仍从原始第一行顺读。
- 最新状态见 [`PROGRESS.json`](PROGRESS.json)；逐文件审校记录保存在本目录。
