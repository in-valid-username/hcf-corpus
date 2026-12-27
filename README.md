基于[Olcmyk/HuChenFeng](https://github.com/Olcmyk/HuChenFeng)进一步清洗和勘误户晨风语料，目标用于LLM微调

按日期查看 [直播](txt/live) 和 [微博](txt/weibo)。

[直播 JSONL](jsonl/live) 和 [微博 JSONL](jsonl/weibo) 与阅读稿同名。阅读稿里的 # 编号对应同一份 JSONL 的行号。

连麦（chat）用 messages 保存对话，独白（monologue）、场外谢礼（gift_event）和微博（blog）用 text 保存正文。

初稿占比按 461 场直播的原文字数估算，每段只计给最先标注的模型。微博和后续复核不计入。

| 模型 | 初标字数 | 占比 |
| --- | ---: | ---: |
| Gemini 3.8 Flash | 5,001,926 | 24.6% |
| Gemini 4 Hydrogen | 2,181,340 | 10.7% |
| Gemini Helium | 3,415,860 | 16.8% |
| GPT-6.1 Terra | 1,828,942 | 9.0% |
| GPT-6 Luna | 7,175,397 | 35.2% |
| MiniMax M4 | 674,550 | 3.3% |
| 本地补标或型号未留档 | 87,170 | 0.4% |
| 合计 | 20,365,185 | 100% |
