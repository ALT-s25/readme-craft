# ReadmeCraft 源码实验课

## 先做一次预测

新建空目录，放一个空 main.py 和一个子目录 node_modules，在子目录放 demo.py。运行生成器，应该只统计一个 Python 文件。

## 沿着代码找答案

打开 **main.py → generate**，先找到处理输入的函数，再观察返回值。

os.walk 每轮交出当前路径、子目录和文件。dirs[:] 原地修改列表，遍历器下一轮直接跳过被排除的目录。若写成 dirs = ...，只会改变局部变量的指向。

## 动手验证

把 dirs[:] 暂改为 dirs，在同一目录再运行一次。为什么变成两个文件？恢复代码后为此场景补一个临时目录测试。

## 检查改动

在项目根目录运行 `python -m unittest`。写下预期结果、实际结果和能解释差异的那一行代码。

## 从源码自行打包

在 Windows 项目目录运行以下命令。

```powershell
python -m pip install pyinstaller==6.22.3
python -m PyInstaller --onefile --name ReadmeCraft --windowed gui.py
```

发布文件的 SHA-256 为 `ff52369524e03ce7034cbc58522b697db130f5b57f400c85895152e93f4c4530`。本地重建的二进制哈希可能不同。

## AI 请求实验

在 assistant_local.py 中看 enrich。system 定义任务，prompt 放预览内容，stream 关闭分段响应。test_ai.py 用模拟连接返回固定 JSON，只检查客户端逻辑。关闭 Ollama 后尝试解读，预览应保留。换成可用的本地模型后，核对输出是否虚构文件或命令。
