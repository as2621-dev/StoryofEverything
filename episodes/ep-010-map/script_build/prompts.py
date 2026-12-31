"""Builds the prompts for the fact check and the critics from a narration file, with the time of every scene.

python episodes/ep-010-map/script_build/prompts.py <narration.md> <fact|critic> <out.md>
"""
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parents[1]
text = pathlib.Path(sys.argv[1]).read_text("utf-8")
t, out = 0.0, []
for title, body in re.findall(r"^## (.*?)\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S):
    pause = sum(float(x) for x in re.findall(r"\[PAUSE ([\d.]+)s\]", body))
    words = len(re.findall(r"[A-Za-z0-9'’]+(?:-[A-Za-z0-9]+)*", re.sub(r"\[[^\]]*\]", "", body)))
    end = t + words / 152 * 60
    out.append(f"## {title} (about {int(t // 60)}:{int(t % 60):02d} to {int(end // 60)}:{int(end % 60):02d})\n{body.strip()}\n")
    t = end
script = "\n".join(out)

FACT = """You are a strict fact checker. Below is the narration of a film for children and grown-ups about maps. Today is 30 December 2026.

Go through it sentence by sentence. Look hardest at every sentence with a word like first, only, never, nobody, still, most, always, every, largest, almost everyone, and at every date, number, name, place and quote. For each of these, search the web for a good source that says something else. A page that repeats a claim is not proof: look for the page that corrects it. Check also that what is said about how a thing works is right (the shadow and the two sticks, the peel and the flat map, the two lines that cross at the tower, the echo, the finger and the star).

Report ONLY sentences that are wrong, misleading, or where good sources disagree. For each one give:
1. the sentence, word for word;
2. what is wrong with it, in one or two sentences;
3. the right fact, and the smallest change to the sentence that makes it right, in the same plain words;
4. the full address (URL) of the page you opened, and the exact sentence from that page.

Rules:
- Do not list sentences that are right. Do not comment on style, length or story.
- Do not report anything from memory alone. If you could not open a page for it, put it in a separate list at the end called "From memory, not checked".
- If you cannot search the web at all, say so in the first line.
- If you find nothing wrong, say "Nothing found" and name the ten sentences you searched for.

Already known and decided, so do not report again: the clay tablet was copied from an older one and is not called the oldest map; the library's ships are left out; nobody knows exactly how long the unit of length of Eratosthenes was, so the film says "about right"; Syene is not exactly where the sun stands straight above you, so it says "people said"; Mercator took the islands at the North Pole from older stories; two others measured the distance of a star at almost the same time as Bessel, so he is not called the first; the star map of December 2026 is made from the first 66 months; the largest map does not cover the whole sky; the marker on the hill and the hail happened in 1742, before the king's order of July 1747; the comparisons (three weeks on foot, the coin, the cookie, sixty years of counting, two eyes) are our own sums, so check the arithmetic but do not ask for a source.

THE NARRATION

"""

CRITIC = """You are a hard, fair script critic for the YouTube channel Story of Everything Interesting: flat paper-cut animation, one calm narrator, films of about 12 to 15 minutes. Many viewers are about ten years old. You have not seen this script before. Do not search the web and do not use tools. Do not check facts, that is done by others. Do not be polite. If something is good, one word is enough.

What the owner of the channel wants, from earlier films:
- plain sentences that a curious ten-year-old understands on first hearing; no jargon, no side stories, no trivia, no lines that sound like a machine wrote them ("hold on to that thought", "here is the thing", "it was not just a map, it was ...", groups of three adjectives, a lesson at the end of a chapter);
- time order; the first story told in full scenes; a real example before how it works; one worked example per idea; an inventor's who, what they wanted and why, why the usual way would not do, and how; what the invention changed; chapters that do not look alike; short late chapters; the end on the best picture;
- it opens with the first try, cuts to today, and asks how we got from there to here;
- every chapter is called out ("Chapter one, the shadow."), and the five names are read before chapter one. These lines, the closing line about following the channel, and the five chapters themselves are fixed. Do not ask to change them. The owner has also approved their order (the stars come after the sea, with one step back in time to 1837) and a longer chapter four (about two and a half minutes): do not count these two against item 11.
[PAUSE] marks silence for a picture.

Give me exactly these seven parts:

1. THE CHECKLIST. Score every one of the 20 items below with 0, 1 or 2, as a table: number, score, one line of evidence from the script. It was written for films of 20 to 30 minutes about survival and war: read it in the sense of this channel. Item 11 is the list of what the owner wants, above. For item 3 count only people whose names are spoken in more than one paragraph. For item 20 the closing line about following is allowed. Then the total out of 40.
2. THE TEN-YEAR-OLD. List every sentence that a ten-year-old would not understand on first hearing, or where they would ask "what?" or "why?" and get no answer. For each: the sentence, the problem in a few words, and a better sentence in the same plain voice.
3. THE MACHINE. List every sentence that sounds written and not spoken, or like a machine, or like a poster. For each: the sentence and a better one.
4. BORED. Give the times where a child looks away, and why. For each, say what to cut or move.
5. THE FIVE EXPLANATIONS (toothpicks, peel, tower, echo, finger). For each, one line: does it work by ear alone, yes or no, and if no, what is missing.
6. THE LINKS. For each step from chapter to chapter, one line: does the question pull you on? If not, a better last sentence.
7. THE FIVE CHANGES that would help most, in order. For each: what to replace, word for word, and the new text. New text must be as short as the old one or shorter, and may not bring in new facts.

THE 20 ITEMS

"""
kind = sys.argv[2]
prompt = FACT + script if kind == "fact" else CRITIC + (here / "agy/guide_part10_copy.md").read_text("utf-8").split("**Passing Threshold:**")[1].split("\n---")[0].join(["Pass:", ""]) + "\n\nTHE SCRIPT\n\n" + script
pathlib.Path(sys.argv[3]).write_text(prompt, "utf-8", newline="\n")
print(kind, len(prompt.split()), "words, film about", f"{int(t // 60)}:{int(t % 60):02d}")
