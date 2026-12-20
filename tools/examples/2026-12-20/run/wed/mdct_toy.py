"""Qwen-SVG 기술 보고서 3.3절의 식 (2)와 (3)을 numpy로 옮겨 본 장난감 예제.

공식 디코더가 아니다. 소리를 "프레임마다 정수 몇 개"로 적었다가
다시 파형으로 되돌리는 과정을 숫자로 확인하려고 만들었다.
무작위 값을 쓰지 않으므로 몇 번을 돌려도 결과가 같다.
"""
import json

import numpy as np

FS = 16000  # 샘플레이트(Hz). 보고서의 예와 같다
N = 512  # 홉 길이(샘플). 창은 2N = 1024 샘플(64 ms)


def window() -> np.ndarray:
    """식 (2)의 사인 창 w[r] = sin(pi/(2N) * (r + 1/2))."""
    r = np.arange(2 * N)
    return np.sin(np.pi / (2 * N) * (r + 0.5))


def basis() -> np.ndarray:
    """식 (2)의 코사인 부분. 모양은 (N개 bin, 2N개 샘플)."""
    r = np.arange(2 * N)[None, :]
    k = np.arange(N)[:, None]
    return np.cos(np.pi / N * (r + 0.5 + N / 2) * (k + 0.5))


def analyze(x: np.ndarray) -> np.ndarray:
    """파형을 겹치는 창으로 잘라 프레임마다 N개의 계수로 바꾼다(MDCT)."""
    w, c = window(), basis()
    padded = np.concatenate([np.zeros(N), x, np.zeros(2 * N)])
    frames = (len(padded) - N) // N
    out = np.zeros((frames, N))
    for m in range(frames):
        seg = padded[m * N : m * N + 2 * N]
        out[m] = (2.0 / N) * (c @ (w * seg))  # 식 (1)의 가중치 a(m,k)에 해당
    return out


def synthesize(a: np.ndarray, length: int) -> np.ndarray:
    """계수에서 파형을 되돌린다. 창을 곱해 겹쳐 더하고, 앞의 홉 하나를 버린다."""
    w, c = window(), basis()
    y = np.zeros((a.shape[0] + 1) * N)
    for m in range(a.shape[0]):
        y[m * N : m * N + 2 * N] += w * (a[m] @ c)
    return y[N : N + length]


def quantize(a: np.ndarray, keep: int) -> tuple[np.ndarray, np.ndarray]:
    """프레임마다 큰 계수 keep개만 남기고 -9..9의 정수로 적는다(q9).

    식 (3)을 거꾸로 푼 것이다: |a| = 10^(g/20) * (|q|/9)^2
    g는 프레임에서 가장 큰 계수가 q=9가 되도록 정한 뒤 정수 dB로 올림한다.
    """
    q = np.zeros(a.shape, dtype=int)
    g = np.zeros(a.shape[0], dtype=int)
    for m in range(a.shape[0]):
        peak = np.max(np.abs(a[m]))
        if peak < 1e-9:
            continue
        g[m] = int(np.ceil(20 * np.log10(peak)))
        scale = 10 ** (g[m] / 20)
        top = np.argsort(np.abs(a[m]))[-keep:]
        vals = np.rint(9 * np.sqrt(np.abs(a[m][top]) / scale)).astype(int)
        q[m][top] = np.sign(a[m][top]).astype(int) * np.clip(vals, 0, 9)
    return q, g


def dequantize(q: np.ndarray, g: np.ndarray) -> np.ndarray:
    """식 (3): a = sgn(q) * 10^(g/20) * (|q|/9)^2."""
    return np.sign(q) * (10 ** (g[:, None] / 20)) * (np.abs(q) / 9) ** 2


def snr_db(x: np.ndarray, y: np.ndarray) -> float:
    return float(10 * np.log10(np.sum(x**2) / np.sum((x - y) ** 2)))


def make_sound() -> np.ndarray:
    """1초짜리 시험용 소리: 440 Hz와 660 Hz를 섞고 서서히 작아지게 한다."""
    t = np.arange(FS) / FS
    return (0.6 * np.sin(2 * np.pi * 440 * t) + 0.3 * np.sin(2 * np.pi * 660 * t)) * np.exp(-2.5 * t)


def main() -> None:
    x = make_sound()
    a = analyze(x)
    print(f"샘플 {len(x)}개 -> 프레임 {a.shape[0]}개 x bin {a.shape[1]}개")
    print(f"양자화 없이 되돌리기: SNR {snr_db(x, synthesize(a, len(x))):.1f} dB")
    result = {}
    for keep in (4, 8, 16):
        q, g = quantize(a, keep)
        y = synthesize(dequantize(q, g), len(x))
        stored = int(np.count_nonzero(q)) + int(np.count_nonzero(np.any(q != 0, axis=1)))
        print(f"프레임마다 {keep:2d}개만 정수로 적기: 적은 숫자 {stored:4d}개, SNR {snr_db(x, y):5.1f} dB")
        result[keep] = (q, g, y)
    q, g, y = result[8]
    m = 3
    pairs = " ".join(f"{k}:{q[m][k]}" for k in np.flatnonzero(q[m]))
    print(f'프레임 {m} (시작 {(m - 1) * N / FS:.3f}s): gainDb="{g[m]}" bins="{pairs}"')
    np.save("x.npy", x)
    np.save("y8.npy", y)
    json.dump({"frame": m, "gain": int(g[m]), "bins": {int(k): int(q[m][k]) for k in np.flatnonzero(q[m])}}, open("frame.json", "w"))


if __name__ == "__main__":
    main()
