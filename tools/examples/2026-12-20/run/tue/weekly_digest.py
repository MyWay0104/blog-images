"""독서 노트(notes.csv)에서 한 주 요약(digest.md)을 만든다.

같은 입력이면 항상 같은 결과가 나오게 만든 예제다.
현재 시각이나 무작위 값을 쓰지 않고, 기간은 인자로 받는다.
"""
import csv
import hashlib
import sys
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from statistics import median

from pydantic import BaseModel


class Note(BaseModel):
    """독서 노트 한 줄."""

    day: date
    book: str
    pages: int
    memo: str


def load_notes(path: Path) -> list[Note]:
    """CSV를 읽어 Note 목록으로 바꾼다. 형식이 틀리면 pydantic이 오류를 낸다."""
    with path.open(encoding="utf-8", newline="") as f:
        return [Note(**row) for row in csv.DictReader(f)]


def one_decimal(value: Decimal) -> Decimal:
    """소수 첫째 자리까지, 반올림 방식은 ROUND_HALF_UP으로 고정한다."""
    return value.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def build_digest(notes: list[Note], start: date, end: date) -> str:
    """기간 안의 노트로 요약 글을 만든다. 노트가 없으면 오류로 끝낸다."""
    week = [n for n in notes if start <= n.day <= end]
    if not week:
        raise ValueError(f"{start} ~ {end} 사이의 노트가 없습니다")
    pages = [n.pages for n in week]
    mean = one_decimal(Decimal(sum(pages)) / Decimal(len(pages)))
    mid = one_decimal(Decimal(str(median(pages))))
    lines = [
        f"# 독서 노트 요약 {start} ~ {end}",
        "",
        f"- 기록 {len(week)}건, 읽은 쪽수 {sum(pages)}쪽",
        f"- 한 번에 평균 {mean}쪽, 중앙값 {mid}쪽",
        "",
    ]
    by_book: dict[str, list[Note]] = {}
    for n in sorted(week, key=lambda n: (n.book, n.day)):
        by_book.setdefault(n.book, []).append(n)
    for book, items in by_book.items():
        lines.append(f"## {book} ({sum(i.pages for i in items)}쪽)")
        lines.extend(f"- {i.day} {i.memo}" for i in items)
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str]) -> None:
    src, start, end, out = Path(argv[1]), date.fromisoformat(argv[2]), date.fromisoformat(argv[3]), Path(argv[4])
    notes = load_notes(src)
    text = build_digest(notes, start, end)
    out.write_text(text, encoding="utf-8")
    count = sum(1 for n in notes if start <= n.day <= end)
    print(f"{out} 저장 (기록 {count}건)")
    print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main(sys.argv)
