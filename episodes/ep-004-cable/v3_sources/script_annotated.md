# The Cable (ep-004, the first Atlantic cable, about 12 minutes): annotated script

Fact base: `facts.md` (rows F1–F46). Every number, date, name and quote traces there.
Whole-video question (opened 1b, answered 6b): how did a wire that died within weeks become the thing that carries
almost everything we say to each other?
Owner rule (2026-11-22): keep only the facts and people the story needs. Named people: Whitehouse, Thomson,
Montgomerie, Siemens, Field (ship names stay on screen labels only). Nobody else is named.

**Kit grammar** (as ep-001 to ep-003, `kit/KIT_API.md` §13):
- **DATE** = top-left date label (`Kit.setDate`), plain. Every scene names it.
- **REASON** = top-right chapter icon bar (`Kit.setReason`), this episode's five icons:
  0 THE FAULT (lightning bolt), 1 THE GUM (leaf), 2 THE OCEAN (two ships bow to bow), 3 THE SHIP (one big ship,
  five funnels), 4 THE FLOOR (a glass thread with a spark of light). `-1` = all muted.
- **Two signals, always drawn the same way.** Today's signal = small teal **1** and **0** tokens that turn into
  short teal light dashes inside a glass thread. The 1858 signal = a single copper-orange **pulse dot** that crawls
  along a copper line, and blurs into a wide faint smear when it is weak.
- **The gum** (gutta-percha) = amber-brown paper with a soft sheen, always the middle layer of the cable.
- **Rising number:** a small paper chip, "ONE MESSAGE ACROSS THE ATLANTIC", first shown in 1b and updated in 5b and
  6b: BY SHIP ≈ 10 DAYS → 1858: 98 WORDS IN 16 HOURS → 1866: ≈ 12 MINUTES → TODAY: ≈ 1/30 SECOND.
- **LIFT** finished elements off (`Kit.exit(..., { style: "lift" })`). Themes: navy ocean for the sea and maps,
  cream paper for explanation, dark slate for 2b's failure and 5b's lost cable.
- **Quotes** go on a plain serif quote card with the source line under it, no added emphasis.

## 1a Down, not up

[VISUAL: Cream. DATE: TODAY. REASON: -1. A paper hand holds a paper phone. At "your voice", a small sound wave leaves the phone. At "going up", the wave climbs to a paper cell tower and on up to a paper satellite, then down to a second tower and phone on the far right. Dotted path, labelled small: "WHAT MOST OF US PICTURE".]

Call someone on the other side of an ocean, and picture where your voice goes. Most of us see it going up: from the phone to a tower, from the tower to a satellite, and back down on the far side.

[VISUAL @ "That is not": A red paper strike lands across the satellite path; the satellite lifts off. At "for your phone", the tower stays, the phone glows. At "by radio", a short radio arc between phone and tower, label "RADIO". At "a cable in the ground", the view drops below the street: the signal runs down the tower's leg into a buried cable.]

That is not what happens. The tower is there for your phone. It catches your voice by radio, usually from a few miles away at most. Soon after that, your call is in a cable in the ground.

[VISUAL @ "Your voice is now": Close on the buried cable, cut open. The sound wave breaks into a stream of teal 1 and 0 tokens. At "flashes of light", each token snaps into a short teal light dash inside a glass thread. At "as thin as a hair", a hair laid beside the thread for scale. At "to the coast", the camera pulls up into a paper map: the light dashes race inland roads to a coastline, and the coast's label lands: "LANDING STATION". At "into the sea", the cable leaves the beach and slides down a depth slope into the dark.]

Your voice is now a stream of ones and zeros. Under the street, they become flashes of light in a thread of glass, about as thin as a hair. The light runs to the coast, and at the coast, it goes into the sea.

[VISUAL @ "The cable on the sea floor": Navy. The cable lies on a dark sea floor; a cross-section pops beside it, with a garden hose cutout for scale: "≈ 2 CM ACROSS". At "ninety-nine percent", pull out to a flat world map: one line lights, then dozens, then the whole web of cables between continents, label "MORE THAN 99% OF DATA BETWEEN CONTINENTS". At "this way", the stream of teal dashes keeps running along one Atlantic line.]

The cable on the sea floor is about as thick as a garden hose. More than ninety-nine percent of the data that crosses between continents travels this way.

[PAUSE 3s]

## 1b August 1858

[VISUAL: Navy map of the North Atlantic. DATE: 1858. REASON: -1. All modern lines fade except one, which turns copper: Valentia, Ireland, to Newfoundland. Pins land on the two ends. At "pulses of electricity", one copper-orange pulse dot sets off along it.]

The first cable across an ocean was laid in 1858, from Ireland to Newfoundland. It did not carry light. It carried pulses of electricity, along a copper wire.

[VISUAL @ "On the sixteenth": DATE: 16 AUGUST 1858. Camera pushes in from the wide Atlantic to the Irish end (VALENTIA), the cable line running across the centre of frame. A paper telegram card lands centre: "QUEEN VICTORIA → PRESIDENT BUCHANAN · 98 WORDS". At "one word at a time", the card's first word lifts off as a copper pulse dot and the camera tracks with it across the ocean to Newfoundland; a second dot follows, then a third, each a separate pulse with a gap between. A large HOURS counter centre-bottom ticks 00 → 16 h while the words keep leaving one by one; a small tally "WORD 3 OF 98" climbs. At "sixteen hours", the counter lands on 16 h and holds.]

On the sixteenth of August, Queen Victoria sent a message to the American president. It was ninety-eight words long. It crossed one word at a time, and it took sixteen hours to get through.

[VISUAL @ "Sixteen hours": Centre frame, two big paper counters side by side. Left, a paper steamship on a long dotted line: "BY SHIP · ≈ 10 DAYS", ten day-tiles stacked. At "less than a day", right: "BY CABLE · 16 HOURS", and the ten tiles collapse into one. The rising-number chip then settles bottom-left: "ONE MESSAGE ACROSS THE ATLANTIC · BY SHIP ≈ 10 DAYS · 1858: 98 WORDS IN 16 HOURS".]

Sixteen hours sounds slow. But until that week, news crossed the Atlantic by ship, and it took about ten days. Now it took less than a day.

[VISUAL @ "People went wild": DATE: 17 AUGUST 1858. Night. Camera pushes in from a wide New York street (paper crowds, flags, parallax layers) to City Hall, centred. At "fireworks", layered paper fireworks burst behind the roofline. At "on fire", a paper flame catches the cupola. At "fell through", the paper statue of Justice tips and drops behind the roof with a puff of smoke.]

People went wild. In New York, the celebrations were so big that the fireworks over City Hall set the building on fire. Its roof burned, and the wooden statue of Justice on top fell through into the hall below.

[VISUAL @ "On the first": DATE: 1 SEPTEMBER 1858. A long paper parade crosses the bottom of the frame: flags, a float with a coil of cable. Above it, the copper line on the map: the pulse dot slows and blurs into a faint smear. At "dead", the line goes dark from the middle outward. Hold.]

On the first of September, the city held a parade for the cable. Those same days, its signals were fading. Within weeks, the line was dead.

[VISUAL @ "How does a wire": Cream. A serif headline card: "How did a wire that *died* become the thing that carries almost everything?". At "almost everything", the dark copper line and the bright modern web sit side by side under it.]

How does a wire that died within weeks become the thing that now carries almost everything we say to each other?

[PAUSE 3s]

## 2a Inside the wire

[VISUAL: Cream. DATE: 1858. REASON: 0. A length of paper cable slides in and is cut open; the layers pull apart one by one on their words. At "copper wire", the copper core glows. At "brown gum", the amber-brown layer wraps it. At "iron wire", tarred hemp and the iron strands close around it. Labels: "COPPER · CARRIES THE CURRENT", "GUM · KEEPS IT IN", "IRON · KEEPS IT IN ONE PIECE".]

To see what went wrong, cut the cable open. At its heart was copper wire, to carry the current. Around it was a coat of brown gum, to keep the current in. Outside that came tarred hemp and iron wire, to keep the cable from snapping.

[VISUAL @ "The gum was": Close on the gum layer. At "in a hurry", coils of cable stack up in a yard. At "summer sun", a paper sun comes up over the coils; the gum layer in the cut-away sags and goes soft and uneven. At "softened", a magnifier shows a thin spot in the gum.]

The gum was the weak point. The cable had been made in a hurry, and much of it sat waiting for months, some of it out in the summer sun. The sun softened the gum.

[VISUAL @ "And the distance": The copper line across the map again. A sharp copper pulse leaves Ireland; at "faint and blurred", it arrives in Newfoundland as a wide, low smear. Beside it, a paper operator squints at a dial that barely moves.]

And the distance made it worse. Over two thousand miles of wire, a sharp pulse of current came out of the far end faint and blurred, like a shout heard across a valley. The operators could barely read it.

[PAUSE 1.5s]

## 2b Push or listen

[VISUAL: Cream, split frame. DATE: 1858. REASON: 0. Left: a name card "WILDMAN WHITEHOUSE · THE COMPANY'S ELECTRICIAN" (small anonymous paper figure, no likeness). At "push harder", a big paper induction coil; a voltage needle swings up: "≈ 2,000 VOLTS".]

Two men had two answers. Wildman Whitehouse, the company's electrician, was a surgeon who had taken up electricity. His answer was to push harder. He sent the signal with big induction coils, at up to about two thousand volts.

[VISUAL @ "William Thomson": Right side: Thomson portrait (Kit.portrait), name card "WILLIAM THOMSON · LATER LORD KELVIN". At "a tiny mirror", a small mirror on a thread. At "a spot of light", a beam reflects off it onto a paper scale and the spot swings with each faint pulse.]

William Thomson, the man later known as Lord Kelvin, had the opposite answer: listen better. He built a tiny mirror on a thread. The faintest current turned it, and a spot of light reflected from it swung across a scale.

[VISUAL @ "Thomson's mirror": Dark slate. The cut-away cable from 2a. At "pressing on", the voltage needle pins and the copper core glows hot. At "gave way", a pinhole opens in the soft gum. At "into the sea", copper-orange current leaks out of the hole into the dark water. The pulse dot stops.]

Thomson's mirror could read what was left of the signal. But Whitehouse's voltage was pressing on a coat of gum that was already weak. Somewhere along the cable, it gave way, and the current leaked out into the sea.

[VISUAL @ "Historians": The two halves of the frame side by side: the sun-softened coils and the voltage coil. At "finished it", the coil card stamps over the coils. Hold.]

Historians still argue over how much of the blame was his. The cable was already sick. The voltage finished it.

[VISUAL @ "So everything": Close on the amber-brown gum layer alone, turning slowly. At "where did it come from", it lifts away, leaving a question mark of gum.]

So everything had hung on that thin coat of gum. Where did it come from?

[PAUSE 3s]

## 3a The machete

[VISUAL: Navy map, then cream. DATE: SINGAPORE, 1840s. REASON: 1. A pin drops on Singapore. At "under the sea", a short paper wire dips into a blue water tank and sparks fizz out of its ordinary coating.]

Go back fifteen years, to Singapore. In the early 1840s, no coating then known could keep the current in for long under the sea.

[VISUAL @ "William Montgomerie": Cream. A name card "WILLIAM MONTGOMERIE · SURGEON, SINGAPORE" (small paper figure, no likeness). At "a machete", a paper parang with a dark amber handle slides in. At "hot water", the handle dips into a steaming bowl and droops soft. At "set hard", it lifts out and stiffens. At "sap of a forest tree", a label: "SAP OF A FOREST TREE".]

William Montgomerie was a surgeon there. Someone showed him a machete with a handle made of a hard gum. Dip it in hot water, and it went soft as clay. Let it cool, and it set hard again. It came from the sap of a forest tree.

[VISUAL @ "In 1843": DATE: 1843. A paper parcel travels on a dotted line from Singapore to London. At "surgical tools", the parcel opens on small splints and a moulded handle. At "no idea", hold on the parcel.]

In 1843, he sent samples to London. He had splints and surgical tools in mind. He had no idea what he had found.

[PAUSE 1.5s]

## 3b The press

[VISUAL: Cream. DATE: BERLIN, 1847. REASON: 1. Siemens portrait (Kit.portrait), name card "WERNER SIEMENS". At "press", a paper screw press: a bare copper wire goes in one side and comes out the other wrapped in one smooth amber-brown coat. At "Siemens, the company", a small paper workshop sign "SIEMENS & HALSKE · 1847" and beside it a plain modern label "SIEMENS".]

In Berlin, a young Prussian army officer named Werner Siemens saw what else the gum could do. Warm, it could be pressed around a wire in one seamless coat. Siemens built a press to do it. That same year, 1847, he started a small telegraph workshop. It grew into Siemens, the company that still carries his name.

[VISUAL @ "In seawater": Navy. The amber-coated wire lies in water; no sparks this time. At "the English Channel", a map of the Channel: a short line draws from Dover to Calais, and a pulse dot crosses it cleanly.]

In seawater, the gum did not rot, and the current stayed in. Within a few years, a cable coated in it lay under the English Channel, and it worked.

[VISUAL @ "But the gum": Dark green forest of paper trees. At "cut down", the trees fall one by one, each leaving a stump that bleeds a thin amber line. At "sixty-nine thousand", a counter: "≈ 69,000 TREES · TWO YEARS OF EXPORTS (1847 ESTIMATE)". At "were gone", the island of Singapore on the map turns bare, and the collecting moves further into the forest.]

But the gum had a price. To collect it, the trees were cut down and drained. One estimate from 1847 put two years of exports at about sixty-nine thousand trees. Within a few years, the big trees on Singapore island were gone.

[VISUAL @ "The Channel": Map pulls out from the short Channel line to the whole North Atlantic. Labels: "THE CHANNEL ≈ 20 MILES", then "THE ATLANTIC ≈ 2,000 MILES". Hold.]

The Channel is about twenty miles wide. The Atlantic is about two thousand. Could the gum cross that?

[PAUSE 3s]

## 4a The merchant

[VISUAL: Cream. DATE: NEW YORK, 1854. REASON: 2. Field portrait (Kit.portrait), name card "CYRUS FIELD · PAPER MERCHANT". At "thirty-three", a small paper ledger closes.]

In 1854, a New York paper merchant took it on: Cyrus Field. He had made his fortune, and retired at thirty-three.

[VISUAL @ "The cable was": Navy map. Two paper warships, one British, one American, each with a coil in its hold labelled "HALF". At "meet in the middle", they sail to one point in mid-ocean. At "sail apart", the plan is drawn as two dotted arrows from that point, east and west. Label: "THE PLAN".]

The cable was too big for any one ship, so it was split between two warships, one British and one American. The plan was to meet in the middle of the ocean, join the two halves, and sail apart, one ship to Ireland and one to Newfoundland, paying out cable behind them.

[PAUSE 1.5s]

## 4b The splice

[VISUAL: Dark navy, rough sea. DATE: JUNE 1858. REASON: 2. HMS AGAMEMNON rolls in paper waves. At "ten days", a small day counter ticks to 10. At "forty-five men", a row of small paper figures, several of them tipping. Restraint: no injuries drawn.]

In June 1858, on the way out, the fleet ran into a storm that lasted about ten days. On the British ship, forty-five men were hurt, and part of the cable was damaged.

[VISUAL @ "On the twenty-ninth": Calm navy map. DATE: 29 JULY 1858. The two ships meet at one point; a paper splice joins two cable ends between them. At "turned away", they part: AGAMEMNON east, NIAGARA west, and the copper line draws in both directions at once from the middle. At "two miles down", a small depth slope under the line: the cable sinking out of sight.]

On the twenty-ninth of July, in mid-ocean, the two ships joined the ends. Then they turned away from each other, one east to Ireland and one west to Newfoundland, with the cable running out over their sterns day and night. If it snapped now, it was gone, two miles down.

[VISUAL @ "A week later": DATE: AUGUST 1858. Both ends land: pins pop on Valentia and Trinity Bay. At "the start", the 98-word telegram card from 1b comes back, small. At "silence", the line goes dark again, faster this time.]

A week later, both ends were ashore. That is the cable you met at the start: ninety-eight words in sixteen hours, and within weeks, silence.

[VISUAL @ "Then America": At "went to war", a small paper flag of the Union and the Confederacy faces off. At "seven years", the date label ticks from 1858 to 1865. Hold.]

Then America went to war with itself. The cable waited seven years.

[PAUSE 3s]

## 5a The giant

[VISUAL: Navy. DATE: 1865. REASON: 3. The GREAT EASTERN slides in, huge: five funnels, six masts, paddle wheels; the 1858 warships appear beside it, small. At "a failure", a paper passenger ticket tears in half. At "the whole cable", her hold opens: one giant coil.]

The ship was the Great Eastern, by far the biggest ship in the world. She was built to carry passengers, and as a liner she was a failure. But her hold could take the whole cable, and the coal to carry it across.

[VISUAL @ "And this time": On deck, a small cabin: Thomson's mirror and spot of light on its scale, the spot swinging cleanly with each pulse. Name card returns small: "WILLIAM THOMSON · ON BOARD".]

And this time, Thomson was on board, with his mirror. The signal would be read, not forced.

[PAUSE 1.5s]

## 5b The hook

[VISUAL: Dark slate sea. DATE: AUGUST 1865. REASON: 3. The Great Eastern paying out cable westward on the map; the copper line stops two days short of Newfoundland. At "snapped", the end whips over the stern. At "sank", a depth profile: the loose end falls down into very deep water. At "and failed", a paper grapnel on a rope goes down, drags the floor, and comes up empty.]

In the summer of 1865, two days short of Newfoundland, the cable snapped and slid over the side. It sank in water two miles deep. They lowered hooks on ropes to fish it up, and failed.

[VISUAL @ "A year later": Navy map. DATE: 27 JULY 1866. A second copper line draws all the way across and lands at a pin: "HEART'S CONTENT, NEWFOUNDLAND". At "Field sent", a quote card: "The cable is laid, and is in perfect working order." · source line "Cyrus Field, 27 July 1866".]

A year later they came back with a new cable. On the twenty-seventh of July 1866, it reached Heart's Content in Newfoundland, and Field sent word: the cable "is laid, and is in perfect working order."

[VISUAL @ "Then the Great Eastern": Depth profile again. The ship sails back to the spot of the 1865 break. At "lowered a hook", a long rope runs down and down into the dark. At "fished it up", the grapnel catches the old cable and slowly lifts it to the surface. At "both of them worked", two copper lines lie across the map, each with a clean pulse dot running.]

Then the Great Eastern did something even harder. She sailed back to where the 1865 cable had gone down, lowered a hook on a rope two miles long, and fished it up off the floor of the ocean. The crew joined it to new cable and carried it the rest of the way. Before the summer was out, there were two cables across the Atlantic, and both of them worked.

[VISUAL @ "At about eight words": The rising-number chip returns and adds a line: "1866: ≈ 12 MINUTES". Hold.]

At about eight words a minute, the Queen's message would now have taken about twelve minutes.

[PAUSE 3s]

## 6a Glass for copper

[VISUAL: Navy world map. DATE: TODAY. REASON: 4. The two 1866 lines stay; around them, line after line draws until the full modern web is back, label "≈ 600 CABLES". At "light, in glass", one cable's cross-section: glass threads at the centre with a thin copper layer around them (label "COPPER · POWERS THE AMPLIFIERS"), teal light dashes in the glass.]

Since then, the sea floor has filled with cables, about six hundred of them today. Now light, in glass, carries the signal.

[VISUAL @ "But a modern cable": Side by side, the two cut-aways: 1858 (copper, gum, iron) and today (glass, thin copper, a plastic coat, armour). Matching layers link with thin lines: "CARRIES THE SIGNAL", "KEEPS THE SEA OUT", "KEEPS IT IN ONE PIECE". At "plastic", the amber gum layer fades into a pale plastic one.]

But a modern cable is the same idea: a thread to carry the signal, a coat to keep the sea out, and armour. The gum lasted for most of a century, until plastic took its place.

[VISUAL @ "Ships still": A modern cable ship on a navy sea. At "lowers a hook", a grapnel on a rope goes down into the dark exactly as in 5b, and lifts a cable to the surface.]

Ships still lay the cables. And when one breaks, a ship still goes out, lowers a hook, and fishes it up off the sea floor.

[PAUSE 1.5s]

## 6b Down, not up

[VISUAL: Cream, then underground, then navy. DATE: TODAY. REASON: -1. The opening animation in reverse: the paper phone in a hand, the voice wave, the tower, then down the tower's leg into the ground, the 1 and 0 tokens turning to teal light dashes, out along the coast and down the slope into the sea.]

So when you call someone across an ocean, your voice does not go up. It goes down: to the tower, into the ground, and out along the bottom of the sea.

[VISUAL @ "Queen Victoria's": The rising-number chip fills the frame, all four lines: "BY SHIP ≈ 10 DAYS · 1858: 98 WORDS IN 16 HOURS · 1866: ≈ 12 MINUTES · TODAY: ≈ 1/30 SECOND". At "a thirtieth of a second", the last line lights teal.]

Queen Victoria's ninety-eight words took sixteen hours. Today, the same words cross the Atlantic in about a thirtieth of a second. Getting there took twelve years, one cable that died, and the big trees of Singapore.

[VISUAL @ "The first cable": The Atlantic floor in the dark. The modern web glows faintly with teal dashes. Among the lines, one dark copper line lies still. Calm hold, no new motion.]

The first cable lasted a few weeks. Its descendants carry almost everything. They lie where it lay, in the dark, on the floor of the sea.

[PAUSE 3s]
