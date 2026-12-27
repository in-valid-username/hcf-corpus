基于[Olcmyk/HuChenFeng](https://github.com/Olcmyk/HuChenFeng)进一步清洗和勘误户晨风语料，目标用于LLM微调

使用了gemini3.8flash, gemini4hydrogen, gemini helium, gpt6.1terra, gpt6luna, minimax m4

按日期查看 [直播](txt/live) 和 [微博](txt/weibo)。

[直播 JSONL](jsonl/live) 和 [微博 JSONL](jsonl/weibo) 与阅读稿同名。阅读稿里的 # 编号对应同一份 JSONL 的行号。

连麦（chat）用 messages 保存对话，独白（monologue）、场外谢礼（gift_event）和微博（blog）用 text 保存正文。
