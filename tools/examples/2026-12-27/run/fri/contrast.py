"""WCAG 2.2의 정의대로 두 색의 명암비(contrast ratio)를 계산한다.

계산은 Decimal로 한다. 통과 여부는 반올림하지 않은 값으로 판정하고,
화면에 보여 줄 때만 소수 둘째 자리로 반올림한다.
"""
import sys
from decimal import ROUND_HALF_UP, Decimal, getcontext

getcontext().prec = 28  # Decimal 계산에 쓸 유효 숫자 자릿수


def channel(value_8bit: int) -> Decimal:
    """0~255 값 하나를 WCAG 정의의 선형 값(R, G, B)으로 바꾼다."""
    c = Decimal(value_8bit) / Decimal(255)
    if c <= Decimal("0.04045"):
        return c / Decimal("12.92")
    return ((c + Decimal("0.055")) / Decimal("1.055")) ** Decimal("2.4")


def luminance(hex_color: str) -> Decimal:
    """#rrggbb 색의 상대 휘도(relative luminance). 0이 검정, 1이 흰색이다."""
    if len(hex_color) != 7 or not hex_color.startswith("#"):
        raise ValueError(f"#rrggbb 꼴이 아닙니다: {hex_color}")
    r, g, b = (int(hex_color[i : i + 2], 16) for i in (1, 3, 5))
    return Decimal("0.2126") * channel(r) + Decimal("0.7152") * channel(g) + Decimal("0.0722") * channel(b)


def contrast(color_a: str, color_b: str) -> Decimal:
    """두 색의 명암비. 밝은 쪽의 휘도가 분자로 간다."""
    la, lb = luminance(color_a), luminance(color_b)
    lighter, darker = max(la, lb), min(la, lb)
    return (lighter + Decimal("0.05")) / (darker + Decimal("0.05"))


def show(ratio: Decimal) -> str:
    """보여 줄 때만 소수 둘째 자리로 반올림한다(사사오입)."""
    return str(ratio.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def passes(ratio: Decimal, threshold: Decimal) -> bool:
    """통과 여부는 반올림하지 않은 값으로 본다."""
    return ratio >= threshold


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("사용법: python contrast.py <#바탕색> <#글자색>")
    ratio = contrast(sys.argv[1], sys.argv[2])
    print(f"{sys.argv[1]} 위의 {sys.argv[2]}: {show(ratio)}:1 (반올림 전 {ratio:.6f})")
    for label, threshold in (("일반 글자 4.5:1", Decimal("4.5")), ("큰 글자 3:1", Decimal("3"))):
        print(f"  {label}: {'통과' if passes(ratio, threshold) else '미달'}")
