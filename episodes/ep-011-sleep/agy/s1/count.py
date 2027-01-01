"""python count.py <draft.md>: words per section, sentence lengths, forbidden words, names. Counting is done here, never by the model."""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
src = open(sys.argv[1], encoding="utf-8").read()
src = src.split("# OTHER WAYS TO SAY IT")[0]
parts = re.split(r"(?m)^## (.+)$", src)[1:]
words = lambda t: re.findall(r"[A-Za-z0-9][A-Za-z0-9'’,.:-]*[A-Za-z0-9]|[A-Za-z0-9]", t)
total = 0
allsent = []
longpar = []
for head, body in zip(parts[::2], parts[1::2]):
    pars = [p.strip() for p in body.strip().split("\n\n") if p.strip()]
    n = sum(len(words(p)) for p in pars)
    total += n
    for p in pars:
        k = len(words(p))
        if k > 78:
            longpar.append((head, k))
        for s in re.split(r"(?<=[.!?])[\"”]?\s+", p):
            if words(s):
                allsent.append((len(words(s)), head[:3].strip(), s.strip()))
    print(f"{n:5d}  {head}  ({', '.join(str(len(words(p))) for p in pars)})")
print(f"{total:5d}  all, about {total/2.55/60:.1f} minutes at 2.55 words a second")
L = [a for a, _, _ in allsent]
print(f"{len(L)} sentences, {sum(L)/len(L):.1f} words on average, {sum(6 <= x <= 16 for x in L)/len(L):.0%} of 6 to 16 words, {sum(x < 6 for x in L)} shorter, {sum(x > 20 for x in L)} over 20")
for a, h, s in sorted(allsent, reverse=True)[:12]:
    if a > 20:
        print(f"   {a} {h}: {s}")
print("paragraphs over 78 words:", longpar or "none")
BAD = ["hold on to", "here's the thing", "imagine", "picture this", "little did", "wasn't just", "changed everything", "one problem", "remember", "revolution", "breakthrough",
       "miracle", "crazy", "secret", "journey", "bold", "magic", "this video", "this chapter", "REM", "EEG", "lucid", "therapy", "circadian", "rhythm", "electrode", "paraly",
       "patient", "participant", "sanctuary", "temperature", "—", "–", ";", "incredibl", "amazing", "truly", "actually", "simply", "literally", "fascinat", "in fact", "it turns out", "turned out"]
for b in BAD:
    hits = re.findall(r"[^.\n]*" + (r"\b" + b + r"\b" if b.isupper() else re.escape(b)) + r"[^.\n]*", src, 0 if b.isupper() else re.I)
    if hits:
        print("CHECK", repr(b), len(hits), "|", hits[0].strip()[:110])
print("exclamation marks:", src.count("!"), " colons outside headers:", sum(b.count(":") for b in parts[1::2]))
for w in ["first", "only", "never", "nobody", "always", "still", "everybody", "most", "all "]:
    hits = [s for _, _, s in allsent if re.search(r"\b" + w.strip() + r"\b", s, re.I)]
    if hits:
        print(f"{w.strip():9s}{len(hits)}: " + " | ".join(h[:90] for h in hits))
