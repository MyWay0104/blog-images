# 공개된 평가 자료에 실린 숫자가 서로 맞는지 다시 계산한다. 입력은 자료에 적힌 값 그대로다.
from decimal import Decimal as D, ROUND_HALF_UP


def r(x: D, unit: str) -> D:
    """정해 둔 자리에서 반올림한다 (5 이상 올림)."""
    return x.quantize(D(unit), rounding=ROUND_HALF_UP)


print("[1] Vals AI 사실 확인 400문항")
for right, note in [(390, "Jev"), (398, "가장 높은 점수"), (381, "가장 낮은 점수")]:
    print(f"  {right}/400 = {r(D(right) / D(400), '0.001')}  ({note})")

print("[2] Vals AI 법률 과제 33문항에 모두 Yes라고 답하면")
print(f"  16/33 = {r(D(16) / D(33), '0.001')}")

print("[3] Vals AI 1,000건당 비용: 배수 세 개로 Jev의 값을 거꾸로 구한다")
for name, with_prob, extra, ratio in [
    ("GPT-6 Astra", "18.00", "0.46", 498),
    ("Claude Opus 5.5", "9.64", "0.32", 295),
    ("Claude Sonnet 5.5", "4.95", "0.45", 138),
]:
    label_only = D(with_prob) / (D(1) + D(extra))  # 확률 없이 라벨만 받을 때의 값
    print(f"  {name}: {r(label_only, '0.01')} / {ratio} = {r(label_only / D(ratio), '0.0001')} 달러")

print("[4] 논문(arXiv 2609.37647) 표 6의 합계")
cost, tokens_m, requests = D("9.15"), D("217.9"), D(346009)
print(f"  9.15달러 / 217.9백만 토큰 = 백만 토큰당 {r(cost / tokens_m, '0.0001')} 달러")
print(f"  217.9백만 토큰 / 346,009건 = 건당 {r(tokens_m * D(1000000) / requests, '1')} 토큰")
print(f"  1,000건당 {r(cost / requests * D(1000), '0.0001')} 달러")

print("[5] 논문 표 2: 데이터셋 37개에서 누가 높은가")
TABLE2 = """AG News 0.885 0.867 0.862|IMDB 0.965 0.965 0.956|Rotten Tomatoes 0.933 0.932 0.901
SST-2 0.964 0.954 0.952|Emotion 0.585 0.571 0.569|Financial PhraseBank 0.730 0.677 0.652
SMS Spam 0.938 0.940 0.902|Language ID 0.996 0.998 0.987|GoEmotions 0.243 0.255 0.211
Banking77 0.797 0.774 0.670|CLINC150 0.895 0.888 0.683|SIB-200 0.815 0.800 0.761
ANLI 0.739 0.740 0.539|AfriXNLI 0.640 0.636 0.515|PAWS 0.850 0.836 0.741
LLM-AggreFact 0.786 0.769 0.756|BoolQ 0.913 0.876 0.822|Belebele 0.867 0.778 0.684
PubMedQA 0.787 0.732 0.672|MMLU 0.918 0.817 0.674|C-Eval 0.839 0.794 0.537
BIG-bench 0.814 0.750 0.648|HellaSwag 0.955 0.949 0.829|WinoGrande 0.914 0.763 0.616
ARC 0.988 0.980 0.932|CommonsenseQA 0.882 0.856 0.749|aNLI 0.839 0.849 0.778
ToxiGen 0.878 0.832 0.806|OpenAI Moderation 0.717 0.708 0.576|ToxicChat 0.786 0.779 0.703
Prompt Injections 0.741 0.767 0.664|AGB-DE 0.204 0.000 0.066|UNFAIR-ToS 0.499 0.582 0.302
STS-B 0.890 0.896 0.814|SST-5 0.579 0.575 0.528|SummEval 0.554 0.540 0.461
HelpSteer2 0.412 0.443 0.385"""
rows = [item.rsplit(" ", 3) for line in TABLE2.splitlines() for item in line.split("|")]
scores = [(name, D(jev), D(qwen), D(gemma)) for name, jev, qwen, gemma in rows]
higher = sum(1 for _, jev, qwen, _ in scores if jev > qwen)
lower = sum(1 for _, jev, qwen, _ in scores if jev < qwen)
same = sum(1 for _, jev, qwen, _ in scores if jev == qwen)
over_gemma = sum(1 for _, jev, _, gemma in scores if jev > gemma)
print(f"  데이터셋 {len(scores)}개: Qwen보다 높음 {higher}, 낮음 {lower}, 같음 {same}")
print(f"  Gemma보다 높음 {over_gemma}")

print("[6] 공개 벤치마크(jev-benchmark)의 Opus 5와의 차이")
for task, jev, opus in [("Route", "85.6", "90.6"), ("Triage", "70.9", "80.4"), ("Size", "37.2", "45.8"), ("Risk", "63.9", "80.0")]:
    print(f"  {task}: {jev} - {opus} = {D(jev) - D(opus)}")
