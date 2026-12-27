"""잘 알려진 값으로 계산이 맞는지 보고, 반올림하면 통과로 보이는 경계의 색을 찾는다."""
from decimal import Decimal

from contrast import channel, contrast, luminance, passes, show

AA = Decimal("4.5")

print("[1] 휘도와 명암비의 양 끝")
print(f"  검정 #000000 의 휘도: {luminance('#000000'):.4f}")
print(f"  흰색 #ffffff 의 휘도: {luminance('#ffffff'):.4f}")
print(f"  흰색 위의 검정: {show(contrast('#ffffff', '#000000'))}:1")
print(f"  흰색 위의 흰색: {show(contrast('#ffffff', '#ffffff'))}:1")

print("[2] 흰 바탕 위의 회색 글자")
for gray in ("#767676", "#777777"):
    ratio = contrast("#ffffff", gray)
    print(f"  {gray}: {show(ratio)}:1 (반올림 전 {ratio:.6f}) -> {'통과' if passes(ratio, AA) else '미달'}")

print("[3] 반올림하면 4.50으로 보이는 색 찾기 (흰 바탕, #7676xx 가운데)")
for blue in range(256):
    color = f"#7676{blue:02x}"
    ratio = contrast("#ffffff", color)
    if Decimal("4.495") <= ratio < AA:
        print(f"  {color}: 보여 주는 값 {show(ratio)}:1, 반올림 전 {ratio:.6f} -> {'통과' if passes(ratio, AA) else '미달'}")
        break
else:
    raise SystemExit("조건에 맞는 색을 찾지 못했습니다")

print("[4] 기준값 0.04045와 예전 값 0.03928 비교")


def channel_old(value_8bit: int) -> Decimal:
    """2021년 5월 전의 정의대로 계산한다. 기준값만 0.03928로 다르다."""
    c = Decimal(value_8bit) / Decimal(255)
    if c <= Decimal("0.03928"):
        return c / Decimal("12.92")
    return ((c + Decimal("0.055")) / Decimal("1.055")) ** Decimal("2.4")


different = [value for value in range(256) if channel(value) != channel_old(value)]
print(f"  0~255 가운데 결과가 달라지는 값: {len(different)}개")
