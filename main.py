import argparse
import os
from collections import Counter
from pathlib import Path

LANG = {".py":"Python", ".ts":"TypeScript", ".js":"JavaScript", ".java":"Java",
        ".cpp":"C++", ".c":"C", ".go":"Go", ".rs":"Rust", ".html":"HTML", ".css":"CSS"}
SKIP = {"node_modules", "dist", "build", "target", "venv", "__pycache__"}


def generate(root, summary):
    counts = Counter()
    for _, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]
        counts.update(LANG[Path(f).suffix] for f in files if Path(f).suffix in LANG)
    lines = ["# " + root.name, "", summary, "", "## 源码构成", ""]
    lines.extend(f"- {lang} · {n} 个文件" for lang,n in counts.most_common())
    if not counts:
        lines.append("未识别到支持的源码类型。")
    hints = {"requirements.txt":"python -m pip install -r requirements.txt",
             "main.py":"python main.py", "app.py":"python app.py",
             "package.json":"npm run", "index.html":"打开 index.html", "Cargo.toml":"cargo run"}
    commands = [f"- `{cmd}`" for f,cmd in hints.items() if (root/f).is_file()]
    if commands:
        lines += ["", "## 根据入口推测的使用方式", "", *commands]
    if (root/"LICENSE").is_file():
        lines += ["", "## 许可", "", "参见 [LICENSE](LICENSE)"]
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--summary", required=True)
    parser.add_argument("-o", type=Path)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("目录不存在")
    result = generate(args.folder.resolve(), args.summary)
    if args.o:
        try:
            with args.o.open("x", encoding="utf8") as out:
                out.write(result)
        except OSError as exc:
            parser.error(str(exc))
    else:
        print(result)
