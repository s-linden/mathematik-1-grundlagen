"""Animation zum Transponieren: A (3x2) wird an der Hauptdiagonalen gespiegelt
zu A^T (2x3) und wieder zurück (Abschnitt 6.6).

Die Zeilen von A sind farbig (blau, rot, grün); nach dem Transponieren
werden sie zu den Spalten von A^T.
Aufruf (im Ordner chapter06/pics):  python3 transponieren.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

plt.rcParams.update({"font.size": 12, "mathtext.fontset": "cm"})

BLAU = "#005A94"
ROT = "#C00000"
GRUEN = "#2E7D32"
GRAU = "#888888"
FARBEN = [BLAU, ROT, GRUEN]

A = np.array([[1, 2], [3, 4], [5, 6]])
s = 1.0  # Abstand der Einträge
eintraege = []  # (Wert, Position, Farbe)
for i in range(3):
    for j in range(2):
        eintraege.append((A[i, j], np.array([j * s, -i * s]), FARBEN[i]))

d = np.array([1.0, -1.0]) / np.sqrt(2)  # Richtung der Hauptdiagonalen


def position(p, theta):
    """Drehung um die Hauptdiagonale (räumlich), von vorne betrachtet."""
    par = (p @ d) * d
    return par + np.cos(theta) * (p - par)


# Ablauf: Pause, Spiegeln, Pause, Zurückspiegeln
PAUSE, DREH = 30, 40
thetas = ([0.0] * PAUSE
          + list(np.pi * (1 - np.cos(np.linspace(0, np.pi, DREH))) / 2)
          + [np.pi] * PAUSE
          + list(np.pi * (1 + np.cos(np.linspace(0, np.pi, DREH))) / 2))

fig, ax = plt.subplots(figsize=(3.4, 3.4), dpi=110)


def klammer(ax, x, y0, y1, links):
    """Runde Matrixklammer zwischen y0 und y1 bei x."""
    t = np.linspace(-1, 1, 40)
    h = (y1 - y0) / 2
    w = 0.12 + 0.04 * h
    xs = x + (w * t ** 2 - w if links else w - w * t ** 2)
    ax.plot(xs, (y0 + y1) / 2 + h * t, color="k", lw=1.6)


def zeichne(k):
    ax.clear()
    theta = thetas[k]
    ax.plot([-0.55, 1.55], [0.55, -1.55], "--", color=GRAU, lw=1)
    pos = [position(p, theta) for _, p, _ in eintraege]
    for (wert, _, farbe), q in zip(eintraege, pos):
        ax.text(q[0], q[1], f"${wert}$", color=farbe, ha="center", va="center", fontsize=20)
    xs = [q[0] for q in pos]
    ys = [q[1] for q in pos]
    y0, y1 = min(ys) - 0.5, max(ys) + 0.5
    klammer(ax, min(xs) - 0.45, y0, y1, True)
    klammer(ax, max(xs) + 0.45, y0, y1, False)
    name = r"$\mathbf{A}$" if np.cos(theta) > 0 else r"$\mathbf{A}^{T}$"
    ax.text(-1.25, 0.75, name, ha="left", va="bottom", fontsize=20)
    ax.set_xlim(-1.4, 2.9)
    ax.set_ylim(-2.9, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")


ani = FuncAnimation(fig, zeichne, frames=len(thetas))
ani.save("transponieren.gif", writer=PillowWriter(fps=25))
