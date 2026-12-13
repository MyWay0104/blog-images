import subprocess
import sys

import markdown
import marko
import mistune
from markdown_it import MarkdownIt

FILES = [
    "note_stuck.md",
    "note_blank.md",
    "note_star.md",
    "note_under.md",
    "note_spaced.md",
    "note_equal.md",
    "note_one.md",
    "note_long.md",
]


def run(command, text):
    return subprocess.run(command, input=text, capture_output=True, text=True, check=True).stdout


RENDERERS = {
    "markdown-it-py": lambda text: MarkdownIt().render(text),
    "marko": lambda text: marko.convert(text),
    "mistune": lambda text: mistune.html(text),
    "Python-Markdown": lambda text: markdown.markdown(text),
    "marked": lambda text: run(["marked"], text),
    "pandoc commonmark": lambda text: run(["pandoc", "-f", "commonmark", "-t", "html"], text),
    "pandoc gfm": lambda text: run(["pandoc", "-f", "gfm", "-t", "html"], text),
    "pandoc markdown": lambda text: run(["pandoc", "-f", "markdown", "-t", "html"], text),
}

for name in FILES:
    text = open(name, encoding="utf-8").read()
    print("=====", name)
    for label, render in RENDERERS.items():
        html = render(text).strip()
        print(f"[{label}]")
        print(html)
