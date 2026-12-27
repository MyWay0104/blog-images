"""causal mask가 하는 일을 숫자로 본다. 독서 노트 문장 하나, 토큰 5개.

GPT를 실행하는 것이 아니다. self-attention 한 번의 계산만 numpy로 옮겼다.
가중치는 학습한 값이 아니라 씨앗을 고정한 난수다.
mask를 씌우는 식은 OpenAI의 GPT-2 공개 코드(src/model.py)와 같은 꼴이다.
"""
import json
import sys

import numpy as np

WORDS = ["오늘은", "소설을", "읽으며", "문장을", "옮겼다"]
N, DIM = len(WORDS), 8
rng = np.random.default_rng(0)
E = rng.normal(size=(N, DIM))        # 토큰마다 숫자 8개 (임베딩 자리)
E_OTHER = rng.normal(size=DIM)       # 마지막 토큰을 "적었다"로 바꿀 때 쓸 값
WQ = rng.normal(size=(DIM, DIM))     # query를 만드는 가중치
WK = rng.normal(size=(DIM, DIM))     # key를 만드는 가중치


def softmax(x: np.ndarray) -> np.ndarray:
    """줄마다 합이 1이 되게 바꾼다."""
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def causal_mask(n: int) -> np.ndarray:
    """아래쪽 삼각형이 1인 표. i번째 줄은 0번부터 i번까지만 1이다."""
    i = np.arange(n)[:, None]
    j = np.arange(n)
    return (i >= j).astype(float)


def weights(scores: np.ndarray, use_mask: bool) -> np.ndarray:
    """점수 표를 '누가 누구를 얼마나 보는지'(줄의 합 1)로 바꾼다."""
    if use_mask:
        b = causal_mask(len(scores))
        scores = scores * b - 1e10 * (1 - b)   # 막을 칸에 아주 큰 음수를 넣는다
    return softmax(scores)


def attention(x: np.ndarray, use_mask: bool) -> tuple[np.ndarray, np.ndarray]:
    """self-attention 한 번: (보는 비율 표, 토큰별 출력)을 돌려준다."""
    scores = (x @ WQ) @ (x @ WK).T / np.sqrt(DIM)
    a = weights(scores, use_mask)
    return a, a @ x


def show(a: np.ndarray) -> None:
    print(" " * 8 + "".join(w + "  " for w in WORDS))
    for word, row in zip(WORDS, a):
        print(word + "  " + "".join(f"{v:6.2f}  " for v in row))


def main() -> None:
    result: dict[str, object] = {"words": WORDS}

    print("[1] 누가 누구를 보는가 (줄: 보는 토큰, 칸: 보이는 토큰, 줄의 합은 1)")
    for use_mask in (False, True):
        a, _ = attention(E, use_mask)
        print("mask 있음" if use_mask else "mask 없음")
        show(a)
        result["mask" if use_mask else "nomask"] = np.round(a, 2).tolist()

    print('[2] 마지막 토큰을 "옮겼다"에서 "적었다"로 바꾸면 출력이 달라지는가')
    changed = E.copy()
    changed[-1] = E_OTHER
    rows = []
    for use_mask in (False, True):
        _, before = attention(E, use_mask)
        _, after = attention(changed, use_mask)
        rows.append(np.abs(before - after).max(axis=1))
    print(" " * 8 + "mask 없음   mask 있음")
    for word, d0, d1 in zip(WORDS, rows[0], rows[1]):
        print(f"{word}  {d0:9.4f}   {d1:9.4f}")
    result["diff_nomask"] = np.round(rows[0], 4).tolist()
    result["diff_mask"] = np.round(rows[1], 4).tolist()

    print("[3] 답 베끼기: i번째 토큰이 i+1번째 토큰만 보게 점수를 주면")
    onehot = np.eye(N)                       # 토큰마다 자기 칸만 1
    scores = np.zeros((N, N))
    for i in range(N - 1):
        scores[i, i + 1] = 20.0              # 바로 다음 칸에만 큰 점수
    for use_mask in (False, True):
        out = weights(scores, use_mask) @ onehot
        guess = out.argmax(axis=1)[: N - 1]  # 위치마다 고른 토큰
        answer = np.arange(1, N)             # 정답은 바로 다음 토큰
        hit = int((guess == answer).sum())
        name = "mask 있음" if use_mask else "mask 없음"
        print(f"{name}: 다음 토큰 {N - 1}개 가운데 {hit}개 맞힘 -> " + " ".join(WORDS[g] for g in guess))
        result["hit_mask" if use_mask else "hit_nomask"] = hit

    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
