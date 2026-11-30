"""Geometrische Bedeutung von Eigenvektoren am Beispiel A = (6 2; 2 3) (Abschnitt 7.5).

Aufruf (im Ordner chapter07/pics):  python3 eigenvektoren_geometrie.py
"""
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({"font.size": 12, "mathtext.fontset": "cm", "svg.fonttype": "path"})

BLAU = "#005A94"
ROT = "#C00000"
GRAU = "#888888"

A = np.array([[6.0, 2.0], [2.0, 3.0]])
u = np.array([1.0, 0.0])      # kein Eigenvektor
v1 = np.array([2.0, 1.0])     # Eigenvektor zu 7
v2 = np.array([1.0, -2.0])    # Eigenvektor zu 2

fig, ax = plt.subplots(figsize=(6.6, 5.0))
# Achsen
ax.annotate("", xy=(15.5, 0), xytext=(-1.5, 0), arrowprops=dict(arrowstyle="-|>", color=GRAU, lw=1))
ax.annotate("", xy=(0, 8.3), xytext=(0, -5.0), arrowprops=dict(arrowstyle="-|>", color=GRAU, lw=1))
# Eigenrichtungen
t = np.linspace(-1.0, 7.6, 2)
ax.plot(t * v1[0], t * v1[1], "--", color=BLAU, lw=1, alpha=0.6)
t = np.linspace(-0.8, 2.4, 2)
ax.plot(t * v2[0], t * v2[1], "--", color=ROT, lw=1, alpha=0.6)

def pfeil(z, farbe, lw, alpha=1.0):
    ax.annotate("", xy=z, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=farbe, lw=lw, alpha=alpha, mutation_scale=16, shrinkA=0, shrinkB=0))

# Bilder (kräftig) zuerst, dann Ausgangsvektoren darüber
pfeil(A @ v1, BLAU, 2.4)
pfeil(A @ v2, ROT, 2.4)
pfeil(A @ u, "k", 2.4)
pfeil(v1, BLAU, 1.4, 0.55)
pfeil(v2, ROT, 1.4, 0.55)
pfeil(u, "k", 1.4, 0.55)

ax.text(14.2, 7.4, r"$\mathbf{A}\vec{v}_1 = 7\,\vec{v}_1$", color=BLAU, ha="right", va="bottom", fontsize=15)
ax.text(2.0, 0.85, r"$\vec{v}_1$", color=BLAU, ha="right", va="bottom", fontsize=15)
ax.text(2.3, -4.3, r"$\mathbf{A}\vec{v}_2 = 2\,\vec{v}_2$", color=ROT, ha="left", va="center", fontsize=15)
ax.text(1.25, -1.9, r"$\vec{v}_2$", color=ROT, ha="left", va="center", fontsize=15)
ax.text(6.2, 2.0, r"$\mathbf{A}\vec{u}$", color="k", ha="left", va="center", fontsize=15)
ax.text(0.7, -0.15, r"$\vec{u}$", color="k", ha="center", va="top", fontsize=15)

ax.set_xlim(-1.6, 15.8)
ax.set_ylim(-5.1, 8.5)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig("eigenvektoren_geometrie.svg", bbox_inches="tight", transparent=True)
