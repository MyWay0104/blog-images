"""보고서와 README에 실린 숫자를 식으로 다시 계산해 본다."""
from decimal import ROUND_HALF_UP, Decimal

FS = Decimal(16000)
N = Decimal(512)


def center_hz(k: int) -> Decimal:
    """bin k의 중심 주파수 f_k = (k + 1/2) * fs / (2N)."""
    return ((Decimal(k) + Decimal("0.5")) * FS / (2 * N)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def weight(q: int, gain_db: int) -> Decimal:
    """식 (3)의 크기 부분: 10^(g/20) * (|q|/9)^2."""
    return (Decimal(10) ** (Decimal(gain_db) / 20)) * (Decimal(abs(q)) / 9) ** 2


print("홉", (N / FS * 1000).quantize(Decimal("1")), "ms / 창", (2 * N / FS * 1000).quantize(Decimal("1")), "ms")
for k in (21, 44, 66, 27):
    print(f"bin {k:3d} -> {center_hz(k)} Hz")
ratio = weight(6, 0) / weight(3, 0)
print("q=3을 q=6으로 바꾸면 크기가", ratio.quantize(Decimal("0.01")), "배")
print("q=9, gain -20 dB의 크기:", weight(9, -20).quantize(Decimal("0.0001")))
print("샘플 73168개 =", (Decimal(73168) / FS).quantize(Decimal("0.001")), "초")
