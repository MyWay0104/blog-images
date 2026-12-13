import re
import sys

from markdown_it import MarkdownIt

RULE = re.compile(r"^ {0,3}-{3,}[ \t]*$")
FENCE = re.compile(r"^ {0,3}(```|~~~)")


def add_blank_before_rule(text: str) -> str:
    lines = text.split("\n")
    result: list[str] = []
    in_code = False
    for line in lines:
        if FENCE.match(line):
            in_code = not in_code
        is_rule = RULE.match(line) is not None and not in_code
        if is_rule and result and result[-1].strip() != "":
            result.append("")
        result.append(line)
    return "\n".join(result)


if __name__ == "__main__":
    source = open(sys.argv[1], encoding="utf-8").read()
    fixed = add_blank_before_rule(source)
    for label, text in [("고치기 전", source), ("고친 뒤", fixed)]:
        tags = re.findall(r"<(h1|h2|p|hr|pre)\b", MarkdownIt().render(text))
        print(label, "->", " ".join(tags))
