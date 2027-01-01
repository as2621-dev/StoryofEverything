# ep-008 The Helicopter: brief

**Status, 31 December 2026:** cut v1 of the whole film (15:00) is finished and waits for the owner's notes on its review page: https://claude.ai/artifact/AmuUpsjEArZ3gBD4f7W6tu (db collection `notes-v1`). Their go, in the chat on 30 and again on 31 December: "proceed with the video". Files, checks and known flaws: `DELIVERABLES.md`.

**How the film is made.** Its source is `final_v1/src/`, a text copy of `build_r1/`, which git leaves out. One file for every scene (`cN/<scene>.js`), all of them driven by the words of the voice: `plan8.py` says which scene starts on which word, `snd_a.py` to `snd_c.py` hold the sounds. `build.py cN` builds a part, `render_all.sh` renders parts, `build_x.py` puts all corrected seconds into one extra part, so that they need only one turn at the renderer. Then `final_v1/mix.py` (sound), `final_v1/assemble.py` (the film), `review/build_cut_v1_page.py` (the review page), `final_v1/to_drive.py` (Drive). Checks: `final_v1/checks.sh` (flicker, flashes, the picture at every word), `final_v1/strip.sh` (one still a second), `final_v1/check_voice.py` (Whisper on this PC), `final_v1/watch.sh` (one viewing by Gemini).

**Pictures.** 54 were planned for the words, 20 of them are on the page of script 1. For the film 33 sheets of loose figures and empty places were made (`art/gen2.py`), so that people and machines can move; `art/cut1.py` and `art/cut2.py` cut them out. The owner allowed 34, so one is left.

**What differs from the plan below:** Everest 2005 and the thin air moved from the builder to the drone, the tower in Toronto is out, the lost man and
the whale are one sentence, the students of 2022 are out.

## The job of outline 3

The owner, in the chat, 29 December 2026:

> In helicopter video - the engine, the tail and the jet looks very similar. can you merge these then add new topics help me
> figure out what it will be?

So: make one chapter out of the engine, the tail and the jet, put new topics into the free places, and help the owner choose them.
They did not object to the opening (Leonardo, then Mars), and they did not answer the question about the title.

**The recommended five.** Leonardo's page stays the thread. The five red circles become five questions, each one crossed off
with its machine drawn beside it, and every chapter is in another world:

| | Circle | Chapter | Where and what |
|---|---|---|---|
| 1 | Can it fly at all? | **The toy** | A living room in Iowa, 1878. As in outline 2. |
| 2 | Can it carry us? | **The builder** (engine, tail and jet in one) | Igor Sikorsky's life in one chapter: the rubber band at 12, too heavy at 20, the small rotor on the tail at 50. (He was 83 when a helicopter climbed higher than Everest in June 1972 and died that October: check both before using it.) France 1907, the building blocks and the swivel chair stay. The jet engine and Everest get one short scene, because thin air prepares Mars. |
| 3 | Can it help? | **The rope** (new) | It can stand still in the air and let down a line. Two men pulled out of the storm in 1945 (checked), the top of the CN Tower set in 1975, rhinos flown upside down to a safer home. This is "why they are important". |
| 4 | Can it fly without us? | **The drone** (new as a chapter on Earth) | Oxygen up Everest and trash down, lost people found in the dark, a flight through the breath of a whale, perhaps thousands of drones that draw pictures in the night sky. This is "the next frontier". |
| 5 | Can it fly on another planet? | **Mars** | The crash in the test chamber, MiMi Aung, 19 April 2021, the cloth from the Wright brothers' airplane. As in outline 2. |
| End | | | The very efficient helicopter (the man who pedals, Canada 2013), Titan with NASA's Dragonfly in 2034, the child with the paper screw. |

The chain: it flies, but only as a toy; it carries us, so what do we do with something that can stand still in the air; it helps, but
somebody always has to sit in it; without us it can go where nobody can go; so it can go to Mars.

**Spares to show on the page, so the owner can swap:** the flying taxi (a very efficient helicopter in every street, their own wish),
the dragonfly (animals could hover long before us, Leonardo watched them, NASA's next one has that name), the night sky, the pilot
(both hands and both feet, you can try it on your chair).

An AI ranked twenty possible chapters without knowing this plan and came to the same five (`agy/v3/topics_1.out.md`). It also says: Mars
and Titan are too alike to be two chapters, so Titan stays in the ending.

**Done already**
- Outline 2 is frozen: `outline-v2.html` and `outline_build/v2/`. Work in `outline.html` and `outline_build/`.
- Research for the new chapters, not checked on the source pages yet: `agy/v3/facts_rope.out.md` (rhinos, tower, goats, storm) and
  `agy/v3/facts_drone.out.md` (whales, night sky, where the drone comes from, lost people, Everest, places nobody can go).
- `facts.md` has 53 checked rows (H1 to H53). New rows start at H54. H20, H21, H30, H34 and H35 are about drones on Earth.
- All words of outline 2, to merge from: `agy/outline2_text.md`.
- No notes and no comments were on the page on 29 December.
- Leonardo on the four-winged flier, from his notebooks (https://archive.org/download/noteboo00leon_202308/noteboo00leon_djvu.txt): "The
  pannicola flies with four wings, and when those in front are raised those behind are lowered. ... In order to see the flying with four
  wings go into the moats and you will see the black pannicole." Still to check: that this is a dragonfly, and that it is not on the page
  with the screw.

**What critics kept saying about outline 2** (29 to 32 of 40): the end is crowded; a second question in the opening (Everest) splits it;
"What it gave us" must not be the last thing in a chapter; the step from the first chapter to the second is the weakest.

**The page.** The same link: https://claude.ai/artifact/1qwx64aueecD7iCda3GRwh, slug `06d590a1-93c0-48cb-8832-95cc3c04a55c`, live version
`1798579480-d740`. First `list_files`, then `publish_files` with slug and base version. Notes collection `outline-v3`. Drive folder
`ep-008-helicopter/outline-v3`. Rows for outline 2 in the lists stay, marked as replaced.
**On the page and in the reply:** say first that the three are one chapter now, then the five chapters, then the spares, and what they
have to choose. The title is still open (proposal: "A Helicopter Flew on Mars. Why Can't One Take You Up Everest?").

How a page is made and checked: `reference/outline-how-to.md`.

**The plan further down is from before outline 1.** Its opening and its ruler beside Everest are gone. This part, `facts.md` and the
newest outline are right wherever it says something else.

## What the owner asked for on 29 December 2026

> No I don't like the opening. I think the opening should be that Leonardo da Vinci is experimenting with his helicopter concept
> and then 700 years later we are using the helicopter on Mars. How do we get from there to a helicopter on Mars? What is the
> trajectory and then we need a structure around it.

## What the owner asked for (28 December 2026)

> Here I like the idea of "Why can't we just take a helicopter to the top of Everest?" But here we are going to probably
> describe: the history of helicopters / why they are important / how they work / how they were discovered / the role of
> helicopters and an extraterrestrial thing / what happens if the helicopter becomes really efficient and then the drones.
> A drone is the next frontier of helicopters.

Standing wishes: many children watch; the whole story, from how it began to far in the future; what each step is good for;
plain words; time order; end on the best picture; about 12 and a half minutes; five chapters, called out.

## The story

**Title:** Why Can't We Just Take a Helicopter to the Top of Everest?

**Two threads hold it together**
1. *How high?* The top of Everest is a line across the screen. Every machine is measured against it.
2. *One man:* Igor Sikorsky. At 12 he builds a small helicopter with a rubber band. At 20 he builds a real one and it fails,
   then another, and it fails too. At 50, in another country, he flies. This closes the gap the matrix showed: nobody to follow.

| | Scene | How it works | Good for | What stops it |
|---|---|---|---|---|
| **Opening** | 2005: a helicopter stands on the top of Everest for 3 minutes 50 seconds. So it can be done. Why can't we just take one? | An airplane has to rush forward to stay up. A helicopter spins its wings instead, so it can stand still in the air. | | |
| **1. The toy**, about AD 320 to 1901 | A child in China spins a stick with blades and lets go. In 1878 a father in Iowa brings home a toy helicopter; his boys are Wilbur and Orville Wright. In Kyiv, Igor, 12, builds one with a rubber band. | Every blade is tilted. It pushes air down, and the air pushes it up. | Fun, and the idea. The Wrights said this toy started it for them. | It can't lift a person. |
| **2. The hop**, 1907 to 1910 | France: a man goes up two feet, and four men have to hold the machine. Kyiv, 1909: Igor's machine weighs 100 pounds more than it can lift. The next one lifts itself, but not him. He gives up and builds airplanes. | An engine turns big blades. | It shows that a machine can lift a person. | Nobody can steer it. And when the blades turn one way, the body wants to turn the other way. |
| **3. The small rotor on the tail**, 1939 to 1949 | Connecticut, 1939: Igor, 50, lifts off, tied down with cables. November 1945: a storm breaks a barge apart, no boat can get there, the police call his factory. A helicopter pulls both men up on a line. | A small rotor on the tail pushes sideways and stops the spin. Tilt the big one, and you fly that way. | Getting people out of places nobody else can reach. | 21,220 feet in 1949, almost 8,000 below the top. The heavy engine runs out of breath. |
| **4. The light jet engine**, 1955 to 2005 | 1956: Jean Boulet brings an exhausted climber down from Mont Blanc in a storm. 1972: he climbs to 40,820 feet, the engine dies, and he glides down like a maple seed. 2005: back on Everest, and now we understand it. | The same air is thin twice: less for the blades to push, less for the engine to breathe. | Mountain rescue, fires, work at sea. | The thin air (blades, engine and people all need it), the wind and the rules: this type is allowed up to 23,000 feet. *Corrected 28 December:* this row first said there was "only just power for one man" on Everest. That was wrong; the pilot says taking off again was "very easy". |
| **5. The drone**, 2021 to today | Everest, spring 2026: drones bring oxygen up and trash down, past the ice where people die. Mars, 2021: a four-pound helicopter flies 72 times. | Electric motors need no air to breathe. A computer keeps it level. Nobody is on board. | Medicine, parcels, finding people, 3.5 tons of trash off Everest. | The battery is soon empty, and it can't carry a person far. |
| **What comes next** | *Really efficient:* in 2013 a man lifts himself by pedaling, 11 feet up, for 64 seconds. The prize had Igor's name, and nobody had won it for 33 years. Then flying taxis, three more for Mars, and Titan in 2034. | Four huge blades that turn slowly need very little power. | | |

**Last picture:** Titan, a moon of Saturn. The air is four times thicker than ours and everything weighs a seventh. A child
lets go of the spinning toy from chapter one, and it goes up and up. Then the logo card.

## Facts, checked on 28 December 2026

| Fact | Source |
|---|---|
| Toy from China, described about AD 320 | https://en.wikipedia.org/wiki/Bamboo-copter |
| 1878, toy helicopter of paper, bamboo and cork with a rubber band; the Wrights later called it the spark | https://en.wikipedia.org/wiki/Wright_brothers |
| Igor: by 12 a small helicopter with a rubber band; 1909 machine lifted 357 pounds and weighed 457; 1910 machine lifted itself, 400 pounds, but no pilot; New York 30 March 1919; born 1889 | https://en.wikipedia.org/wiki/Igor_Sikorsky |
| First flight 14 September 1939, tied with cables, he flew it himself; free flight May 1940 (13 or 24 May, sources differ) | https://en.wikipedia.org/wiki/Vought-Sikorsky_VS-300 |
| 29 November 1945: barge on Penfield Reef, two men, call to the factory, a second helicopter with a new hoist; the hoist jammed with the second man 30 feet below, and they flew him to the beach like that | https://www.thisdayinaviation.com/29-november-1945/ |
| Wind near 60 miles an hour, boats could not get there. (The page says it was Thanksgiving; that was a week earlier, see H37 in `facts.md`) | https://lockheedmartin.com/en-us/news/features/2026/the-rescue-that-changed-search-and-rescue-forever.html |
| 21,220 feet, 21 May 1949 | https://en.wikipedia.org/wiki/Sikorsky_S-52 |
| Everest 2005: stripped helicopter, the pilot on a diet, type allowed up to 23,000 feet | https://verticalmag.com/features/landing-everest-didier-delsalle-recalls-record-flight/ |
| Everest drones, spring 2026: over 10 tonnes flown, 3.5 of them trash; on foot the way takes 6 to 7 hours | https://kathmandupost.com/money/2026/06/04/on-everest-drones-are-saving-lives-not-stealing-jobs |
| Mars: first flight 19 April 2021, 72 flights, planned for 5 | https://en.wikipedia.org/wiki/Ingenuity_(helicopter) |
| Pedal helicopter: 13 June 2013, 64.11 seconds, 11 feet, 154 feet across, prize since 1980 | https://en.wikipedia.org/wiki/AeroVelo_Atlas |
| Flying taxi: on 14 December 2026 the first flights between two landing places in Dubai, about 10 minutes, no paying passengers yet | https://www.ainonline.com/aviation-news/futureflight/2026-12-14/joby-flies-first-evtol-route-between-dubai-vertiports |
| Titan: Dragonfly to leave in July 2028 and arrive in 2034 | https://en.wikipedia.org/wiki/Dragonfly_(Titan_space_probe) |

The two feet of 1907, the mountain rescue of 1956, the flight of 1972, the thin air and the three helicopters for Mars were
checked for the first, narrower outline. It is on the page [Next film and topics](https://claude.ai/artifact/4dyX4RYSeJkPQ6zK977Zoo)
("The Helicopter, the first outline"), with its sources in the list below it.

## Be careful

- **Lives saved by helicopters:** nobody has counted. Sikorsky's own people say one to three million, a cautious guess is well
  above 100,000. Leave the number out.
- **"You could fly on Titan with wings on your arms":** it comes from a book and a student paper, not from NASA. If we use it,
  say that some people have worked it out.
- **Nobody has landed on the top since 2005:** only one source. Leave it out.
- **1945 was the first rescue with a hoist,** not the first helicopter rescue (that was 1944, in Burma).
- **Berlin 1938** (two rotors on long arms) is Nazi Germany. It can be one sentence, without flags, because Mars uses the same
  trick again.
- **The last picture is a drawing of an idea.** Nobody has flown a toy on Titan.
- Check the flying taxis again right before the script: paying passengers may fly by then.
