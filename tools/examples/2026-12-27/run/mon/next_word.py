"""독서 노트 문장으로 '다음 단어 표'를 만들고, 그 표로 문장을 이어 쓴다.

GPT가 아니다. 바로 앞 단어 하나만 보는 가장 단순한 표다.
'미리 배운 것으로 다음 조각을 하나씩 붙인다'는 뼈대만 같다.
"""
import sys
from collections import Counter, defaultdict

NOTES: list[str] = [
    "오늘은 소설을 읽고 문장을 옮겨 적었다",
    "오늘은 시집을 읽고 문장을 옮겨 적었다",
    "주말에는 소설을 읽고 문장을 옮겨 적었다",
    "어제는 수필을 읽고 느낌을 적었다",
    "그제는 수필을 읽고 느낌을 적었다",
]
END = "<끝>"


def learn(notes: list[str]) -> dict[str, Counter[str]]:
    """미리 배우기: 단어마다 '바로 뒤에 온 단어'를 센다."""
    table: dict[str, Counter[str]] = defaultdict(Counter)
    for note in notes:
        words = note.split() + [END]
        for now, nxt in zip(words, words[1:]):
            table[now][nxt] += 1
    return dict(table)


def pick(counts: Counter[str]) -> str:
    """가장 많이 나온 단어를 고른다. 횟수가 같으면 가나다순으로 앞선 것."""
    return min(counts, key=lambda w: (-counts[w], w))


def generate(table: dict[str, Counter[str]], start: str, limit: int = 12) -> list[str]:
    """만들어 내기: 표를 보고 다음 단어를 하나씩 붙인다."""
    if start not in table:
        raise ValueError(f"표에 없는 단어입니다: {start}")
    words = [start]
    while len(words) < limit:
        nxt = pick(table[words[-1]])
        if nxt == END:
            break
        words.append(nxt)
    return words


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("사용법: python next_word.py <시작 단어>")
    table = learn(NOTES)
    print(f"배운 문장 {len(NOTES)}개, 표에 있는 단어 {len(table)}개")
    words = generate(table, sys.argv[1])
    for word in words:
        ranked = sorted(table[word].items(), key=lambda x: (-x[1], x[0]))
        print(f"  {word} 다음 -> " + ", ".join(f"{w} {n}" for w, n in ranked))
    sentence = " ".join(words)
    print("만든 문장:", sentence)
    print("노트에 있던 문장인가:", sentence in NOTES)
