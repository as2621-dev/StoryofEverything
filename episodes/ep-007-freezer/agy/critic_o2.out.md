Based on [outline_draft.md](file:///E:/Youtube/Story%20of%20Everything/episodes/ep-007-freezer/agy/outline_draft.md), [facts_v2_copy.md](file:///E:/Youtube/Story%20of%20Everything/episodes/ep-007-freezer/agy/facts_v2_copy.md), and [guide_part10.md](file:///E:/Youtube/Story%20of%20Everything/episodes/ep-004-cable/build_r5/agy/guide_part10.md) (found in `ep-004-cable/build_r5/agy/`, not in this folder):

---

### 1. FACTS

1. **Line:** `"Pluto is 387 degrees below zero."`
   **Row:** Section 1 table (`Pluto, on average | −387`). Goes slightly further by omitting "on average".
   **Fix:** `"Pluto averages 387 degrees below zero."`

2. **Line:** `"Two hundred years ago, the coldest thing you could buy was a block of ice from a pond."`
   **Row:** No row (common knowledge that natural winter ice was the only commercial cold, though it came from rivers and lakes too).
   **Fix:** `"Two hundred years ago, the coldest thing you could buy was natural ice cut from a winter pond or river."`

3. **Line:** `"So there is a bottom: 459 degrees below zero, where they could not go any slower."`
   **Row:** C1 (`−459.67 °F`) and Section 1 (`492 steps`). Contradicts both: `32 − (−459) = 491`, not `492`, and `−459.67` rounds to `460`.
   **Fix:** `"So there is a bottom: almost 460 degrees below zero, where they could not go any slower."`

4. **Line:** `"What it gave us: cold drinks, ice cream, and food that stays fresh in summer."`
   **Row:** No row for `"cold drinks"` (C12 covers ice cream and fresh food). Common knowledge; safe to keep.

5. **Line:** `"What it gave us: food from the other side of the world, medicine that keeps, ice rinks in July."`
   **Row:** No row for `"medicine that keeps"` (common knowledge for modern fridges, though anachronistic next to 1882). Ice rinks are in C30 (Linde), not Ch. 2.
   **Fix:** `"What it gave us: food from the other side of the world, and later, medicine that keeps and ice rinks in July."`

6. **Line:** `"Air does not, however hard you squeeze."`
   **Row:** C26 (`Squeezing turns air liquid only below about −221 °F. Above that it stays a gas, however hard you squeeze.`). Contradicts C26 by omitting the temperature condition.
   **Fix:** `"At room temperature, air does not, however hard you squeeze."`

7. **Line:** `"And one gas is still a gas down here: helium."`
   **Row:** Contradicts C40 (and Ch. 4 of the outline itself). Where nitrogen freezes (`−346 °F`), **hydrogen** and **neon** are also still gases.
   **Fix:** `"Further down, hydrogen turns liquid too, until only one gas is left: helium."`

8. **Line:** `"liquid air cools hydrogen until it is a liquid, liquid hydrogen cools the helium, and then trick two does the rest, round after round."`
   **Row:** C40 (`75 liters of liquid air, then 20 liters of liquid hydrogen, then helium`). Goes further and is wrong: liquid air (`−320 °F`) cannot liquefy hydrogen (`−423 °F`); it only pre-cools it for trick two.
   **Fix:** `"liquid air cools hydrogen so trick two can turn it into a liquid, liquid hydrogen cools the helium, and trick two does the rest."`

9. **Line:** `"lift a train that goes 375 miles an hour."`
   **Row:** C44 (`reached 375 miles an hour`). Goes slightly further (that was a test-track record, not everyday speed).
   **Fix:** `"lift a train that has reached 375 miles an hour."`

10. **Line:** `"5. The light, 9:00 to 11:10. Less than the width of an atom left"`
    **Row:** C70 (`with stairs 7 inches high ... "far less than the width of an atom"`). Detaches the number from the staircase scale and applies the 2026 record to the 1985/1995 chapter.
    **Fix:** `"5. The light, 9:00 to 11:10. On our staircase, far less than the width of an atom left (by 2026)."`

11. **Line:** `"It could carry sunshine from the desert to a city far away."`
    **Row:** No row (C65 only says a wire that loses no electricity without being cooled). Common engineering idea, though "carry sunshine" is metaphor.
    **Fix:** `"It could carry solar power from the desert to a city far away."`

12. **Line:** `"until 2025 their atoms were not cold enough."`
    **Row:** C65 (`until a Harvard team got five times colder in 2025`). Goes slightly further by implying 2025 solved it.
    **Fix:** `"for years their atoms were not cold enough—until a team got five times colder in 2025."`

---

### 2. PHYSICS FOR CHILDREN

* **Evaporation (`"the fastest bits fly off"`):** Actually **right**, not wrong. Both liquid evaporation and evaporative cooling of trapped atoms work because the fastest-moving particles escape, lowering the average speed of what stays. (Minor nit: inside a fridge pipe the liquid *boils into gas*, it doesn't `"dry up"` into air.)
* **Squeezing and letting out (Ch. 2, Ch. 3, Ch. 5):** **Wrong in three ways.**
  1. `"Air does not, however hard you squeeze"` is false below −221 °F (see Fact #6).
  2. `"squeeze it, then let it out"` skips the crucial middle step: squeezing *heats* the gas. If you don't cool it back down while squeezed, letting it out puts you right back where you started.
  3. Calling a spray can (mostly boiling liquid propellant), Linde's valve (Joule-Thomson cooling from molecules pulling apart), and the space cloud (releasing a magnetic trap so atoms expand) the same `"trick two"` mixes up three different mechanisms.
  **Fix (Ch. 3):** `"Squeeze the air, let its heat escape, then let it expand through a tiny opening. Pulling the crowded bits apart slows them down a little."`
  **Fix (Ch. 5):** Don't call it `"trick two"`—say `"Then gently turn off the trap so the cloud spreads out, slowing the atoms down even more."`
* **Light that cools (`"Each bit of light gives an atom a tiny push, so whichever way it goes, light pushes back"`):** **Wrong.** Six identical beams pushing from all sides cancel out (and random kicks would heat the atoms). It only works because the lasers are tuned *slightly below* the frequency the atom absorbs, so an atom only absorbs light from the beam it is moving **toward** (Doppler shift).
  **Fix:** `"The lasers are tuned so an atom only catches light from the beam it is moving toward—so whichever way it goes, light pushes back."`
* **`"Less than the width of an atom left"`:** **Wrong as written.** Temperature is not a length; dropping the staircase scale makes it sound like an atom's width is a temperature.
  **Fix:** `"On our staircase, far less than the width of an atom above the floor—a few trillionths of a degree left."`
* **`"Nothing turns liquid any colder, so there is nothing left to dip things in"`:** **Wrong on both counts.** Helium-3 liquefies colder than helium-4 (3.2 K vs. 4.2 K), and you *can* still dip things in pumped liquid helium or a helium-3/helium-4 dilution fridge down to thousandths of a degree. The real wall is that touching *any* liquid or container wall keeps atoms too warm.
  **Fix:** `"Helium is the last gas to turn liquid, just 8 steps from the bottom. You can chill that bath a few steps further, but to get almost to the floor, nothing can touch the atoms at all—you have to float them in empty space."`
* **The wire (`"let cold atoms play the part of the electricity"`):** **Wrong.** They don't model "electricity" in general; neutral atoms trapped in a grid of laser light stand in for **electrons** hopping through a metal crystal.
  **Fix:** `"scientists trap cold atoms in a grid of light and let them act like electrons moving through a metal."`
* **Laser cooling vs. Bose-Einstein condensate (Ch. 5):** **Yes, the outline mixes them up.** Putting the atomic clock (C57), the tunnel-finding gravity sensor (C58), and slow light (C56) right after the BEC and space-BEC paragraphs makes it sound like all three need a BEC. The clock and the 2022 Birmingham tunnel sensor use **laser-cooled atoms**, not a BEC (BEC interactions actually hurt clock accuracy); only the 38 mph slow-light experiment used a BEC.
  **Fix:** `"Cooling atoms with light gave us atoms slow enough to measure: a clock that would be one second off in 30 billion years, and a sensor that found a tunnel under the ground... Inside a condensate itself, scientists even slowed light down to 38 miles an hour."`
* **Bonus physics error (Ch. 4):** `"liquid air cools hydrogen until it is a liquid"` is physically impossible (liquid air is ~77 K; hydrogen boils at 20 K). Fixed in Fact #8.

---

### 3. STORY (Score against [guide_part10.md](file:///E:/Youtube/Story%20of%20Everything/episodes/ep-004-cable/build_r5/agy/guide_part10.md))

1. **No Throat-Clearing in Minute 1:** **0** — Opens with a space-trivia countdown and an explicit five-chapter table of contents; no human or vessel in motion in the first 15 seconds.
2. **The Whole-Video Question by 1:30:** **2** — Explicitly asks `"How did we get from there to here, and what is all that cold good for?"` before 1:10 and holds it open through the finale.
3. **3–4 Named Characters Maximum:** **1** — Names seven people (Harrison, Whitson, Linde, Onnes, Wieman, Bose, Einstein); none recur across chapters, making the cast episodic.
4. **Explain the Machine Early:** **2** — Tricks 1 and 2 are taught in Ch. 2–3 and pay off 4–6 minutes later in Ch. 5's climax (only laser cooling is taught on the spot).
5. **State the Plan Before It Fails:** **0** — Setbacks (the *Dunedin* airflow failure, Linde's 18° limit, Onnes's empty-looking glass) arrive without first stating what the protagonist expected to work.
6. **Overlapping Chapter Questions:** **1** — Every chapter ends with a forward question, but each completely closes the prior chapter first in a rigid template instead of overlapping.
7. **Scene-Question Cadence:** **1** — Ch. 4 has a brief mystery with the empty-looking glass, but Ch. 3 and Ch. 5 read as linear explainers plus payoff lists with no mid-chapter dilemmas.
8. **The 60-Second Concrete-Object Rule:** **2** — Grounded in specific objects and quotes throughout (hay-packed ice, metal type, captain on a rope, tin bucket, teacup, lamp, metal ring, 330-ft shaft).
9. **Build False Safety & Hope Spots:** **0** — No Irony Pedestal in Act 1 and no Hope Spot before a darkest hour; the structure is a steady ladder of wins.
10. **Track One Rising Number:** **2** — Tracks `"steps left"` down the 492-step staircase across all five chapters, sharpened by the 75-year vs. 118-year slowdown.
11. **Channel-Specific Structural Compliance:** **1** — `guide_part10.md` only specifies rules for *History of Old America*, *The Stranded Files*, and *Marked in Red*, not *Story of Everything Interesting*, so full compliance cannot be verified from this checklist.
12. **The Long-Long-Short Rhythm:** **2** — Even at outline stage, paragraphs end on crisp 2–6 word punches (`"People made it."`, `"The meat gets there frozen."`, `"So you stop."`).
13. **Cause-and-Effect Links:** **1** — Strong *But/Therefore* links between chapters, but flat internal templates (`How / What it gave us / Why it stops here`) and 3-item application lists in Ch. 5 and the End.
14. **Human-Scale Number Translation:** **1** — Translates the cabinet, teacup, and 330-ft shaft well, but leaves 180 tons, 1,000 mph, 30 billion years, and the opening's sub-zero numbers raw.
15. **Zero Melodramatic Label Adverbs:** **2** — Zero melodramatic adverbs or instances of *unfortunately*; clean, restrained prose.
16. **No Speculative Hedging or Vague Quantifiers:** **2** — No invented psychology, no filler quantifiers, and proper hedging (`"The story goes"`) on Harrison.
17. **Read the Record Against Itself & Admit Gaps:** **2** — Both quotes are ≤25 words and vivid; Harrison's legend is hedged and scientific unknowns are admitted plainly.
18. **Zero Tonal Whiplash or Meta-Interruptions:** **1** — Consistent documentary tone, broken only by the meta preview `"The five chapters come up: the ice, the fridge, the air, the helium, the light."`
19. **Scripted Acoustic Pauses & Visual Grounding:** **1** — Every section has concrete `On screen:` visual grounding, but no reveal pauses are marked yet.
20. **Four-Step Decompression & Circular Bookend:** **2** — Clean exit with no housekeeping, sharp synthesis of unintended payoffs, and a circular callback to the staircase and a kitchen freezer.

**Total: 26 / 40** (fails the 34/40 threshold and has 0s on mandatory items 1 and 5).

---

### 4. Three Changes That Would Raise the Score Most

1. **Rewrite the Cold Open (fixes Items 1 & 18):** Cut the Pluto/Moon/Nebula trivia list and the `"The five chapters come up..."` table of contents. Open in the first 15 seconds on a specific date, place, and object/vessel in motion with a paradox—either May 1833 (*Tuscany* crossing the equator twice with 180 tons of pond ice) or 5 November 2026 (a fridge-sized box in orbit holding atoms colder than anywhere in nature for 7 seconds)—then drop into the 492-step staircase.
2. **Break the `How / What it gave us / Why it stops here` template with failed plans and overlapping hooks (fixes Items 5, 6, 7, 9, 13):** Before each breakthrough, state what people expected to work and watch it fail (squeezing room-temperature air and getting nothing; Linde's first pass only dropping 18°; Onnes burning through 75 L of liquid air and 20 L of liquid hydrogen to his last flask with an apparently empty glass). Open the next wall *before* wrapping up the current chapter's payoffs so the story pulls forward instead of stopping every two minutes.
3. **Fix the physics/fact errors and translate the big numbers (passes Gate A, lifts Item 14):** Correct `−459.67 °F`, air's critical temperature, hydrogen/neon still being gases where nitrogen freezes, liquid air only pre-cooling hydrogen, Doppler-tuned laser cooling, and the laser-cooling vs. BEC split—and pair 180 tons, 1,000 mph, and 30 billion years with human-scale comparisons.
