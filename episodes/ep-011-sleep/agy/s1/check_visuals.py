"""Checks picture lines against the narration: every quoted word stands in its own paragraph, letter for letter and in the order spoken.

    python check_visuals.py <draft.md> <visuals file>
"""
import pathlib
import re
import sys


def paragraphs(path):
    out, sec, k = {}, None, 0
    for line in pathlib.Path(path).read_text("utf-8").split("\n"):
        m = re.match(r"## (\w+) ", line)
        if m:
            sec, k = m.group(1), 0
        elif line.strip():
            k += 1
            out[f"{sec}-{k}"] = line.strip()
    return out


def lines(path):
    out = {}
    for line in pathlib.Path(path).read_text("utf-8").split("\n"):
        m = re.match(r"\**(\w+-\d+)\**:\**\s*(.+)", line.strip())
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def quotes(line):
    return re.findall(r'"([^"]+)"', line)


if __name__ == "__main__":
    par, vis = paragraphs(sys.argv[1]), lines(sys.argv[2])
    bad = cues = 0
    for pid, text in par.items():
        if pid not in vis:
            print("NO LINE", pid)
            continue
        line, at = vis[pid], 0
        n = len(line.split())
        for q in quotes(line):
            cues += 1
            i = text.find(q, at)
            if i < 0:
                bad += 1
                print(f"{pid}: {'WRONG ORDER' if q in text else 'NOT IN THE TEXT'}: {q}")
            else:
                at = i
            if len(q.split()) > 5:
                print(f"{pid}: quote over 5 words: {q}")
        if n > 100 or n < 9:
            print(f"{pid}: {n} words long")
        if line.count('"') % 2:
            print(f"{pid}: odd number of quote marks")
    print("lines without a paragraph:", [p for p in vis if p not in par])
    print(f"{len(par)} paragraphs, {len(vis)} picture lines, {cues} quoted cues, {bad} wrong")
