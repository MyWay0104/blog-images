"""tweakcn에서 내보낸 CSS의 색 토큰만 기존 globals.css에 옮긴다.

기존 파일은 고치지 않는다. 결과는 새 파일로 쓰고, 무엇을 바꿨는지 보고한다.
:root 와 .dark 블록 안에서, 기존 파일에 이미 있는 이름이면서 값이 색인 토큰만 바꾼다.
"""
import re
import sys
from pathlib import Path

from pydantic import BaseModel

TOKEN = re.compile(r"^\s*(--[\w-]+)\s*:\s*(.+?);\s*$", re.M)
COLOR = re.compile(r"^(oklch|oklab|hsl|rgb|lab|lch)\(.*\)$|^#[0-9a-fA-F]{3,8}$")


class BlockReport(BaseModel):
    """블록 하나(:root 또는 .dark)에서 한 일."""

    selector: str
    replaced: list[str]          # 값을 바꾼 토큰
    only_in_export: list[str]    # 내보낸 CSS에만 있어서 넣지 않은 토큰
    not_color: list[str]         # 색이 아니라서 건드리지 않은 토큰


def block_range(css: str, selector: str) -> tuple[int, int]:
    """selector 블록의 본문 범위(여는 중괄호 뒤부터 닫는 중괄호 앞까지)를 찾는다."""
    start = re.search(rf"^{re.escape(selector)}\s*\{{", css, flags=re.M)
    if start is None:
        raise ValueError(f"{selector} 블록이 없습니다")
    end = css.find("\n}", start.end())
    if end == -1:
        raise ValueError(f"{selector} 블록이 닫히지 않았습니다")
    return start.end(), end


def merge_block(base: str, export: str, selector: str) -> tuple[str, BlockReport]:
    """기존 CSS의 selector 블록에 내보낸 CSS의 색 토큰 값을 옮긴다."""
    b0, b1 = block_range(base, selector)
    e0, e1 = block_range(export, selector)
    new_values = dict(TOKEN.findall(export[e0:e1]))
    old_names = [name for name, _ in TOKEN.findall(base[b0:b1])]
    report = BlockReport(selector=selector, replaced=[], only_in_export=[], not_color=[])

    def swap(match: re.Match[str]) -> str:
        name, old = match.group(1), match.group(2)
        new = new_values.get(name)
        if new is None or new == old:
            return match.group(0)
        if not COLOR.match(new):
            report.not_color.append(name)
            return match.group(0)
        report.replaced.append(name)
        return match.group(0).replace(old, new)

    body = TOKEN.sub(swap, base[b0:b1])
    report.only_in_export = [n for n in new_values if n not in old_names]
    return base[:b0] + body + base[b1:], report


def main(base_path: str, export_path: str, out_path: str) -> None:
    base = Path(base_path).read_text(encoding="utf-8")
    export = Path(export_path).read_text(encoding="utf-8")
    merged = base
    for selector in (":root", ".dark"):
        merged, report = merge_block(merged, export, selector)
        print(f"[{selector}] 값을 바꾼 토큰 {len(report.replaced)}개")
        print(f"  넣지 않은 토큰 {len(report.only_in_export)}개 (내보낸 CSS에만 있음)")
        print("    " + ", ".join(report.only_in_export[:3]) + (" ..." if len(report.only_in_export) > 3 else ""))
        print(f"  건드리지 않은 토큰 {len(report.not_color)}개 (색이 아님)")
        print("    " + (", ".join(report.not_color) or "없음"))
    Path(out_path).write_text(merged, encoding="utf-8")
    kept = merged.count("\n") == base.count("\n")
    print(f"{out_path} 에 썼습니다. 줄 수 {base.count(chr(10))} -> {merged.count(chr(10))} (줄 수 유지: {kept})")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("사용법: python merge_tokens.py <기존 css> <내보낸 css> <결과 css>")
    main(*sys.argv[1:])
