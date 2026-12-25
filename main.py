"""Funniest One-Line World Prediction for 2030 — make.fun entry.

v1: flat version — apologising to the car AI, no consequence.
v2: (planned) add a real-world consequence as the final landing.
"""
import os

ENTRY = "In 2030 you'll apologise to your car's AI for braking too hard, and it will politely accept your apology."

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
