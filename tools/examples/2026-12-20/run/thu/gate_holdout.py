# 정답을 아는 글로 confidence 문턱값을 잡고, 남겨 둔 글에서 실제 오류를 읽는다.
# 글은 난수로 만든 합성 데이터다. Jev의 결과가 아니다.
import json
import random
import statistics
from decimal import Decimal as D, ROUND_HALF_UP

from pydantic import BaseModel, Field

BUDGET = D("0.01")   # 자동으로 처리한 글 중 틀려도 되는 비율 (오류 예산 1%)
MIN_ACCEPTED = 20    # 받아들인 글이 이보다 적으면 문턱값으로 인정하지 않는다
REPEATS = 1000       # 시드를 바꿔 가며 되풀이하는 횟수


class Case(BaseModel):
    conf: float = Field(ge=0, le=1)  # 판정기가 말한 확신
    correct: bool                    # 사람이 확인한 정답과 맞았는가


def make_cases(seed: int, n: int, gap: float = 0.0) -> list[Case]:
    """글 n건을 만든다. gap이 0이면 말한 확신만큼 맞고, 0.03이면 3%p 덜 맞는다."""
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        easy = rng.random() < 0.9                      # 열 건 중 아홉 건은 쉬운 글
        conf = rng.uniform(0.98, 1.0) if easy else rng.uniform(0.5, 0.98)
        cases.append(Case(conf=conf, correct=rng.random() < conf - gap))
    return cases


def pick_threshold(cases: list[Case], target: D) -> float | None:
    """확신이 높은 글부터 받아들이며, 오류율이 target 이하인 가장 낮은 문턱값을 찾는다."""
    best, wrong = None, 0
    ordered = sorted(cases, key=lambda c: c.conf, reverse=True)
    for accepted, case in enumerate(ordered, start=1):
        wrong += 0 if case.correct else 1
        if accepted >= MIN_ACCEPTED and D(wrong) / D(accepted) <= target:
            best = case.conf
    return best


def apply(cases: list[Case], threshold: float | None) -> tuple[int, int]:
    """문턱값 이상인 글의 수와 그중 틀린 수를 돌려준다."""
    if threshold is None:
        return 0, 0
    accepted = [c for c in cases if c.conf >= threshold]
    return len(accepted), sum(1 for c in accepted if not c.correct)


def run(seed: int, n: int, target: D, held_gap: float = 0.0) -> tuple[D, D]:
    """앞 30%로 문턱값을 잡고 뒤 70%에 적용해 (자동 처리 비율, 실제 오류율)을 돌려준다."""
    cut = n * 30 // 100
    tune = make_cases(seed, n)[:cut]
    held = make_cases(seed, n, held_gap)[cut:]
    accepted, wrong = apply(held, pick_threshold(tune, target))
    error = D(wrong) / D(accepted) if accepted else D(0)
    return D(accepted) / D(len(held)), error


def pct(x: D) -> str:
    """비율을 소수 첫째 자리 퍼센트로 적는다 (5 이상 올림)."""
    return f"{(x * 100).quantize(D('0.1'), rounding=ROUND_HALF_UP)}%"


if __name__ == "__main__":
    cases = make_cases(0, 400)
    tune, held = cases[:120], cases[120:]
    threshold = pick_threshold(tune, BUDGET)
    t_acc, t_wrong = apply(tune, threshold)
    h_acc, h_wrong = apply(held, threshold)
    print(f"시드 0, 글 400건: 전체 정확도 {pct(D(sum(c.correct for c in cases)) / D(400))}")
    print(f"  앞 120건으로 잡은 문턱값 {threshold:.4f} (받아들인 {t_acc}건 중 {t_wrong}건 틀림)")
    print(f"  뒤 280건에 적용: {h_acc}건 자동 처리, {h_wrong}건 틀림 = 오류 {pct(D(h_wrong) / D(h_acc))}")

    plans = [
        ("A 예산 1%에 딱 맞춰 잡기, 글 400건", 400, BUDGET, 0.0),
        ("B 예산의 절반 0.5%에 맞춰 잡기, 글 400건", 400, BUDGET / 2, 0.0),
        ("C 예산 1%에 딱 맞춰 잡기, 글 4,000건", 4000, BUDGET, 0.0),
        ("D A의 문턱값을 3%p 덜 맞는 글에 쓰기", 400, BUDGET, 0.03),
    ]
    saved = {}
    print(f"시드 0~{REPEATS - 1}로 {REPEATS}번 되풀이 (남겨 둔 70%에서 잰 값)")
    for name, n, target, held_gap in plans:
        results = [run(seed, n, target, held_gap) for seed in range(REPEATS)]
        errors = [e for _, e in results]
        over = sum(1 for e in errors if e > BUDGET)
        none = sum(1 for c, _ in results if c == 0)  # 문턱값을 못 잡아 자동 처리가 0건인 횟수
        print(f"  {name}")
        print(f"    자동 처리 평균 {pct(statistics.mean(c for c, _ in results))}, "
              f"오류 평균 {pct(statistics.mean(errors))} / 중앙값 {pct(statistics.median(errors))}")
        print(f"    예산 초과 {over}번, 자동 처리 0건 {none}번")
        saved[name[0]] = [float(e) for e in errors]
    with open("errors.json", "w", encoding="utf-8") as f:
        json.dump(saved, f)
