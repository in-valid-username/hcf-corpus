# 云端任务提示词

使用有权访问此私库的云端环境，每组一个全新的工作区。每个任务直接复制一个代码块。建议先开 A01 的试跑，确认确实可以把小批次写入私库，再开 A02 至 A08。**一个编号在任何时刻只能有一个写入者。** 平台支持定时接续时同一编号使用同一段续跑提示词，禁止同片重叠触发。

- [试跑八条](#pilot) · [重点八条](#focus) · [训练区八条](#train) · [全库八条](#all) · [质检、返工与总验收](#qa)
- 各阶段是累计上限，执行后一阶段会自动跳过已经提交的页。若要一次下达完整任务，只复制 train 或 all 下对应的八条。费用敏感时优先 pilot 和 focus。
- 确认模型、私库授权、工作区持久化、运行时长、最大费用、平台是否支持直接写 main。提示词无法代替平台的权限和调度能力。不能持久化时先暂停其他任务，防止重复付费。

<a id="pilot"></a>
## 试跑 · 每组最多 3 页

### A01 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A01 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A01 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A01/。校验后用 publish.py A01 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

### A02 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A02 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A02 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A02/。校验后用 publish.py A02 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

### A03 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A03 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A03 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A03/。校验后用 publish.py A03 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

### A04 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A04 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A04 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A04/。校验后用 publish.py A04 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

### A05 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A05 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A05 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A05/。校验后用 publish.py A05 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

### A06 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A06 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A06 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A06/。校验后用 publish.py A06 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

### A07 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A07 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A07 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A07/。校验后用 publish.py A07 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

### A08 · pilot

```text
你负责私库 in-valid-username/hcf-corpus 的 A08 分片，阶段上限 pilot。以最新 main 为起点，在独立工作区先读 curation/v2/RULES.md 并严格执行。用 review.py next A08 --stage pilot 逐页通读、判断、save，完成本组 3 页即停，已存不重做。只写 curation/v2/results/A08/。校验后用 publish.py A08 --push 普通推送 main 并核实。禁止改原稿、批量代审、强推或越权。不能直推时按操作卡私有交付并报告真实状态。汇报页号、各动作数、提交号及平台可见用量，不摘原文。
```

<a id="focus"></a>
## 重点 · 每组累计 53–55 页

### A01 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A01 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A01/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A01 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A01 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A02 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A02 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A02/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A02 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A02 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A03 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A03 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A03/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A03 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A03 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A04 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A04 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A04/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A04 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A04 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A05 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A05 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A05/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A05 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A05 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A06 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A06 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A06/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A06 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A06 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A07 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A07 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A07/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A07 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A07 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A08 · focus

```text
你负责私库 in-valid-username/hcf-corpus 的 A08 分片，累计阶段上限 focus。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A08/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A08 --stage focus，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A08 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

<a id="train"></a>
## 训练区 · 每组累计 696–698 页

### A01 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A01 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A01/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A01 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A01 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A02 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A02 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A02/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A02 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A02 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A03 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A03 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A03/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A03 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A03 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A04 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A04 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A04/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A04 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A04 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A05 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A05 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A05/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A05 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A05 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A06 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A06 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A06/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A06 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A06 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A07 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A07 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A07/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A07 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A07 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A08 · train

```text
你负责私库 in-valid-username/hcf-corpus 的 A08 分片，累计阶段上限 train。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A08/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A08 --stage train，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A08 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

<a id="all"></a>
## 全库 · 每组累计 772–774 页

### A01 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A01 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A01/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A01 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A01 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A02 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A02 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A02/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A02 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A02 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A03 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A03 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A03/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A03 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A03 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A04 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A04 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A04/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A04 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A04 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A05 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A05 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A05/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A05 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A05 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A06 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A06 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A06/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A06 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A06 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A07 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A07 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A07/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A07 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A07 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

### A08 · all

```text
你负责私库 in-valid-username/hcf-corpus 的 A08 分片，累计阶段上限 all。在独立工作区从最新 main 续跑，先读 curation/v2/RULES.md。只写 curation/v2/results/A08/。按操作卡先同步，循环执行 python3 -B curation/v2/review.py next A08 --stage all，逐页完整阅读，逐条独立判断并以相同阶段 save。只提交原文有证据的例外，不改原稿、不按正则批量代审、不补写。每 8–12 页、阶段结束或运行将到限时校验并用 python3 -B curation/v2/publish.py A08 --push 普通推送 main，核实远端后继续。无需逐批征求确认。只在该阶段 DONE、预算或运行时限将到、无法持久保存、出现同片竞争或真实阻塞时停。无直推权限按操作卡私有交付，不能强推。返回本轮页数、动作数、校验、最后及下一页、远端提交号、实际可见用量或阻塞。
```

<a id="qa"></a>
## 质检、返工与总验收

### 交叉质检

可以另开一名只读质检员，也可结束一批后让八组交换复核。A01 查 A02，依次轮换，A08 查 A01。轮换时给下方提示词补充分片与页号范围。每批都先固定要审的 main 提交号。

```text
你是户晨风语料 v2 的独立质检员。使用该私库最新 main 的只读副本，先读 curation/v2/RULES.md。运行 python3 -B curation/v2/review.py check、status 和 audit。首轮逐页复核 pilot 的 24 页。以后只复核指定批次中分配给你的 audit 页，优先看 hold、host、user、fix、高密度修改和跨页尾部的 skip，保留确定性抽中的无改动页。用 show 页号读取原文与已存动作。先独立判断原问题的有效回答终点、发言人、转场和隐私，再对比标注。特别查把有意义的短反问删掉、把读评论变为虚构提问、把后续独白挂在原问题上、把正常口语当噪声、漏掉换人、改写事实、未读却打勾。复核跨页动作时查看提示的相邻页。不得改任何文件，不得向外部服务发送原文。按页号、编号、问题等级、判据、建议动作、是否退回列出差异，避免复述个人信息。单独报抽样分母、通过页数、严重错误数、轻微错误数和需二次复核项。不能因结构校验通过就宣布内容合格。
```

### 原作者返工

```text
你是原分片的返工人。只处理我附上的本组页号和质检差异。先读 curation/v2/RULES.md，在干净独立工作区同步最新 main。用 review.py show 页号重读原段和完整已存 JSON。逐项判断，独立核实，不照抄质检意见。若要改动，保留本页其他正确动作，用 review.py revise 你的编号 页尾票号 传入完整 check 和 ops。仅改本分片对应记录。核验上下页继承关系，运行 check 后用 publish.py 你的编号 --push 提交并核实。报告每项接受或保留的理由、页号和提交号，不输出敏感原文。有分歧的数据先 hold，禁止覆盖其他人工作。
```

### 阶段总验收

```text
你负责户晨风语料库 v2 阶段验收，默认验收 focus，若任务指定其他阶段则以指定值为准。固定最新 main 的提交号，先读 curation/v2/README.md 和 RULES.md。只读执行 review.py status、check --complete --stage 指定阶段、audit 和 test_review.py。核对所有已交页的归属、完整性、原稿哈希、各类动作频率、未解决的角色与回放疑点。对照已交质检结果和返工提交，没有实际复核证据的页面不能算人工通过。按分片列缺失、异常集中、待返工与放行建议。检查 train、validation、test、quarantine 的日期归属不变。不得将任何测试或验证文字用于优化训练，不得提交导出正文或模型文件，不启动训练。输出固定提交号、阶段、通过范围、剩余风险和建议采用的下一步。
```
