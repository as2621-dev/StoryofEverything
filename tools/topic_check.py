"""Score stories for the topic matrix. The rules are in reference/topic-framework.md, the stories in reference/topic-matrix.json.

  python tools/topic_check.py rank
      The matrix, best story first. Every score and total is worked out afresh.

  python tools/topic_check.py score "The Story"
      For a story whose card is in the JSON file (fill in its "now" yourself): counts its big videos, plays it against the
      first 26 stories, checks its links and its number, saves what came back, prints the matrix. About 35 questions to agy, 9 minutes.

  python tools/topic_check.py titles "The Story" "Title one" "Title two" ...
      Which title is strongest? Each one takes the story's place in full rounds of its own.

  python tools/topic_check.py views "search phrase" "search phrase" ...
      Free YouTube search: the long videos (4 minutes or more) with over 1 million views.

  python tools/topic_check.py page
      Puts the matrix into the review page, docs/artifacts/next-film/index.html.

All judging is done blind by agy: two judges or more, one line of the card at a time, never the name of the story.
"""
import json
import random
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
ROOT = Path(__file__).resolve().parent.parent
MATRIX = ROOT / "reference" / "topic-matrix.json"
PAGE = ROOT / "docs" / "artifacts" / "next-film" / "index.html"
MODEL = "gemini-4-neon-medium"

# what the judges see of a story, and what they are asked
SHOW = {
    "title": lambda s: s["title"],
    "surprise": lambda s: s["surprise"],
    "people": lambda s: s["people"],
    "pictures": lambda s: f"Opens on: {s['first']} Then shows: {', '.join(s['steps'])}.",
}
ONE_LINE = "Print one line per pair, nothing else: the pair number, a space, then A or B. Do all of them, in order."
FILMS = ("Read pairs.txt in this folder. Each numbered pair describes two short films, A and B, by one line each. For every pair "
         "answer this one question:\n%s\nAnswer only the question; do not think about which film would get more views. "
         "Do not search the web.\n" + ONE_LINE)
ASK = {  # the title question is the one that was right 3 times in 4 on 204 real pairs: keep its wording
    "title": "Read pairs.txt in this folder. Each numbered pair is two video titles from the same YouTube channel. One of the two got "
             "far more views than the other. Decide which one, from the title alone: which would more ordinary people click? "
             "Do not search the web and do not try to remember view counts.\n" + ONE_LINE,
    "surprise": FILMS % "Which one goes more against what ordinary people believe?",
    "people": FILMS % "Which one is more about people an ordinary viewer would feel something for: somebody in danger, in trouble, "
                      "cheated, or trying something risky?",
    "pictures": FILMS % "Which one puts the stronger picture in your head at once: a thing or a place you can see?",
}
LINKS = """Read card.txt in this folder: a plan for a short film in five steps, in time order. Look at the four links between its
steps (step 1 to 2, step 2 to 3, step 3 to 4, step 4 to 5).
LINKS: Y if the later step fixes the fault that the card gives for the step before it. N if it is only the next event.
NUMBER: Y if the NUMBER line gives a value for both steps and the later value is clearly better for the JOB. N if a value is
missing for either step, or the later one is about the same or worse. Match the values to the steps by their year or name.
Judge only what the card says. Do not search the web. Print one line, nothing else, exactly like this:
LINKS: Y N Y Y | NUMBER: N Y Y Y"""
ABOUT = """Read videos.txt in this folder: numbered YouTube videos. For every video decide, from its title and channel: is it mainly
about %s? A video that only touches the subject, or is about something else, is N. Do not search the web.
Print one line per video, nothing else: the number, a space, then Y or N. Do all of them, in order."""


def load():
    return json.loads(MATRIX.read_text(encoding="utf-8"))


def save(data):
    head = json.dumps({k: v for k, v in data.items() if k != "stories"}, ensure_ascii=False, indent=1)[:-2]
    rows = ",\n".join("  " + json.dumps(s, ensure_ascii=False) for s in data["stories"])
    MATRIX.write_text(f'{head},\n "stories": [\n{rows}\n ]\n}}\n', encoding="utf-8", newline="\n")


def find(data, name):
    return next((s for s in data["stories"] if s["name"].lower() == name.lower()), None) or sys.exit(f"No card called {name}.")


def yardstick(data, story):
    """The first 26 stories in the file. Every story plays the same ones, so that a score still means the same when the matrix
    grows: with eight strong new stories in the deck, one old title fell from 80% to 54%."""
    return [s for s in data["stories"][:26] if s is not story]


def scores(data, story):
    """1 to 5 in each column: one, plus one for every cut the result has reached."""
    return {c: 1 + sum(story["raw"][c] >= cut for cut in col["cuts"]) for c, col in data["columns"].items()}


def total(data, story):
    weight = {c: col["weight"] for c, col in data["columns"].items()}
    return 100 * sum(n * weight[c] for c, n in scores(data, story).items()) / (5 * sum(weight.values()))


def rank(data):
    done = sorted((s for s in data["stories"] if "raw" in s), key=lambda s: (-total(data, s), -s["raw"]["title"]))
    print(f"{'':18s}" + "".join(f"{c:>9s}" for c in data["columns"]) + "    total")
    print(f"{'counts':18s}" + "".join(f"{'x' + str(col['weight']):>9s}" for col in data["columns"].values()))
    for n, s in enumerate(done, 1):
        print(f"{n:2d} {s['name']:15s}" + "".join(f"{v:9d}" for v in scores(data, s).values()) + f"{total(data, s):9.0f}  {s['state']}{', told already' if s.get('told', {}).get('yes') else ''}")
    for s in data["stories"]:
        if "raw" not in s:
            print(f"   {s['name']}: not scored yet")


def agy(prompt, file, text):
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, file).write_text(text, encoding="utf-8")
        return subprocess.run(["agy", "-p", prompt, "--model", MODEL, "--disable-slash-commands", "--sandbox"], cwd=folder,
                              capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900).stdout


def marks(answer, letters, count):
    got = {int(n): m for n, m in re.findall(rf"(?m)^\s*(\d+)[.:)]?\s+([{letters}])\b", answer)}
    if set(got) != set(range(1, count + 1)):
        sys.exit(f"The judge answered {len(got)} of {count}. Nothing was saved; run it again.")
    return got


def duels(column, texts, runs):
    """How often each text wins when everybody plays everybody, in three parts per run. Every story must come by equally often:
    when one was in every third pair, the judges answered differently, and 82% became 58%."""
    parts = []
    for _ in range(runs):
        deck = [p if random.random() < .5 else p[::-1] for p in combinations(dict.fromkeys(texts), 2)]  # "None" may be there twice
        random.shuffle(deck)
        parts += [deck[n::3] for n in range(3)]

    def judge(pairs):
        text = "\n".join(f"{n}. A: {a}\n   B: {b}" for n, (a, b) in enumerate(pairs, 1))
        got = marks(agy(ASK[column], "pairs.txt", text), "AB", len(pairs))
        return [(pairs[n - 1], pairs[n - 1]["AB".index(m)]) for n, m in got.items()]

    with ThreadPoolExecutor(6) as pool:
        played = [game for part in pool.map(judge, parts) for game in part]
    return {t: round(sum(won == t for _, won in played) / sum(t in p for p, _ in played), 3) for t in texts}


def search(phrase):
    fields = "\x1f".join(["%(id)s", "%(view_count)s", "%(duration)s", "%(channel)s", "%(title)s"])
    out = subprocess.run(["uvx", "yt-dlp", f"ytsearch25:{phrase}", "--flat-playlist", "--no-warnings", "--print", fields],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180).stdout
    rows = [r for r in (line.split("\x1f") for line in out.splitlines()) if len(r) == 5 and r[1].isdigit() and r[2].replace(".", "").isdigit()]
    return rows or sys.exit(f"YouTube gave nothing back for: {phrase}. This is a failed search, not a zero.")


def views(phrases):
    with ThreadPoolExecutor(6) as pool:
        found = {r[0]: r for rows in pool.map(search, phrases) for r in rows if float(r[2]) >= 240 and int(r[1]) >= 1_000_000}
    return sorted(found.values(), key=lambda r: -int(r[1]))


def score(data, story):
    others = yardstick(data, story)
    raw = {"now": story["now"]["score"]}
    for column, show in SHOW.items():
        mine = show(story)
        raw[column] = duels(column, [mine] + [show(s) for s in others], 4 if column == "title" else 2)[mine]
        print(f"{column}: wins {raw[column]:.0%}")
    big = views(story["phrases"])
    listed = "\n".join(f"{n}. {r[4]}  [channel: {r[3]}]" for n, r in enumerate(big, 1))
    judged = [marks(agy(ABOUT % story["subject"], "videos.txt", listed), "YN", len(big)) if big else {} for _ in range(2)]
    raw["subject"] = round(sum(list(j.values()).count("Y") for j in judged) / 2)
    print(f"subject: {raw['subject']} of {len(big)} big videos are about it")
    card = "\n".join([f"JOB: {story['job']}", "STEPS: " + " / ".join(story["steps"]),
                      "WHAT WAS WRONG WITH STEPS 1 TO 4: " + " / ".join(story["faults"]), f"NUMBER: {story['number']}"])
    lines = [re.search(r"LINKS:\s*((?:[YN]\s*){4})\|\s*NUMBER:\s*((?:[YN]\s*){4})", agy(LINKS, "card.txt", card)) for _ in range(2)]
    if None in lines:
        sys.exit("A judge did not answer on the links. Nothing was saved; run it again.")
    for column, part in (("chain", 1), ("number", 2)):
        raw[column] = sum(line[part].count("Y") for line in lines) / 2
        print(f"{column}: {raw[column]:g} of 4")
    story["raw"] = {c: raw[c] for c in data["columns"]}
    save(data)


def page(data):
    keep = ("id", "name", "state", "title", "surprise", "steps", "faults", "number", "people", "first", "now", "told", "raw", "owner", "future")
    stories = [{k: s[k] for k in keep if k in s} for s in data["stories"] if "raw" in s]
    columns = {c: {"weight": col["weight"], "cuts": col["cuts"]} for c, col in data["columns"].items()}
    text = json.dumps({"columns": columns, "stories": stories}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    old = PAGE.read_text(encoding="utf-8")
    new, n = re.subn(r'(<script type="application/json" id="matrix">).*?(</script>)', lambda m: m[1] + text + m[2], old, flags=re.S)
    if n != 1:
        sys.exit("The page has no place for the matrix.")
    PAGE.write_text(new, encoding="utf-8", newline="\n")
    print(f"{len(stories)} stories put into {PAGE.name}. Now republish it.")


if __name__ == "__main__":
    command, args = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    if command == "rank" and not args:
        rank(load())
    elif command == "score" and len(args) == 1:
        data = load()
        score(data, find(data, args[0]))
        rank(data)
    elif command == "titles" and len(args) > 1:
        data = load()
        story = find(data, args[0])
        others = [s["title"] for s in yardstick(data, story)]
        won = {title: duels("title", [title] + others, 2)[title] for title in args[1:]}
        for title in sorted(args[1:], key=lambda t: -won[t]):
            print(f"{won[title]:5.0%}  {title}  ({len(title)} characters)")
    elif command == "views" and args:
        for r in views(args):
            print(f"{int(r[1]) / 1e6:6.1f}M  {r[3][:24]:24s}  {r[4][:90]}")
    elif command == "page" and not args:
        page(load())
    else:
        sys.exit(__doc__)
