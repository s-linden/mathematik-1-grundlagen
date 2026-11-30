"""Lage von z1 = 2 + i und z2 = 5 + 5i in der Gaußschen Zahlenebene (Übung 8.6).

Aufruf (im Ordner chapter08/pics):  python3 uebung_8_6_zahlenebene.py
"""
import matplotlib.pyplot as plt

plt.rcParams.update({"font.size": 12, "mathtext.fontset": "cm", "svg.fonttype": "path"})

BLAU = "#005A94"
ROT = "#C00000"
GRAU = "#888888"

fig, ax = plt.subplots(figsize=(4.6, 4.6))
ax.annotate("", xy=(6.6, 0), xytext=(-1.0, 0), arrowprops=dict(arrowstyle="-|>", color="k", lw=1))
ax.annotate("", xy=(0, 6.6), xytext=(0, -1.0), arrowprops=dict(arrowstyle="-|>", color="k", lw=1))
for k in range(1, 6):
    ax.plot([k, k], [-0.1, 0.1], color="k", lw=1)
    ax.plot([-0.1, 0.1], [k, k], color="k", lw=1)
    if k <= 6:
        ax.text(k, -0.25, f"${k}$", ha="center", va="top")
        ax.text(-0.25, k, f"${k}$", ha="right", va="center")
ax.text(6.7, 0, r"$\mathrm{Re}$", ha="left", va="center")
ax.text(0, 6.75, r"$\mathrm{Im}$", ha="center", va="bottom")

for (x, y), farbe, name in [((2, 1), BLAU, r"$z_1 = 2 + \mathrm{i}$"), ((5, 5), ROT, r"$z_2 = 5 + 5\mathrm{i}$")]:
    ax.plot([0, x], [0, y], "--", color=farbe, lw=1)
    ax.plot(x, y, "o", color=farbe, ms=7)
    ax.text(x + 0.2, y - 0.15, name, color=farbe, ha="left", va="top", fontsize=14)

ax.set_xlim(-1.0, 7.6)
ax.set_ylim(-1.0, 7.3)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("uebung_8_6_zahlenebene.svg", bbox_inches="tight", transparent=True)
