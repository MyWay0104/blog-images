# 파일마다, 변환기마다 결과 HTML에 어떤 태그가 어떤 순서로 나왔는지만 뽑아 표로 찍는다
import re
import subprocess

import markdown
import marko
import mistune
from markdown_it import MarkdownIt

FILES = [
    ("note_stuck.md", "---"),
    ("note_blank.md", "빈 줄 + ---"),
    ("note_star.md", "***"),
    ("note_under.md", "___"),
    ("note_spaced.md", "- - -"),
    ("note_long.md", "----------"),
    ("note_one.md", "-"),
    ("note_equal.md", "==="),
]


def run(command, text):
    return subprocess.run(command, input=text, capture_output=True, text=True, check=True).stdout


RENDERERS = [
    ("markdown-it-py", lambda text: MarkdownIt().render(text)),
    ("marko", lambda text: marko.convert(text)),
    ("mistune", lambda text: mistune.html(text)),
    ("marked", lambda text: run(["marked"], text)),
    ("pandoc commonmark", lambda text: run(["pandoc", "-f", "commonmark", "-t", "html"], text)),
    ("pandoc gfm", lambda text: run(["pandoc", "-f", "gfm", "-t", "html"], text)),
    ("Python-Markdown", lambda text: markdown.markdown(text)),
    ("pandoc markdown", lambda text: run(["pandoc", "-f", "markdown", "-t", "html"], text)),
]

for label, render in RENDERERS:
    print(f"[{label}]")
    for name, mark in FILES:
        text = open(name, encoding="utf-8").read()
        tags = re.findall(r"<(h1|h2|p|hr)\b", render(text))
        print(f"  {mark:<12} {' '.join(tags)}")
