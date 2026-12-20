"""mdct_toy.py가 저장한 원래 파형과 되돌린 파형을 한 장에 그린다."""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

font_manager.fontManager.addfont("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
plt.rcParams["font.family"] = "Noto Sans CJK KR"
plt.rcParams["axes.unicode_minus"] = False

FS, N = 16000, 512
x, y = np.load("x.npy"), np.load("y8.npy")
frame = json.load(open("frame.json"))

fig, axes = plt.subplots(3, 1, figsize=(10.8, 10.2), dpi=100, facecolor="#120d1f")
for ax in axes:
    ax.set_facecolor("#1b1430")
    ax.tick_params(colors="#d0bfff", labelsize=12)
    for s in ax.spines.values():
        s.set_color("#5f3dc4")

t = np.arange(len(x)) / FS
axes[0].plot(t, x, color="#b197fc", lw=0.8)
axes[0].set_title("① 원래 소리 1초 (샘플 16,000개)", color="white", fontsize=17, loc="left", pad=10)
axes[0].set_xlabel("시간 (초)", color="#d0bfff", fontsize=12)
axes[0].axvspan(0.10, 0.13, color="#e5dbff", alpha=0.35)

a, b = int(0.10 * FS), int(0.13 * FS)
axes[1].plot(t[a:b] * 1000, x[a:b], color="#b197fc", lw=2.2, label="원래 파형")
axes[1].plot(t[a:b] * 1000, y[a:b], color="#ffffff", lw=1.6, ls="--", label="정수 297개에서 되돌린 파형")
axes[1].set_title("② 밝게 칠한 구간(0.10~0.13초)을 늘려서 겹쳐 본 것", color="white", fontsize=17, loc="left", pad=10)
axes[1].set_xlabel("시간 (ms)", color="#d0bfff", fontsize=12)
leg = axes[1].legend(facecolor="#1b1430", edgecolor="#5f3dc4", fontsize=12, loc="upper right")
for txt in leg.get_texts():
    txt.set_color("white")

ks = [int(k) for k in frame["bins"]]
qs = [frame["bins"][str(k)] for k in ks]
axes[2].bar([str(k) for k in ks], qs, color=["#e5dbff" if q > 0 else "#7950f2" for q in qs])
axes[2].axhline(0, color="#5f3dc4", lw=1)
axes[2].set_ylim(-12, 11)
axes[2].set_title(f"③ 프레임 {frame['frame']} 하나에 적힌 정수 8개 (가로: bin 번호, 세로: -9~9)", color="white", fontsize=17, loc="left", pad=10)
axes[2].set_xlabel("bin 번호 (27~28은 440 Hz 근처, 41~42는 660 Hz 근처)", color="#d0bfff", fontsize=12)
for i, q in enumerate(qs):
    axes[2].text(i, q + (0.6 if q > 0 else -1.5), str(q), ha="center", color="white", fontsize=13)

fig.tight_layout(h_pad=2.2)
fig.savefig("wave.png", facecolor=fig.get_facecolor())
print("wave.png", fig.get_size_inches() * fig.dpi)
