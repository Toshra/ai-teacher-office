#!/usr/bin/env python3
"""Tanghal assets for Week 2 deck + video scenes: PAR maps and diagrams.
Run with system python3 (matplotlib). Outputs PNGs into assets/."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets"); os.makedirs(OUT, exist_ok=True)

PAR = [(115, 5), (115, 15), (120, 21), (120, 25), (135, 25), (135, 5)]
TRACK = [(140, 8), (136, 9), (133, 10), (130, 11.5), (127, 13), (123, 15), (120, 16), (117, 17), (114, 18)]
CATS = ["TD 55", "TS 75", "STS 110", "TY 130", "TY 150", "TY 140", "TS 85", "TS 80", "TS 75"]

def base_map(ax, boundary=True):
    ax.set_xlim(110, 145); ax.set_ylim(2, 28)
    ax.set_xlabel("Longitude (°E)"); ax.set_ylabel("Latitude (°N)")
    ax.grid(True, alpha=0.3)
    # crude Philippines landmass sketch (stylized, labeled as sketch)
    luzon = [(120.5, 18.5), (121.8, 18.3), (122.2, 17), (121.9, 16), (122, 14.5), (121.5, 14), (120.9, 13.8), (120.6, 15), (119.9, 16.2), (120, 17.5)]
    visayas = [(122.5, 11.5), (123.5, 11), (124, 10.3), (123.2, 9.8), (122.4, 10.5)]
    mindanao = [(122, 7), (123.5, 8.8), (126.2, 9.5), (126.4, 7.5), (125, 6), (123, 6.2)]
    for land, name, xy in [(luzon, "LUZON (sketch)", (118.2, 17.6)), (visayas, "VISAYAS", (120.2, 10.6)), (mindanao, "MINDANAO", (122.6, 5.0))]:
        ax.add_patch(MplPolygon(land, closed=True, facecolor="#cfe8c9", edgecolor="#3a7d3a", lw=1.5))
        ax.annotate(name, xy, fontsize=8, color="#2c5f2c")
    ax.plot(126.2, 8.5, marker="*", ms=16, color="gold", mec="black", zorder=6)
    ax.annotate("Bislig City", (126.6, 8.2), fontsize=9, fontweight="bold")
    if boundary:
        xs = [p[0] for p in PAR] + [PAR[0][0]]; ys = [p[1] for p in PAR] + [PAR[0][1]]
        ax.plot(xs, ys, "r--", lw=2, label="PAR boundary")
        for (x, y) in PAR:
            ax.plot(x, y, "rs", ms=6)
            ax.annotate(f"{y}°N {x}°E", (x + 0.4, y + 0.4), fontsize=7.5, color="red")
        ax.legend(loc="upper left", fontsize=9)

def save(fig, name):
    fig.tight_layout(); fig.savefig(os.path.join(OUT, name), dpi=110); plt.close(fig)
    print("asset", name)

# 1 blank map, no boundary
fig, ax = plt.subplots(figsize=(8.6, 6.2)); base_map(ax, boundary=False)
ax.set_title("The PAR map — where is the boundary?"); save(fig, "par-blank.png")
# 2 boundary drawn
fig, ax = plt.subplots(figsize=(8.6, 6.2)); base_map(ax)
ax.set_title("The Philippine Area of Responsibility (PAR)"); save(fig, "par-boundary.png")
# 3-5 track builds
for npts, name, ttl in [(3, "track-build1.png", "Plotting Points 1–3: entry happens here"),
                        (6, "track-build2.png", "Points 4–6: peak strength over warm water"),
                        (9, "track-full.png", "The full track: entry, landfall, weakening, exit")]:
    fig, ax = plt.subplots(figsize=(8.6, 6.2)); base_map(ax)
    xs = [p[0] for p in TRACK[:npts]]; ys = [p[1] for p in TRACK[:npts]]
    ax.plot(xs, ys, "o-", color="#0b5394", lw=2.5, ms=8, zorder=7)
    for i, (x, y) in enumerate(TRACK[:npts]):
        ax.annotate(f"P{i+1}\n{CATS[i]}", (x + 0.5, y - 1.6), fontsize=8, color="#0b5394", fontweight="bold")
    if npts >= 3:
        ax.annotate("PAR ENTRY\n(between P2–P3)\nlocal name given", (134.5, 12.5), fontsize=9, color="darkred", fontweight="bold")
    if npts >= 9:
        ax.annotate("LANDFALL\n(P6–P7)", (118.5, 13.2), fontsize=9, color="darkred", fontweight="bold")
        ax.annotate("PAR EXIT\n(between P8–P9)", (111.5, 20.5), fontsize=9, color="darkred", fontweight="bold")
    ax.set_title(ttl); save(fig, name)
# 6 orographic diagram
fig, ax = plt.subplots(figsize=(8.6, 5.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
ax.add_patch(MplPolygon([(3.5, 0.5), (5.5, 4.6), (7.5, 0.5)], closed=True, facecolor="#b08968", edgecolor="#6f4e37", lw=2))
ax.annotate("MOUNTAIN RANGE", (4.2, 0.7), fontsize=11, fontweight="bold", color="#4a3220")
for k in range(3):
    ax.annotate("", xy=(3.6, 2.2 + k * 0.7), xytext=(0.6, 2.2 + k * 0.7),
                arrowprops=dict(arrowstyle="->", lw=2.5, color="#0b5394"))
ax.annotate("moist air from the typhoon\nis forced UP the slope", (0.3, 5.2), fontsize=11, color="#0b5394", fontweight="bold")
ax.annotate("WINDWARD side\nheavier rain\nflood / landslide risk", (0.3, 1.0), fontsize=11, color="darkred", fontweight="bold")
ax.annotate("LEEWARD side\nless rain", (7.9, 3.4), fontsize=11, fontweight="bold")
ax.annotate("clouds form,\nrain falls", (4.6, 5.0), fontsize=11)
ax.set_title("Orographic lifting: mountains weaken wind, squeeze out rain", fontsize=13)
save(fig, "orographic.png")
# 7 TCWS chart
fig, ax = plt.subplots(figsize=(8.6, 5.2))
sigs = ["No. 1", "No. 2", "No. 3", "No. 4", "No. 5"]
lo = [39, 62, 89, 118, 185]; hi = [61, 88, 117, 184, 220]
lead = [36, 24, 18, 12, 12]
for i, s in enumerate(sigs):
    ax.barh(i, hi[i] - lo[i], left=lo[i], color=["#ffe599", "#f9cb9c", "#f4b183", "#e06666", "#a61c1c"][i], edgecolor="black")
    ax.annotate(f"{lo[i]}–{hi[i] if i<4 else '185+'} km/h · within {lead[i]} h", (hi[i] + 5, i), va="center", fontsize=11)
ax.set_yticks(range(5)); ax.set_yticklabels(sigs, fontsize=12)
ax.set_xlabel("Wind speed (km/h)"); ax.set_xlim(0, 300)
ax.set_title("PAGASA Tropical Cyclone Wind Signals — wind range and lead time")
save(fig, "tcws-chart.png")
# 8 hazard map schematic
fig, ax = plt.subplots(figsize=(8.6, 5.8)); ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis("off")
ax.add_patch(plt.Rectangle((0.5, 0.5), 9, 6, fill=False, lw=2))
ax.annotate("SCHOOL HAZARD MAP (schematic of the June map — read the real posted map in class)", (0.7, 6.1), fontsize=10, fontweight="bold")
items = [("Flood-prone corridor\nbeside the canteen", (1.2, 4.2), "blue"),
         ("Clogged canal behind\nthe Grade 8 building", (5.6, 4.2), "darkred"),
         ("Loose GI sheet\non one roof", (1.2, 1.6), "darkorange"),
         ("Unpruned trees\nnear the gate", (5.6, 1.6), "darkgreen"),
         ("Emergency hotlines\nposted at the office", (3.4, 0.8), "purple")]
for txt, (x, y), c in items:
    ax.plot(x, y, marker="x", ms=14, mew=3, color=c)
    ax.annotate(txt, (x + 0.35, y - 0.25), fontsize=10, color=c, fontweight="bold")
ax.set_title("Student-led school watching and hazard mapping — DO 23, s. 2015", fontsize=12)
save(fig, "hazard-map.png")
print("assets done")
