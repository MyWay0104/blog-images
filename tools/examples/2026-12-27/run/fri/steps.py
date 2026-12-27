"""한 쌍의 색으로 명암비 계산 과정을 단계마다 출력한다."""
import sys
from decimal import Decimal

from contrast import channel, contrast, luminance, show

WEIGHTS = (("R", 1, "0.2126"), ("G", 3, "0.7152"), ("B", 5, "0.0722"))


def trace(hex_color: str) -> Decimal:
    """색 하나의 채널 값이 휘도가 되는 과정을 출력하고 휘도를 돌려준다."""
    print(hex_color)
    for name, start, weight in WEIGHTS:
        value = int(hex_color[start : start + 2], 16)
        srgb = Decimal(value) / Decimal(255)
        print(f"  {name}: {value:>3} / 255 = {srgb:.6f} -> 선형 {channel(value):.6f}  (가중치 {weight})")
    result = luminance(hex_color)
    print(f"  상대 휘도 L = {result:.6f}")
    return result


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("사용법: python steps.py <#바탕색> <#글자색>")
    la, lb = trace(sys.argv[1]), trace(sys.argv[2])
    lighter, darker = max(la, lb), min(la, lb)
    ratio = contrast(sys.argv[1], sys.argv[2])
    print(f"명암비 = ({lighter:.6f} + 0.05) / ({darker:.6f} + 0.05) = {ratio:.6f}")
    print(f"보여 줄 때는 {show(ratio)}:1")
