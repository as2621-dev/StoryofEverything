"""python -X utf8 wt.py 0 1 2: the words of these paragraphs with their start times (seconds of the part)"""
import sys; from lib8 import EPW
for p in map(int, sys.argv[1:]): print(f"[{p}]", " ".join(f"{w}@{a:.2f}" for w, a, b in EPW[p]), f"| end {EPW[p][-1][2]:.2f}\n")
