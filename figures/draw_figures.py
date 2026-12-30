"""Draws the diagrams used in the notes and slides: python figures/draw_figures.py"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Ellipse

OUT = Path(__file__).resolve().parent
plt.rcParams.update({"mathtext.fontset": "cm", "font.size": 17})
BLUE, INK = "#1f5f99", "#2b303a"

def canvas(w, h):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, w), ylim=(0, h), aspect="equal")
    ax.axis("off")
    return fig, ax

def save(fig, name):
    fig.savefig(OUT / name, dpi=200, facecolor="white")
    plt.close(fig)

def arrow(ax, a, b, **kw):
    ax.annotate("", b, a, arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.6, **kw})

def box(ax, x, y, text):
    ax.text(x, y, text, ha="center", va="center",
            bbox={"boxstyle": "round,pad=.5", "fc": "#eef4fa", "ec": BLUE})

fig, ax = canvas(8, 3.1)
ax.text(4, 2.7, "Cryptology", ha="center", va="center", weight="bold", color=BLUE, size=20)
for x, name, note in [(1.9, "Cryptography", "(design of systems)"), (6.1, "Cryptanalysis", "(breaking of systems)")]:
    arrow(ax, (4 + (x - 4) * .15, 2.4), (4 + (x - 4) * .85, 1.25))
    ax.text(x, .95, name, ha="center", va="center", weight="bold")
    ax.text(x, .5, note, ha="center", va="center", size=14)
save(fig, "cryptology.png")

fig, ax = canvas(10, 2.7)
ax.text(.7, 1.9, "Alice", ha="center", va="center", weight="bold", color=BLUE)
ax.text(9.3, 1.9, "Bob", ha="center", va="center", weight="bold", color=BLUE)
box(ax, 3, 1.9, "Encrypt\n(key $k$)")
box(ax, 7, 1.9, "Decrypt\n(key $k$)")
for a, b, label in [(1.2, 2.2, "$m$"), (3.8, 6.2, "$c$"), (7.8, 8.8, "$m$")]:
    arrow(ax, (a, 1.9), (b, 1.9))
    ax.text((a + b) / 2, 2.15, label, ha="center")
ax.text(5, .4, "Eve", ha="center", va="center", weight="bold", color="#a04a12")
arrow(ax, (5, .7), (5, 1.8), ls="--")
save(fig, "alice-bob-eve.png")

fig, ax = canvas(5, 5.4)
c, r = np.array([2.5, 2.7]), 1.9
ax.add_patch(Circle(c, r, fill=False, ec=INK, lw=1.6))
ax.add_patch(Ellipse(c, 2 * r, .75 * r, fill=False, ec=INK, lw=1.1, ls="--"))
top, right, front, psi = c + (0, r), c + (r, 0), c + (-.95, -.62), c + (.72, 1.05)
foot = psi - (0, 1.42)
for p in (top, right, front):
    arrow(ax, c, p)
ax.plot(*zip(c, psi), color=BLUE, lw=2.4)
ax.plot(*zip(psi, foot, c), color=INK, lw=1, ls=":")
ax.plot(*psi, "o", color=BLUE, ms=7)
ax.plot(*(c - (0, r)), "o", color=INK, ms=5)
ax.add_patch(Arc(c, 1, 1, theta1=np.degrees(np.arctan2(1.05, .72)), theta2=90, ec=INK))
ax.add_patch(Arc(c, .8, .55, theta1=218, theta2=328, ec=INK))
for p, text in [(top + (0, .3), r"$|0\rangle$"), (c - (0, r + .35), r"$|1\rangle$"), (right + (.25, 0), "$y$"),
                (front + (-.15, -.2), "$x$"), (psi + (.3, .2), r"$|\psi\rangle$"),
                (c + (.2, .72), r"$\theta$"), (c + (.02, -.52), r"$\phi$")]:
    ax.text(*p, text, ha="center", va="center")
save(fig, "bloch-sphere.png")
