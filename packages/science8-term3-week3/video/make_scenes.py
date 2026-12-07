#!/usr/bin/env python3
"""Generate 1280x720 scene PNGs for the Week 3 episode (matplotlib, system python)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration_texts import SEGMENTS, PAUSES

BASE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(BASE, "scenes"); os.makedirs(SC, exist_ok=True)
ASSETS = os.path.join(BASE, "..", "assets")
IMG_FOR = {
 "c1_tide": "bulge.png", "c1_pull": "sunmoon.png", "c1_bulges": "bulge.png",
 "c2_sun": "sunmoon.png", "c2_cube": "sunmoon.png", "c2_delay": "tidecurve.png", "c2_a": "tidecurve.png",
 "c3_spring": "spring.png", "c3_neap": "neap.png", "c3_phases": "align4.png", "c3_obj": "align4.png",
 "c4_barrage": "barrage.png", "c4_turbine": "turbine.png", "c4_case": "turbine.png", "c4_obj": "barrage.png",
 "c5_adv": "tidecurve.png", "c5_lim": "barrage.png", "c5_bislig": "tidecurve.png", "c5_a": "align4.png",
 "c1_obj": "bulge.png", "c2_obj": "sunmoon.png", "c5_obj": "align4.png",
}
from PIL import Image
for (chap, name, title, lines, text) in SEGMENTS:
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100)
    fig.patch.set_facecolor("#0b2c4a")
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.set_xlim(0, 12.8); ax.set_ylim(0, 7.2)
    ax.text(0.55, 6.55, title, color="white", fontsize=25, weight="bold", va="top")
    ax.text(0.55, 5.85, "Science 8 · Term 3 · Week 3 — Tides · " + chap.replace("CH", "Session "), color="#9fd0f0", fontsize=15, va="top")
    y = 5.15
    for ln in lines:
        ax.text(0.55, y, "•  " + ln, color="#eaf4fb", fontsize=18.5, va="top")
        y -= 0.62
    img = IMG_FOR.get(name)
    if img:
        p = os.path.join(ASSETS, img)
        im = Image.open(p)
        ax2 = fig.add_axes([0.56, 0.04, 0.42, 0.52]); ax2.axis("off"); ax2.imshow(im)
    fig.savefig(os.path.join(SC, name + ".png"), facecolor="#0b2c4a")
    plt.close(fig)
print("scenes:", len(os.listdir(SC)))
