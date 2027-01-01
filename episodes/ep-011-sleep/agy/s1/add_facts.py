"""Adds the last part to facts.md. Run from episodes/ep-011-sleep. Refuses to run twice."""
import pathlib

p = pathlib.Path("facts.md")
t = p.read_text("utf-8")
assert "| S74 |" not in t, "already there"
t = t.replace("Rows from S41 on were added for the script and found on 30 December 2026.",
              "Rows from S41 on were added for the script and found on 30 December 2026; rows S74 to S78 came last, after the first critic and the first fact check.")
t = t.rstrip("\n") + """

# After the first checks of the script (30 December 2026)

**How to say it:**
- The sleeper of 2021 is "a young man", never "a student": the page gives his age and where people were found, not what he does. The nap itself was before 2021, so "a few years ago".
- Loomis: the waves went up and down between a few states, not in one fixed order. So the script does not say "in the same order" or "a plan".
- The cave: there were lamps, an alarm clock and a waiter who brought lunch. So not "nothing told them" but "no sun told them".
- The headband reads the brain waves, it does not draw them. It can tell when somebody is most likely dreaming.
- November 2026: she could not change the dream. She was woken because somebody was watching and always woke her after a signal, not because anybody understood that it was a call for help. She counted on that.
- The two doctors of 1987 were not the first who worked on the dream itself (1978 and 1985 are earlier). So "told people how", not "had the idea".
- The man on Mars time was a flight director, not the driver. So "worked with a robot car on Mars".
- Mars: 180 days is a fast trip, nine months is usual. So "half a year or more".

| Row | What it proves | Words on the page | Source |
|---|---|---|---|
| S74 | who the sleeper of 2021 was, and that it was his favorite video game | 19-year-old American participant; the participant reported dreaming about his favorite video game; recruited by word of mouth, online forum | [Konkoly and others, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8162929/) |
| S75 | lamps on the space station for the morning and for bedtime | blue-shifted light promotes alertness (useful in the morning; red-shifted light triggers sleepiness (helpful at bedtime) | [Scientific American](https://www.scientificamerican.com/article/casting-light-on-astronaut-insomnia-iss-to-get-sleep-promoting-lightbulbs/) |
| S76 | the three children on Mars time | 13-year-old Braden, 10-year-old Ashlyn and 8-year-old Devyn; Ashlyn has the most difficulty sticking to the Mars rhythm; She tends to wake up too early; Braden thrives on the weird hours | [AP, August 2012](https://www.mprnews.org/story/2012/08/19/news/mars-time) |
| S77 | how long it takes to Mars | A one-way trip to the Red Planet would take nine months | [Space.com](https://www.space.com/24701-how-long-does-it-take-to-get-to-mars.html) |
| S78 | why they woke the woman, and that she could not change the dream | the standard protocol was to wake the participant within a minute of any LRLR signal; no instructions were given regarding a distress signal; definitely not being able to control the dream; knowing that the technician was "there, reachable" | [How to end a nightmare, November 2026, the full report](https://osf.io/preprints/psyarxiv/exhtc_v1/) (PDF read by hand) |
"""
p.write_text(t, "utf-8", newline="\n")
print("rows S74 to S78 added")
