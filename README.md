# ReadmeCraft

离线生成 Markdown 项目介绍。根据文件扩展名、入口和依赖清单生成初稿，保留已有 README。

## 使用

`python main.py ../my-project --summary "课程笔记检索工具"` 在终端预览。加 `-o draft.md` 写入新文件。发布前核对用途、启动方式和文件名，工具不会运行目标代码。

## 测试

使用 Python 3.10+，无需第三方依赖。运行 `python -m unittest`。
