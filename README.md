基于[Olcmyk/HuChenFeng](https://github.com/Olcmyk/HuChenFeng)进一步清洗和勘误户晨风语料，目标用于LLM微调

使用了gemini3.8flash, gemini4hydrogen, gemini helium, gpt6.1terra, gpt6luna, minimax m4

按日期查看[直播](txt/live)和[微博](txt/weibo)，每段旁边都标了对应的 JSONL 文件和行号。

[连麦对话](sft) 采用 `messages` 格式，每行一段，可以直接用于对话微调。[独白](text/monologue)、[场外谢礼](text/gift)和[微博正文](text/weibo)单独存为 `text`。

`train.jsonl` 用于训练，`validation.jsonl` 用于验证，`test.jsonl` 留作测试。
