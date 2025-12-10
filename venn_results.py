"""
manual_venn_diagrams_overlap_restored.py
Overlapping circles (Venn-style) + proportional sizes + less whitespace.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np

# ======================================================
# RADIUS SCALING
# ======================================================
shrink = 0.55   # good visual scale

def S(r):
    return r * shrink


# ORIGINAL CORRECT RADII
R_e_left  = 0.245
R_e_right = 0.386
R_e_uns   = 0.141

R_m_left  = 0.282
R_m_right = 0.386
R_m_uns   = 0.547

R_hard    = 0.721


# ======================================================
# PLOT
# ======================================================

fig, axes = plt.subplots(1, 3, figsize=(20, 6))


# ---------------- EASY ----------------
ax = axes[0]

# Circles placed close enough to overlap
ax.add_patch(Circle((-0.15, 0), S(R_e_left),  color="#6baed6", alpha=0.55, ec="black"))
ax.add_patch(Circle((0.15, 0),  S(R_e_right), color="#fd8d3c", alpha=0.55, ec="black"))

# Unsolved
ax.add_patch(Circle((0.70, 0), S(R_e_uns), color="#bfbfbf", alpha=0.6, ec="gray"))
ax.text(0.70, 0, "Unsolved\n(2)", ha="center", va="center", fontsize=10, weight="bold")

# Labels
ax.text(-0.15, 0, "Both\n(6)", ha="center", va="center", fontsize=9, weight="bold", color="white")
ax.text(0.15, 0, "4o Only + Both\n(8)", ha="center", va="center", fontsize=9, weight="bold", color="white")

ax.set_xlim(-0.7, 1.2)
ax.set_ylim(-0.7, 0.7)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Easy Problems (10 total)", fontsize=14, weight="bold")


# ---------------- MEDIUM ----------------
ax = axes[1]

ax.add_patch(Circle((-0.15, 0), S(R_m_left),  color="#6baed6", alpha=0.55, ec="black"))
ax.add_patch(Circle((0.15, 0),  S(R_m_right), color="#fd8d3c", alpha=0.55, ec="black"))

# Unsolved
ax.add_patch(Circle((0.85, 0), S(R_m_uns), color="#bfbfbf", alpha=0.6, ec="gray"))
ax.text(0.85, 0, "Unsolved\n(30)", ha="center", va="center", fontsize=10, weight="bold")

# Labels
ax.text(-0.15, 0, "3.5 Only + Both\n(4)", ha="center", va="center", fontsize=9, weight="bold", color="white")
ax.text(0.15, 0,  "4o Only + Both\n(8)", ha="center", va="center", fontsize=9, weight="bold", color="white")

ax.set_xlim(-0.7, 1.5)
ax.set_ylim(-0.7, 0.7)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Medium Problems (40 total)", fontsize=14, weight="bold")


# ---------------- HARD ----------------
ax = axes[2]

ax.add_patch(Circle((0, 0), S(R_hard),
                    color="red", alpha=0.6, ec="darkred"))

ax.text(0, 0, "All 52 Problems\nUnsolved", ha="center", va="center",
        fontsize=12, weight="bold", color="white")

ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Hard Problems (52 total)", fontsize=14, weight="bold", color="red")


plt.tight_layout(pad=1.2)
plt.show()
