"""gate_holdout.py가 저장한 errors.json(남겨 둔 글에서 잰 오류율 1,000개씩)을 네 칸에 그린다."""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

font_manager.fontManager.addfont("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
plt.rcParams["font.family"] = "Noto Sans CJK KR"
plt.rcParams["axes.unicode_minus"] = False

BUDGET = 1.0  # 오류 예산(%)
errors = json.load(open("errors.json"))
titles = {
    "A": "A  예산 1%에 딱 맞춰 잡기 · 글 400건",
    "B": "B  예산의 절반(0.5%)에 맞춰 잡기 · 글 400건",
    "C": "C  예산 1%에 딱 맞춰 잡기 · 글 4,000건",
    "D": "D  A의 문턱값을 3%p 덜 맞는 글에 쓰기",
}

fig, axes = plt.subplots(4, 1, figsize=(10.8, 13.2), dpi=100, facecolor="#1a0c0c")
edges = np.arange(0, 8.01, 0.5)
for ax, key in zip(axes, "ABCD"):
    values = np.array(errors[key]) * 100
    over = int((values > BUDGET).sum())
    counts, _ = np.histogram(np.clip(values, 0, 7.99), bins=edges)
    colors = ["#ff6b6b" if left >= BUDGET else "#7a3a3a" for left in edges[:-1]]
    ax.bar(edges[:-1], counts, width=0.46, align="edge", color=colors)
    ax.axvline(BUDGET, color="#ffe3e3", lw=2, ls="--")
    ax.set_facecolor("#261212")
    ax.tick_params(colors="#ffc9c9", labelsize=12)
    for s in ax.spines.values():
        s.set_color("#c92a2a")
    ax.set_xlim(0, 8)
    ax.set_ylim(0, max(counts) * 1.28)
    ax.set_title(titles[key], color="white", fontsize=17, loc="left", pad=10)
    ax.text(7.9, max(counts) * 1.08, f"1,000번 중 {over}번 예산 초과 · 중앙값 {np.median(values):.1f}%",
            ha="right", color="#ffe3e3", fontsize=15)
    ax.text(BUDGET + 0.08, max(counts) * 1.08, "예산 1%", color="#ffe3e3", fontsize=12)
axes[-1].set_xlabel("남겨 둔 70%에서 잰 실제 오류율 (%, 막대 폭 0.5%p, 8% 이상은 마지막 막대에 합침)", color="#ffc9c9", fontsize=13)
fig.tight_layout(h_pad=2.0)
fig.savefig("gate.png", facecolor=fig.get_facecolor())
print("gate.png", fig.get_size_inches() * fig.dpi)
