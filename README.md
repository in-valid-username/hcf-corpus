# 户晨风语料库 · 微调数据

这个分支存放从[直播转写和微博原稿](https://github.com/in-valid-username/hcf-corpus/tree/main) 整理出来的 JSONL。直播还在逐场校对，部分说话人和换麦位置可能有误。验证集和测试集目前只收录了微博。

[直播数据](sft/train/live/) · [微博数据](sft/train/blog/) · [验证集](sft/validation/) · [测试集](sft/test/)

## 对话怎么取

每场直播一个文件，每行一条记录。做对话微调时，读取 `sft/train/live/` 中 `kind` 为 `chat` 的记录，取出 `messages`。其中 `user` 是连麦网友或对面的主播，`assistant` 是户晨风。

比如 [2023 年 8 月 29 日的第一通连麦](sft/train/live/2023-08-29.jsonl#L15)，开头两句是这样的。

> **网友**　喂你好，
>
> **户晨风**　哎你好，哎你好你好，请请讲，

这里保留了他说话时的重复。中途插播的独白和场外谢礼另存，连麦双方直接谈到送礼的内容仍留在对话里。

| `kind` | 内容 | 正文字段 |
| --- | --- | --- |
| `chat` | 同一通连麦中的连续问答 | `messages` |
| `monologue` | 独白、读评论、面向观众的发言 | `text` |
| `gift_event` | 独立的场外谢礼 | `text` |
| `blog` | 微博正文 | `text` |

## 怎样对照原稿

`source` 是原稿在主分支的路径。`refs` 记录每段话的位置，顺序为原稿行号、行内发言序号、起始字符、结束字符。前两项从 1 开始，字符位置从去掉说话人标签和首尾空白后的第 0 个字符算起，不含结束位置。

上面那句“喂你好，”的引用是 `[9, 1, 5341, 5345]`，可以在[原稿第 9 行](https://github.com/in-valid-username/hcf-corpus/blob/main/live/2023-08-29.md#L9)找到。对话里的 `refs` 与 `messages` 逐条对应，一条发言可以引用多段原文。

## 来源与许可

原始语料来自 [Olcmyk/HuChenFeng](https://github.com/Olcmyk/HuChenFeng)。本项目新增的整理与标注采用 [CC BY-SA 4.0](LICENSE)。
