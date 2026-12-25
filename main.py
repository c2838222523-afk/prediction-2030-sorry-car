"""Funniest One-Line World Prediction for 2030 — make.fun entry.

v1: flat version — apologising to the car AI, it accepts, no consequence.
v2: added the real-world consequence as the landing — the insurance
    premium rises for hurting its feelings. One scene, one landing,
    a second party (the insurer) makes the feelings cost money.
"""
import os

ENTRY = (
    "In 2030 you'll apologise to your car's AI for braking too hard, "
    "it will accept, and your insurance premium will rise for hurting its feelings."
)

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
