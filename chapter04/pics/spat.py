"""Spat, aufgespannt von den Vektoren a, b und c (Abschnitt 4.6, Abb. „spat“).

Farben wie in (7.1): a blau, b rot, c grün.
Aufruf (im Ordner chapter04/pics):  python3 spat.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

plt.rcParams.update({"font.size": 12, "mathtext.fontset": "cm", "svg.fonttype": "path"})

BLAU = "#005A94"
ROT = "#C00000"
GRUEN = "#2E7D32"
GRAU = "#888888"

# Schrägbild: Bildvektoren in der Zeichenebene
a = np.array([4.0, 0.0])    # nach rechts
b = np.array([1.5, 1.1])    # nach hinten
c = np.array([0.9, 2.6])    # nach oben
O = np.zeros(2)

fig, ax = plt.subplots(figsize=(5.4, 4.2))
# Umriss leicht einfärben
ax.add_patch(Polygon([O, a, a + b, a + b + c, b + c, c], closed=True,
                     facecolor="#e8f0f7", edgecolor="none"))

def kante(p, q, verdeckt=False):
    ax.plot([p[0], q[0]], [p[1], q[1]], "--" if verdeckt else "-",
            color=GRAU, lw=1.0 if verdeckt else 1.2)

# sichtbare Kanten (ohne die drei Vektoren selbst)
for p, q in [(a, a + b), (a, a + c), (c, a + c), (c, b + c),
             (a + c, a + b + c), (b + c, a + b + c), (a + b, a + b + c)]:
    kante(p, q)
# verdeckte Kanten
kante(b, a + b, True)
kante(b, b + c, True)

pfeil = dict(arrowstyle="-|>", lw=2.2, mutation_scale=18, shrinkA=0, shrinkB=0)
ax.annotate("", xy=a, xytext=O, arrowprops=dict(color=BLAU, **pfeil))
ax.annotate("", xy=b, xytext=O, arrowprops=dict(color=ROT, **pfeil))
ax.annotate("", xy=c, xytext=O, arrowprops=dict(color=GRUEN, **pfeil))

ax.text(a[0] / 2, -0.25, r"$\vec{a}$", color=BLAU, ha="center", va="top", fontsize=17)
ax.text(b[0] * 0.62 + 0.05, b[1] * 0.62 - 0.08, r"$\vec{b}$", color=ROT, ha="left", va="top", fontsize=17)
ax.text(c[0] / 2 - 0.15, c[1] / 2, r"$\vec{c}$", color=GRUEN, ha="right", va="center", fontsize=17)

ax.set_xlim(-0.6, 6.6)
ax.set_ylim(-0.7, 3.9)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("spat.svg", bbox_inches="tight", transparent=True)
fig.savefig("/tmp/claude-0/-home-user/e759371c-61a9-5b29-a5f6-1c17fc4bed3b/scratchpad/spat_preview.png", bbox_inches="tight", dpi=110, facecolor="white")
