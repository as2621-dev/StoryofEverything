"""The answers to the owner's 47 notes on cut v1, one short line each -> review/notes-v1.answers.json (used by the script page v5 now, and by the review page of cut v2 later).
state: done = the words changed, or the new scene is on the page; voice = the words are done, the new picture is built with the new voice; kept = left as it is, with the reason"""
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parent
A = """
0-1 | 0a | done | | Now it just says "On a space station".
0-3 | 0a | done | | Line removed. It now ends with "It was the coldest thing ever measured."
0-5 | 0b | done | 1 | New channel intro, 4.4 seconds, right after the opening question. The single flying atom is gone: hot chocolate, water and ice now show fast and slow atoms.
0-7 | 0b | done | 2 | The stairs now start in a warm room at 70 °F, pass melting ice and your freezer, and go down to absolute zero.
1-1 | 1a | done | 3 | The men walk, the horse steps and the wheels roll.
1-2 | 1a | done | 3 | They saw up and down and pull the blocks out with tongs.
1-5 | 1a | done | 4 | It was a small building of its own, often over a pit. The words now say so, and we see it from outside and then cut open.
1-7 | 1a | done | 5 | The pile now shrinks day by day on the ship. No record says how much was left, so the words say "plenty left to sell", not half.
1-14 | 1b | done | | The part now starts with "But he did not give up."
1-15 | 1b | done | 6 | The horse walks, a man follows the cutter, and two men push the blocks along.
1-19 | 1b | done | 7 | Sun and moon pass, leaves fall, the pond freezes, and Tudor walks up and down, waiting.
2-2 | 2a | done | | Removed.
2-7 | 2a | voice | | More time for it: we follow the liquid once around the loop, one short step after the other.
2-15 | 2b | done | | Lettuce and the ice trains moved to chapter 1. Chapter 2 now says: ice melts, a machine keeps cooling, so cold can travel without stopping.
2-16 | 2b | voice | | Told your way: somebody rushes in, lies down next to the patient and gives blood right away.
2-18 | 2b | voice | | Bags in the picture of today. The first blood bank in 1937 really used glass bottles; bags came in 1950.
2-21 | 2b | voice | | Air conditioning is in, with Texas and Florida. The child stands at one end of the stairs beside the temperature scale, and we see the whole staircase.
3-2 | 3a | voice | | New start: air is a mix of gases, each one is useful, and oxygen had to be baked out of a powder, which was very expensive.
3-5 | 3a | voice | | New: every liquid boils at its own temperature, so the gases boil off one after another.
3-6 | 3a | voice | | The problem is now said clearly: at 108 below zero, the liquid in his machines freezes solid, and everything stops.
3-7 | 3a | voice | | Each machine is now a loop of its own, and each one cools the next.
3-12 | 3a | voice | | The air now goes around in a closed loop, and every round starts colder than the one before.
3-17 | 3b | done | | Removed.
3-21 | 3c | voice | | The child walks down, and you read the temperature on every stair, as in clip 2.
3-22 | 3c | voice | | New: why helium needs the most cold, and how liquid air cooled hydrogen and hydrogen cooled helium. Three tanks, each one lower, with the scale on the left.
3-24 | 3c | done | | Removed.
3-25 | 3c | voice | | Every stair has its temperature on it, and the scale on the left shows where we are, as in clip 2.
3-30 | 3c | done | | I checked: 4.2 kelvin is 7.6 °F above the bottom, so it is eight Fahrenheit steps, or about four in kelvin. The words now say why they look easy and are the hardest.
4-3 | 4a | voice | | New explanation: ping-pong balls slow down a bowling ball, and light does the same to an atom.
4-4 | 4a | voice | | Simpler: whichever way the atom goes, the light pushes it back.
4-5 | 4a | done | | Removed.
4-6 | 4b | voice | | One use, told properly: how falling atoms found a tunnel.
4-7 | 4b | voice | | The same: only the tunnel is left, told step by step.
4-8 | 4b | kept | | You wrote "I don't think we need to simplify this", so the line stays as it is. Tell me if you meant the opposite.
5-4 | 5a | done | | Removed.
5-5 | 5a | done | | Removed.
5-6 | 5a | done | | Removed.
5-7 | 5a | done | | Removed.
5-10 | 5a | done | | Removed. The script does not name China any more.
5-12 | 5b | done | | Removed.
5-13 | 5b | done | | Removed.
5-14 | 5b | done | | It now says how cold in kelvin: zero point, eleven zeros, then a nine and a seven. Nobody can reach absolute zero, and nobody knows how close you can get.
5-15 | 5b | done | | Removed.
6-3 | 6a | done | | The shaft near Chicago is gone. It just says that cold atoms could help us find out what dark matter is.
6-5 | 6a | voice | | Shorter and simpler. The picture climbs back up past everything we have seen.
6-6 | 6b | done | | No step number any more. For an ice cream, Tudor needed a pond, a ship and three weeks at sea. You just open a door.
6-7 | 6c | done | 8 | The whole world of our banner comes alive, with the pelican, the train and a rocket.
"""
notes = json.loads((R / "notes-v1.2026-12-29.json").read_text(encoding="utf-8")); clips = {c["id"]: c for c in json.loads((R / "clips.v1.json").read_text(encoding="utf-8"))}; out = []
for l in A.strip().splitlines():
    i, sec, state, clip, reply = re.split(r"\s*\|\s*", l.strip(), maxsplit=4)
    n = notes["v1-" + i]; d = n.get("data", n); out.append({"id": "v1-" + i, "at": round(clips["v1-" + i]["start"], 1), "sec": sec, "state": state, "clip": int(clip) if clip else None, "said": next(d[k] for k in ("text", "note", "comment", "body") if d.get(k)), "reply": reply})
assert {o["id"] for o in out} == set(notes) and len(out) == len(notes), set(notes) ^ {o["id"] for o in out}
assert not [o["id"] for o in out if len(o["reply"].split()) > 40]
(R / "notes-v1.answers.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
from collections import Counter
print(len(out), Counter(o["state"] for o in out), "in clips:", sum(o["clip"] is not None for o in out)); print(out[2]); print(max(out, key=lambda o: len(o["reply"].split()))["id"])
