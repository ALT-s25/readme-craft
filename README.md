# ReadmeCraft

[下载 Windows x64 免安装版](https://github.com/ALT-s25/readme-craft/releases/download/v0.3.0/ReadmeCraft.exe) · [打开源码实验课](LESSON.md)

双击启动。请先点「浏览」选择项目目录。程序未签名。下文中 Python 安装步骤仅用于源码版。

### 可选的本地 AI

启动 Ollama 并准备本地模型，例如运行 `ollama pull qwen2.5:3b`（需要下载模型）。先运行项目分析，检查预览，填写已安装的本地模型名，点击「AI 解读」。只在确认后把预览发到 127.0.0.1:11434，结果追加到原文。请检查生成内容再保存。无需模型也可使用基础功能。

离线生成 Markdown 项目介绍。根据文件扩展名、入口和依赖清单生成初稿，保留已有 README。

## 打开桌面版

安装含 Tkinter 的 Python 3.10 或更新版本。点击仓库右上方 **Code → Download ZIP**，解压后双击 **start.cmd**。也可以在项目目录运行 `python gui.py`。

## 第一次使用

选择一个包含 main.py 的目录，填写「课程笔记工具」。点击生成初稿，检查项目名、文件数和启动命令，再另存为 draft.md。



示例输出（实际内容取决于本机）

```text
# MyProject

课程笔记工具

## 源码构成
- Python · 3 个文件
```

为什么没识别到代码？检查 LANG 字典是否包含你的文件扩展名。试着为 .kt 加入 Kotlin 映射，再运行一次。

## 代码如何工作

generate 用 os.walk 遍历目录。修改 dirs 列表能提前跳过依赖目录，Counter 按扩展名计数。发现 main.py 时会推测启动命令，程序没有执行它，也没有调用大模型。

## 使用

`python main.py ../my-project --summary "课程笔记检索工具"` 在终端预览。加 `-o draft.md` 写入新文件。发布前核对用途、启动方式和文件名，工具不会运行目标代码。

## 测试

使用 Python 3.10+，无需第三方依赖。运行 `python -m unittest`。
