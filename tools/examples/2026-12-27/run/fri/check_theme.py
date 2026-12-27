"""테마의 색 쌍마다 명암비를 계산하고, tweakcn 화면에 표시된 값과 맞는지 본다."""
import json
import sys
from decimal import Decimal
from pathlib import Path

from pydantic import BaseModel

from contrast import contrast, passes, show

AA_TEXT = Decimal("4.5")  # 일반 글자의 기준 (WCAG 1.4.3)


class Pair(BaseModel):
    """바탕색 토큰과 그 위에 올라가는 글자색 토큰 한 쌍."""

    label: str
    background: str
    foreground: str


# tweakcn의 Contrast Checker가 보여 주는 쌍 가운데 사이드바를 뺀 여덟 쌍
PAIRS = [
    Pair(label="Base", background="background", foreground="foreground"),
    Pair(label="Card", background="card", foreground="card-foreground"),
    Pair(label="Popover", background="popover", foreground="popover-foreground"),
    Pair(label="Muted", background="muted", foreground="muted-foreground"),
    Pair(label="Primary", background="primary", foreground="primary-foreground"),
    Pair(label="Secondary", background="secondary", foreground="secondary-foreground"),
    Pair(label="Accent", background="accent", foreground="accent-foreground"),
    Pair(label="Destructive", background="destructive", foreground="destructive-foreground"),
]


def main(path: str) -> None:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for mode in ("light", "dark"):
        tokens: dict[str, str] = data[mode]
        shown: dict[str, str] = data["tweakcn_shown"][mode]
        print(f"[{mode}]")
        same, failed = 0, []
        for pair in PAIRS:
            ratio = contrast(tokens[pair.background], tokens[pair.foreground])
            mine = show(ratio)
            same += mine == shown[pair.label]
            ok = passes(ratio, AA_TEXT)
            if not ok:
                failed.append(pair.label)
            print(f"  {pair.label:<12}{mine:>6}  tweakcn {shown[pair.label]:>5}  {'통과' if ok else '미달'}")
        print(f"  tweakcn 표시값과 같은 쌍: {same}/{len(PAIRS)}")
        print(f"  4.5:1에 못 미치는 쌍: {', '.join(failed) if failed else '없음'}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("사용법: python check_theme.py <테마 json>")
    main(sys.argv[1])
