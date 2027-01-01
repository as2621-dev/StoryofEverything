"""what happens when, scene by scene: the comment, the words the times hang on, and everything that lands (for the sound list)"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; plan = json.loads((H / "plan.json").read_text(encoding="utf-8")) if (H / "plan.json").exists() else None
def calls(s, name):
    out = []
    for m in re.finditer(r"\b" + name + r"\(t, ", s):
        i = m.end(); d = 0; j = i
        while j < len(s) and not (d == 0 and s[j] in ",)"): d += s[j] in "([{"; d -= s[j] in ")]}"; j += 1
        out.append(s[i:j].strip())
    return list(dict.fromkeys(out))
from plan import P
for ch in sys.argv[1:]:
    for n in P[ch]:
        f = H / ch / f"{n['id']}.js"; s = f.read_text(encoding="utf-8"); body = s.split("sc.on(", 1)[-1] if "sc.on(" in s else s
        com = s.split("\n")[0][3:]; defs = re.findall(r"\b(\w+) = (W[E]?\((?:\d+), \"[^\"]+\"(?:, \d+)?\)(?: [-+] [\d.]+)?)", s); inline = [x for x in re.findall(r"W[E]?\(\d+, \"[^\"]+\"(?:, \d+)?\)", s)]
        print(f"## {n['id']} {n['start']:.2f} | {com[:170]}\n  W: " + "; ".join(f"{a}={b}" for a, b in defs) + "\n  land: " + " | ".join(calls(body, "land")) + "\n  seg: " + " | ".join(calls(body, "seg"))[:420] + "\n  win: " + " | ".join(calls(body, "win"))[:200])
        d = re.findall(r'SLP\.(?:date|question)\([^"]*?, ([^",]+(?:\([^)]*\))?[^",]*), (?:[^",]+, )?"([^"]+)"', s)
        if d: print("  date/question:", d)
