"""기준에 못 미치는 쌍에서 한쪽 색을 1%씩 어둡게 하며, 기준을 넘는 첫 후보를 찾는다.

후보를 보여 줄 뿐이다. 어떤 색을 쓸지는 사람이 화면을 보고 정한다.
"""
import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from contrast import contrast, passes, show

AA_TEXT = Decimal("4.5")


def darken(hex_color: str, percent: int) -> str:
    """세 채널을 같은 비율로 줄인다. percent가 5면 5% 어둡게 한다."""
    keep = Decimal(100 - percent) / Decimal(100)
    parts = []
    for i in (1, 3, 5):
        value = Decimal(int(hex_color[i : i + 2], 16)) * keep
        parts.append(int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP)))
    return "#" + "".join(f"{p:02x}" for p in parts)


def first_passing(fixed: str, moving: str, threshold: Decimal) -> int:
    """moving 색을 몇 % 어둡게 하면 처음으로 기준을 넘는지 돌려준다."""
    for percent in range(101):
        if passes(contrast(fixed, darken(moving, percent)), threshold):
            return percent
    raise ValueError("어둡게 해도 기준을 넘지 못합니다")


def report(title: str, fixed: str, moving: str) -> None:
    start = first_passing(fixed, moving, AA_TEXT)
    print(f"{title}: 지금 {show(contrast(fixed, moving))}:1")
    for percent in (start - 1, start, start + 3, start + 6):
        candidate = darken(moving, percent)
        ratio = contrast(fixed, candidate)
        mark = "통과" if passes(ratio, AA_TEXT) else "미달"
        print(f"  {percent:>2}% 어둡게 -> {candidate}  {show(ratio)}:1  {mark}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("사용법: python suggest.py <테마 json>")
    light = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["light"]
    report("Primary 버튼의 바탕색 (글자는 흰색 그대로)", light["primary-foreground"], light["primary"])
    report("Muted 영역의 글자색 (바탕은 그대로)", light["muted"], light["muted-foreground"])
