# 户晨风语料库

为了微调 Qwen3-1.7B，我在 [Olcmyk/HuChenFeng](https://github.com/Olcmyk/HuChenFeng) 的基础上，重新校对了户晨风的直播转写和微博。这里收录的内容从 2023 年 3 月到 2025 年 9 月。

- [直播转写](live/) 按日期存放，例如 [2023 年 8 月 29 日](live/2023-08-29.md)。
- [微博存档](blog/) 按发布时间存放，例如 [2023 年 4 月 8 日 11:58](blog/2023-04-08_11-58.md)。
- [incompleted/](incompleted/) 里是几份残缺的直播稿。

## 微调数据

主分支的文本已经过两轮校对，仍有听写错误和说话人错标。我正在 [V4 分支](https://github.com/in-valid-username/hcf-corpus/tree/curation/v4-live-weibo-sft) 把不同网友的连麦拆开，逐段核对谁在说话。整理好的对话以 JSONL 格式保存。

比如，聊到一半有人送礼，户晨风常常停下来道谢，再接着回答。我把这段插话单独存下来，让前后的问答连得上。如果送礼的就是正在连麦的网友，答谢会留在对话里。口头禅、反问和连着说好几遍的感谢也尽量保留。

校对和整理用到了 GPT-6 Luna、GPT-6.1 Terra、Gemini 4 Hydrogen、Gemini 3.8 Flash 和 MiniMax M4 等模型。

## 许可

本项目新增的整理与标注采用 [CC BY-SA 4.0](LICENSE)。
