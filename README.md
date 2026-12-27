基于[Olcmyk/HuChenFeng](https://github.com/Olcmyk/HuChenFeng)进一步清洗和勘误户晨风语料，目标用于LLM微调

按日期查看 [直播](txt/live) 和 [微博](txt/weibo)。

[直播 JSONL](jsonl/live) 和 [微博 JSONL](jsonl/weibo) 与阅读稿同名。阅读稿里的 # 编号对应同一份 JSONL 的行号。

连麦（chat）用 messages 保存对话，独白（monologue）、场外谢礼（gift_event）和微博（blog）用 text 保存正文。

按 V4 留存的清洗记录估算，覆盖全部 461 场直播和 585 篇微博中的 277 篇。Orchestrator 模式的工作量计入 Gemini 4 Neon。

| 模型 | 处理量（字次） | 占比 |
| --- | ---: | ---: |
| Gemini 3.8 Flash | 5,064,244 | 9.985% |
| Gemini 4 Hydrogen | 3,068,918 | 6.051% |
| Gemini Helium | 3,790,153 | 7.473% |
| Gemini 4 Neon | 93,665 | 0.185% |
| GPT-6.1 Terra | 1,915,977 | 3.778% |
| GPT-6 Luna | 14,517,909 | 28.624% |
| GPT-6.3 Astra | 21,491,584 | 42.374% |
| MiniMax M4 | 776,077 | 1.530% |
| 合计 | 50,718,527 | 100% |
