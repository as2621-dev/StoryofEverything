# White Gold (ep-003, guano, about 12–13 minutes): annotated script, v5

Fact base: `facts.md` (rows F1–F117, excluding cut US-islands rows F34–F53 and F64) plus new facts F118–F121 below. Every number, date, name and quote traces there.
v5 spine (owner, 2026-11-22): in time order, holding back the identity of Peru's treasure as a mystery through the cold open and Chapter 1, with the reveal landing in Chapter 2 around 2:20. Farming's limit and Malthus's warning (1798), the population squeeze and worn-out soil (1800–1840), the discovery and boom on Peru's Chincha Islands (from 1840), Manuel Pardo's warning, presidency and the 1876 crash, Crookes's 1898 warning and Haber's nitrogen from the air (1909), and Norway as a short contrast.
Whole-video question (opened 1a–1b, one chain): what was piled on those three pale rocks off Peru (revealed 3a), how did the very substance that helped keep the world's farms growing bankrupt the country that owned it (answered 4c, then 6b), and when the rocks were scraped bare, how did the world escape Malthus's trap (answered 5b)?
Planted clues: three chalky white rocks off Peru looking like snow-capped peaks (1a, 2b), revealed in 3a and echoed in 6c; Malthus's "one, two, three" (1a), paid off in 6c; nitrogen locked in the air (2a), paid off in 5b; consignment borrowing up front against future cargo (3b), paid off in 4b–4c; "oil emirate" (4a), paid off in 6a; Pardo's "ten or twelve years" and "This cannot be eternal" (4a), paid off in 4c and 6c.
Named people who recur (4, at the cap): Thomas Malthus, Manuel Pardo, William Crookes, Fritz Haber. (Named in one paragraph only: Garcilaso de la Vega, Alexander von Humboldt, George Washington Peck, Henry Meiggs, Carl Bosch.)
Rising number: guano's share of Peru's budget (<10% → ≈80% → swallowed by interest → drained at default), paired with export tonnage (575k → <350k → 20k) and answered by Norway's oil fund gauge.

**Kit grammar** (as ep-001/ep-002, `kit/KIT_API.md` §13):
- **DATE** = top-left date label (`Kit.setDate`), plain. Every scene names it.
- **REASON** = top-right chapter icon bar (`Kit.setReason`), this episode's five icons:
  0 THE HUNGRY SOIL (wheat stalk), 1 THE MOUNTAIN (bare white rock silhouette in 1b until the 3a reveal, then seabird), 2 THE WARNING (hourglass), 3 THE AIR (two linked circles, N≡N), 4 THE OTHER TREASURE (oil drop). `-1` = all muted.
- **Guano** is always drawn the same way: off-white chalky paper with a faint gold edge ("white gold"). Until the 3a reveal, it appears only as unmarked white-gold rock caps—never labelled GUANO and never with birds.
  **Nitrogen** = small gold "N" tokens that rise out of soil or guano and into crops. Keep this code in every scene.
- **Malthus's two rows** (1a): a row of paper people that doubles (1, 2, 4, 8) beside a row of loaves that adds one at a time (1, 2, 3, 4). It returns in 2b, 5b and 6c.
- **LIFT** finished elements off (`Kit.exit(..., { style: "lift" })`). Themes: navy ocean for the islands and the North Sea, cream paper for explanation, ledger paper (ruled, ink) for money and law, dark slate for 3c and 4c.
- **Quotes** go on a plain serif quote card with the source line under it, no added emphasis.
- **Rising number:** a small paper gauge, "GUANO SHARE OF PERU'S BUDGET", shown in 3b (<10% → ≈80%), in a corner through 4a–4b, and drained in 4c. In 6b a second gauge of the same design, "NORWAY'S OIL FUND", only ever fills.
- **(v2)** after a cue = the scene exists in the v2 build and can be re-timed.

## 1a The trap

[VISUAL: Cream, candlelit. DATE: ENGLAND, 1798. REASON: -1. Small paper figures crowd a bakery door beneath a rising price tag. At "Thomas Malthus", pan to a paper country church in Surrey; a small figure sits at a desk, name label THOMAS MALTHUS (portrait card if a public-domain likeness is sourced; otherwise label only). At "without his name", a plain book cover: "AN ESSAY ON THE PRINCIPLE OF POPULATION · 1798 · ANONYMOUS". At "simple", quote card: "Population, when unchecked, increases in a geometrical ratio. Subsistence increases only in an arithmetical ratio." — T. R. Malthus, 1798.]

England, 1798. Bad harvests have brought food riots to the streets. In a quiet Surrey parish, a country curate named Thomas Malthus publishes a book, without his name on the cover. Its argument is simple, and grim.

[VISUAL @ "People multiply": Malthus's two rows. Paper people double on each word: 1, 2, 4, 8. Loaves add one at a time: 1, 2, 3, 4. At "more mouths than bread", the people row runs off the edge of the frame; the loaves stop.]

People multiply: one, two, four, eight. Food only adds up: one, two, three, four. Sooner or later, there would be more mouths than bread.

[VISUAL @ "He was wrong": The two rows LIFT off. A paper globe: "1800 · ≈ 1 BILLION" turns to "TODAY · OVER 8 BILLION". At "three pale rocks", the globe pulls in to Peru's desert coast and three small chalky white islands with a faint gold edge—unlabelled, no birds. At "bankruptcy", a red stamp lands on the mainland coast: DEFAULT · 1876. Calm hold.]

He was wrong about the bread. Today the earth feeds more than eight billion people, about eight times as many as in his day. Part of what first helped Europe's farms keep pace was a chalky substance piled high on three pale rocks off the coast of Peru. It made Peru rich. And that same white treasure drove Peru to bankruptcy.

[PAUSE 2s]

## 1b Five chapters

[VISUAL: Cream. DATE: TODAY. REASON: -1. Three serif headline lines stack cleanly: "What was piled on those *three rocks*?" / "How did the substance that helped the world's farms *bankrupt Peru*?" / "And when the rocks ran bare, how did the world escape *Malthus's trap*?" At "five chapters", the five icons light one by one in the bar as each is named, with icon 1 as a bare white rock silhouette.]

What was piled on those three rocks? How could the very substance that helped keep the world's farms growing bankrupt the country that owned it? And when the rocks were scraped bare, how did the world escape Malthus's trap?

This story has five chapters. The hungry soil. The mountain. The warning. The air. And the other treasure.

[PAUSE 3s]

## 2a The limit

[VISUAL: Cream. DATE: ENGLAND, 1700s. REASON: 0. Cutaway of a wheat plant with roots. Gold N tokens rise from the soil into the stalk (v2). At "every harvest", a wooden cart carries the wheat and its N tokens away; the soil's stock of tokens thins.]

Start with the soil. Crops need nitrogen to grow, and every harvest carries some of it out of the field.

[VISUAL @ "So farmers": Three small paper fields side by side, each lighting on its word: one left bare (FALLOW · RESTED A YEAR), one with a manure heap and a single N token (v2 manure heap), one with clover whose roots put N tokens back into the soil (CLOVER).]

So farmers rested their fields, spread farm manure, and planted clover, which puts nitrogen back into the dirt. It helped. But slowly.

[VISUAL @ "Around 1800": A single paper acre with a short stack of wheat sacks: "1800 · ≈ 20 BUSHELS · ≈ ½ TONNE". At "five or six times", the same acre appears beside it with a stack six times taller: "TODAY · ≈ 3 TONNES". At "the air", a paper sky packed with gold N tokens locked in pairs (N≡N), label "AIR · ≈78% NITROGEN"; the wheat reaches up and cannot take them.]

Around 1800, an English acre of wheat gave barely a fifth or sixth of what that same patch of ground yields today. The air overhead was no help. Almost four fifths of it is nitrogen, locked in tight chemical pairs that most crops cannot use.

## 2b The squeeze

[VISUAL: Cream. DATE: ENGLAND, 1801–1851. REASON: 0. Malthus's two rows return. At "almost nine million", a census card: "1801 · 8.9 MILLION"; at "nearly eighteen million", "1851 · 17.9 MILLION"; the people row doubles to match. At "Double", hold.]

Then the mouths multiplied. In 1801, England and Wales counted almost nine million people. Fifty years later, nearly eighteen million. Double.

[VISUAL @ "Because cities": The tired paper field with thin, yellowing wheat (v2). At "Waterloo", a small paper battlefield map; at "bones", paper bones lift out of it into a coarse sack labelled FERTILISER (v2).]

Because cities were swelling, farmers pushed their fields harder, and the land began to wear out. By the 1820s, European newspapers reported men digging up the battlefield of Waterloo, grinding the bones of soldiers and horses into fertiliser.

[VISUAL @ "Farmers needed": The bones sack LIFTS off. Pull out across the Atlantic to Peru's coast and the three small chalky white islands (guano code, gold edge, still unlabelled, no birds). A tiny paper ship sails toward them; the white caps gleam like snow. Calm hold.]

Farmers needed something far richer in nitrogen. They found it half a world away, piled in the open sun on three desert rocks off Peru. From out at sea, the white heaps looked like snow-capped peaks. Only they weren't snow.

[PAUSE 3s]

## 3a The mountain

[VISUAL: Navy ocean. DATE: PERU. REASON: 1 (rock silhouette). A paper map of Peru's coast; the shore shaded sand. At "almost never rains", a rain cloud drifts over and stays dry, crossed out. At "cold current", a blue band (HUMBOLDT CURRENT) runs along the coast, packed with tiny silver fish. (v2)]

Off the coast of Peru, it almost never rains. The shore is bone-dry desert. Yet the cold ocean current beside it swarms with billions of small silver fish called anchoveta.

[VISUAL @ "Millions of seabirds": Three paper birds land on a bare rock in turn, each with its name: GUANAY CORMORANT, PERUVIAN BOOBY, PERUVIAN PELICAN. Icon 1 in the REASON bar flips from the rock silhouette to the seabird. At "century after century", white-gold layers stack high on the rock while a clock spins beside them. (v2) At "Guano", the label GUANO stamps onto the white peak. Hold.]

Millions of seabirds eat those fish: cormorants, boobies, pelicans. Century after century, their droppings fall on the same small islands. Anywhere else, rain would wash them straight back into the sea. Here, nothing washes them. They bake, and harden, and keep their nitrogen. What looked like snow from the deck of a ship was a mountain of bird droppings. Guano.

[PAUSE 2s]

[VISUAL @ "On the Chincha": Split frame. Left: a white heap under rain, gold N tokens washing away. Right: the same heap under a dry sky, N tokens staying put, growing beside a paper tower block with 15 floors; label "≈ 45–50 M, IN PLACES". (v2) At "twenty to thirty times", the manure heap from 2a with one N token sits beside the guano heap stacked with N tokens; label "≈ 20–30× THE NITROGEN, WEIGHT FOR WEIGHT". (v2) At "1609", quote card: "like the peaks of snowy mountains" — Garcilaso de la Vega, *Royal Commentaries*, 1609. (v2)]

On the Chincha Islands, in places, the heaps grew as tall as a fifteen-storey building. Weight for weight, that dry crust carried twenty to thirty times the nitrogen of ordinary farm manure. Coastal Andean peoples had harvested it long before Europeans arrived. In 1609, the writer Garcilaso de la Vega said that from afar the heaps looked "like the peaks of snowy mountains."

[VISUAL @ "In 1802": Portrait card (Humboldt, black and white). DATE: CALLAO, 1802. A small paper glass jar labelled GUANO travels by ship to Europe. At "more than thirty years", a calendar strip flips thirty years; dust settles on the jar. (v2)]

In 1802, the explorer Alexander von Humboldt reached Peru and carried a sample back to Europe, where chemists soon confirmed its nitrogen. Yet for more than thirty years, almost nothing happened. The mountain sat there, waiting for a buyer.

[PAUSE 2s]

## 3b The golden age

[VISUAL: Ledger paper. DATE: 1840. REASON: 1. A paper ship loads white sacks at the Chinchas and sails to a paper map of Britain. (v2) At "one farm trial", two turnip plots side by side: a small sack "GUANO · 3 CWT" and a huge cart "MANURE · 20 TONS"; the guano plot's pile of turnips grows taller. At "two hundred thousand tons", a dock counter spins up to "200,000+ TONS · 1851". (v2)]

In 1840, a Peruvian leased the Chincha Islands and shipped a cargo to England. It worked. In one farm trial, a few sacks of guano grew more turnips than a cartload of farm manure more than a hundred times heavier. By 1851, more than two hundred thousand tons arrived in England in a single year.

[VISUAL @ "Off the Chinchas": Navy ocean. DATE: CHINCHA ISLANDS, 1853. A dense paper fleet of sailing ships crowds around the three white rocks; counter "100+ SHIPS AT ANCHOR". Long chutes angle down the cliff into a ship's open hatch, pouring clouds of chalky dust. At "bottle of hartshorn", quote card: "like entering a bottle of hartshorn to go into her interior—eyes and nose and lungs are all assailed at once." — G. W. Peck, 1854.]

Off the Chinchas, more than a hundred wooden sailing ships waited at anchor at once, bobbing for months beneath the cliffs. Workers poured the dry powder down steep cliffside chutes straight into the holds. Stepping below decks, one American visitor wrote, was "like entering a bottle of hartshorn"—old-fashioned smelling salts—where "eyes and nose and lungs are all assailed at once."

[VISUAL @ "Peru's plan": Ledger. Peru's state seal holds the guano heap. At "cash up front", a London merchant's paper hand passes a bag of coins to the seal; a dotted arrow shows white guano sacks moving the other way. (v2) At "In 1846", the paper gauge appears: "GUANO SHARE OF PERU'S BUDGET". At "less than one tenth", it reads <10% (1846); at "almost eighty", it fills to ≈80% (c. 1861), gold. (v2)]

Peru's plan looked effortless. The state owned the guano. Foreign merchant houses lent the government cash up front, then shipped and sold the cargo as its agents, letting Peru keep roughly two thirds of the profits. In 1846, guano paid for less than one tenth of Peru's national budget. Fifteen years later, it paid for almost eighty percent. A government was living on bird droppings.

[VISUAL @ "The British agents": A grand paper country house rises on a green lawn, label TYNTESFIELD. At "foreign birds", a plain verse card: "selling the turds of foreign birds". (v2) At "But a mountain", the house LIFTS off. Back to the white cliff on the Chinchas, now with a single paper shovel standing upright in it. Calm hold. (v2)]

The British agents grew rich too. One partner rebuilt a great country house, inspiring a rhyme of the day that they made their money "selling the turds of foreign birds."

But a mountain fifteen storeys high doesn't shovel itself into a ship. Somebody had to dig it.

## 3c The diggers

[VISUAL: Dark slate. DATE: CHINCHA ISLANDS, 1853. REASON: 1. A paper ship at anchor beside a cliff of guano; a small figure at the rail with a notebook, name label GEORGE WASHINGTON PECK (no likeness). At "about a thousand", rows of tiny paper figures appear on the heaps, counted up to "≈ 1,000+". (v2)]

1853. An American writer, George Washington Peck, arrives at the Chincha Islands on a guano ship and counts the men working two of the islands. There are about a thousand of them—Chinese contract labourers, driven across the choking dust by overseers with heavy whips.

[VISUAL @ "Each man": A single paper figure with a wheelbarrow at the foot of the heap. At "five tons", white blocks stack beside him to "5 TONS · EVERY DAY". At "elephant", a paper elephant stands level with the stack. At "Sundays", a calendar strip flips seven days, none crossed out. (v2)]

Each man had to dig and wheel five tons of guano a day. That is about the weight of an adult elephant. Every day, Sundays included.

[VISUAL @ "He wrote": Quote card: "Almost every week some of them commit suicide by throwing themselves from the cliff." — G. W. Peck, 1854. At "more than sixty", a small tally fills to 60+ beside "IN TWO YEARS". (v2) At "He called it", the quote card LIFTS off. Empty white heap under a hard sun. Nothing moves. (v2)]

He wrote: "Almost every week some of them commit suicide by throwing themselves from the cliff." An island superintendent told him more than sixty had died that way in two years. He called it the worst and most cruel slavery he knew.

[PAUSE 2s]

[VISUAL @ "On the mainland": Ledger. Lima's skyline in paper; gold coins stream from the islands into the state seal. The budget gauge sits in the corner at ≈80%. Calm hold.]

On the mainland, meanwhile, gold poured into Lima. The question was what Peru would do with a mountain that could not last.

[PAUSE 3s]

## 4a The spending

[VISUAL: Ledger paper. DATE: PERU, 1854. REASON: 2. Budget gauge in the corner at ≈80%. A decree card: "1854 · SLAVERY ENDED". At "head tax", a second card: "INDIAN HEAD TAX DROPPED". At "compensated", coins move from the guano seal to a row of paper landowners.]

Some of it did real good. In 1854, Peru ended slavery and dropped the head tax on its Indigenous citizens, using guano money to compensate the slave owners.

[VISUAL @ "Yet far more": Four ledger lines stamp in on their words. At "eight- to tenfold", a paper ministry building grows floor by floor: "THE STATE · ≈×8–10, 1850–1870". At "luxuries", crates stamped PARIS and LONDON land on a Lima dock. At "old claims", a stack of claim papers: "$25 MILLION · OLD CLAIMS"; at "fraudulent", several turn red. At "oil emirate", cream background; a faint paper oil derrick appears beside the guano heap. Hold on the pair.]

Yet far more vanished into the state itself. Between 1850 and 1870, Peru's government swelled roughly eight- to tenfold. Lima's rich families filled their houses with luxuries shipped from Paris and London, while millions went to pay off old claims against the treasury—some of them fraudulent. One historian compared guano-age Peru to an oil emirate. Hold on to that thought.

[VISUAL @ "Because in 1860": Ledger. DATE: LIMA, 1860. A paper hand writes a column of sums; name label MANUEL PARDO (no likeness). At "ten or twelve years", an hourglass card: "10–12 YEARS", sand starting to fall. At "cannot be eternal", quote card: "This cannot be eternal." — Manuel Pardo, 1860 (English: P. Gootenberg). At "railways", a paper rail line draws itself from the coast toward a wall of paper mountains; label PARDO'S CURE: GUANO → RAILWAYS.]

Because in 1860, a Peruvian named Manuel Pardo did the sums. Peru, he wrote, was consuming far more than it could produce, and its best guano would last perhaps ten or twelve years. "This cannot be eternal."

He proposed a cure: turn the guano into railways while the heaps still stood, so Peru could earn its living once the birds' gift ran dry. Peru did build railways. Just not the way he meant.

## 4b The railway

[VISUAL: Ledger paper. DATE: LIMA, 1870. REASON: 2. Budget gauge in the corner. Two loan certificates stamp in: "LONDON, 1870 · £11.9 MILLION" and "LONDON, 1872 · £21.5 MILLION ISSUED". At "more than thirty million", a total: "OVER £30 MILLION". At "still sitting", IOU slips pin themselves directly into the white guano heap, which is already shrinking.]

Peru put about a fifth of all its guano profits into rail lines. But instead of paying as it went, it borrowed against the guano itself. Around 1870, Peru raised two huge loans in London worth more than thirty million pounds, pledged against guano still sitting on the rocks.

[VISUAL @ "The money went": Navy-to-slate cutaway of the Andes. DATE: 1870. A paper rail line climbs from CALLAO in switchbacks; small name label HENRY MEIGGS (no likeness). At "four thousand eight hundred", an altitude scale rises beside the tracks; at "Mont Blanc", a paper Mont Blanc stands level with the summit: "≈ 4,800 M".]

The money went to an American contractor named Henry Meiggs, who promised to drive a railway straight up and over the Andes. It was meant to cross at nearly four thousand eight hundred metres—about as high as the summit of Mont Blanc.

[VISUAL @ "Now watch": Split frame. Left: the rail line creeping up the mountain. Right: the white heaps on the Chinchas shrinking layer by layer (v2). At "five hundred and seventy-five thousand", a ledger line: "1869 · ≈575,000 TONS"; at "more than a third", "1873 · <350,000 TONS" (v2). At "centuries", the heaps drop down to bare grey rock while a clock spins back centuries, then forward thirty years. Calm hold.]

Now watch the islands. In 1869, Peru shipped about five hundred and seventy-five thousand tons of guano. Four years later, exports had fallen by more than a third. The tracks were climbing into the clouds. The mountain paying for them was vanishing down to bare grey rock.

What had taken centuries to pile up was dug out in about thirty years.

[PAUSE 2s]

## 4c The crash

[VISUAL: Dark slate. DATE: PERU, 1872. REASON: 2. The budget gauge, full size. At "interest", its gold fill turns grey from the top down, label "→ INTEREST". At "first civilian president", a presidential sash card: "PRESIDENT, 1872–1876", with MANUEL PARDO under it. At "Twelve years", the hourglass card from 4a—"10–12 YEARS"—empties its last grains; under it: "1860 → 1872".]

By 1872, nearly all of Peru's guano income was swallowed by interest. That very year, Peru elected its first civilian president: Manuel Pardo. Twelve years had passed since his warning. The man who had sounded the alarm was finally in charge.

[VISUAL @ "And Pardo fought": Ledger paper, brighter tone. DATE: PERU, 1872–1875. Three paper reform cards stamp in cleanly: a row of tiny soldiers shrinks by half (ARMY CUT), a bloated ministry building trims down (SPENDING CUT · TAXES RAISED), and a map of southern Peru highlights white desert crystals (1875 · TARAPACÁ NITRATE MONOPOLY). Calm hold on the plan.]

And Pardo fought to pull Peru back from the ledge. He slashed the size of the army and trimmed the bloated bureaucracy. He raised taxes and customs duties. When guano kept shrinking, his government moved in 1875 to take over the private nitrate works in Peru's southern desert, hoping a new state fertiliser monopoly could replace the old one. For a brief moment, Peru had a reformer with a plan.

[PAUSE 2s]

[VISUAL @ "It was too late": Dark slate returns. A paper balance bar compares "GREAT BRITAIN · 1 YEAR'S REVENUE (≈ £75M)" beside "PERU (2.7M PEOPLE) · FOREIGN DEBT (≈ £35M)" — nearly half its length, stamped "LARGEST IN LATIN AMERICA". At "defaulted", the budget gauge drains to empty and the red stamp lands: DEFAULT · 1876 (v2 stamp).]

It was too late. By 1875, a country of fewer than three million people owed roughly thirty-five million pounds abroad—nearly half the entire annual revenue of Great Britain, and the largest foreign debt in Latin America. In 1876, Peru defaulted.

[VISUAL @ "The railway": The Andes cutaway returns. The rail line stops partway up the peak; label "1877 · UNFINISHED". At "creditors", the track finishes in a different ink: "1893 · COMPLETED UNDER BONDHOLDERS".]

The Andean railway stopped partway up the mountain. Its contractor died in 1877 with the tracks still short of the pass, and only sixteen years later did Peru's foreign creditors carry the line over the peaks. The white treasure that had made Peru rich had also let it borrow against tomorrow until tomorrow vanished.

[VISUAL @ "Meanwhile": A paper map of the Atacama Desert coated in white nitrate crystals. At "1879", red arrows move between Chile and Peru–Bolivia, DATE: 1879; at "Chile won", a Chilean flag settles on the desert (v2). At "how long", an hourglass card lands beside it, sand already falling. Calm hold.]

Meanwhile, Europe's farms still needed nitrogen, so buyers shifted to nitrate mined from the Atacama Desert. In 1879, Chile went to war with Peru and Bolivia, largely over those desert fields. Chile won, and became the world's new nitrogen supplier. Yet a darker question now hung over the world's wheat fields: how long would the desert last?

[PAUSE 3s]

## 5a The peril

[VISUAL: Cream, gaslight tint. DATE: BRISTOL, 1898. REASON: 3. A paper lecture hall; a small figure at a lectern, name label SIR WILLIAM CROOKES (no likeness). At "deadly peril", quote card: "England and all civilised nations stand in deadly peril of not having enough to eat." — Sir William Crookes, 1898.]

Bristol, England, 1898. One hundred years after Thomas Malthus's anonymous book, the chemist Sir William Crookes rises before the British Association with a warning. "England and all civilised nations," he says, "stand in deadly peril of not having enough to eat."

[VISUAL @ "Chile's nitrate": The Atacama map from 4c, its white crystals thinning; hourglass card: "20–30 YEARS". At "1931", a wheat-field line and a population line cross at a pin: "1931". At "one way out", the paper sky of locked N≡N pairs from 2a returns over thin wheat. At "the chemist", quote card: "It is the chemist who must come to the rescue of the threatened communities." — Crookes, 1898.]

Chile's desert nitrate, he calculates, will run out in twenty to thirty years. By his sums, the world's wheat fields can keep up with bread-eaters only until 1931. He sees just one way out—the nitrogen locked in the air above every farm. "It is the chemist," he says, "who must come to the rescue."

## 5b The air

[VISUAL: Cream. DATE: 2 JULY 1909. REASON: 3. A paper laboratory bench, a tall steel tube with pressure gauges; name label FRITZ HABER (no likeness). At "out of thin air", gold N tokens are pulled down from the paper sky, split from their pairs, and drip as clear liquid labelled AMMONIA into a glass flask. (v2)]

Eleven years later, one did. On the second of July, 1909, the chemist Fritz Haber showed visitors from the chemical firm BASF a machine on a laboratory bench. Under high pressure, it pulled nitrogen straight out of thin air and dripped clear liquid ammonia—the very form plants need—into a flask.

[PAUSE 2s]

[VISUAL @ "Crookes had given": The 1931 pin from the wheat chart returns; a second pin lands at 1909, a bracket between them: "22 YEARS TO SPARE". At "Carl Bosch", the bench scales up into a paper factory: "OPPAU · 1913".]

Crookes had given the world until 1931. The answer arrived with twenty-two years to spare. By 1913, BASF's Carl Bosch had turned that benchtop tube into a factory.

[VISUAL @ "Today": Cream. A paper globe ringed with small figures; half of them light up gold. Label: "≈ HALF OF HUMANITY · FED BY NITROGEN FROM THE AIR". (v2) At "Malthus's trap", his two rows return small; the loaves row climbs to keep pace with the people.]

Today, about half of everyone alive is fed by nitrogen pulled from the air. Malthus's trap has not closed. Nitrogen no longer had to be scraped off bare islands or dug out of deserts.

[PAUSE 2s]

[VISUAL @ "So the world": Cream. The white-gold guano heap and the faint paper oil derrick from 4a appear side by side; the derrick turns solid black. Calm hold.]

So the world escaped Malthus's trap. Yet that leaves the other half of Peru's puzzle: could it have gone another way? Sixty years after Haber's machine, another country struck a treasure of its own.

[PAUSE 3s]

## 6a The other treasure

[VISUAL: Navy ocean, grey northern light. DATE: NORTH SEA, 23 DECEMBER 1969. REASON: 4. A paper drilling rig on a cold sea; label EKOFISK. At "struck oil", a black column rises beneath the seabed. A paper map of Norway slides in at the right.]

Two days before Christmas, 1969. The oil company Phillips sends word to the government of Norway: it has struck oil beneath the North Sea.

[VISUAL @ "Norway's treasure": Split frame: the white guano heap on its rock, the black oil pool beneath its sea. Three matching labels stamp in on their words: OFFSHORE · STATE-CONTROLLED · RUNS OUT.]

Norway's treasure mirrored Peru's. It lay offshore. The state controlled it. And one day, it would run out.

[VISUAL @ "At first": Ledger, Norwegian colours. Coins flow from the rig straight into a spending column that climbs through the 1970s. At "1986", an oil-price line drops off a cliff; label "OIL PRICE · 1986". At "pants down", quote card: "we were caught with our pants down." — Øystein Noreng, economist.]

At first, Norway walked right down Peru's road, spending the oil money as fast as it came in. Then, in 1986, oil prices collapsed. As one Norwegian economist put it, "we were caught with our pants down."

The difference was what Norway did next.

## 6b The rule

[VISUAL: Ledger paper. DATE: OSLO, 1990. REASON: 4. A bound statute book opens to a law card: "22 JUNE 1990 · THE PETROLEUM FUND ACT". At "into a fund", a pipe runs from the rig to an empty gauge of the same design as Peru's, labelled NORWAY'S OIL FUND. At "invested abroad", small arrows carry coins from the fund across a paper world map.]

In 1990, Norway wrote a warning into law. Oil revenue would flow into a dedicated fund, invested only abroad, walled off from the daily budget.

[VISUAL @ "In 2001": DATE: 2001. A steel padlock closes onto the gauge beside a rule card: "SPEND ONLY THE EXPECTED RETURN · 2001: ≈4% · FROM 2018: ≈3%". A thin trickle drips from the very top while the gold column stays intact. At "Today", DATE: TODAY; the fund gauge fills to the top: "≈ $2.3 TRILLION", beside a single paper figure standing next to a tall stack of bills: "≈ $400,000 EACH".]

In 2001 came a second lock on the vault. The government may spend only what the fund is expected to earn—about three percent a year today—leaving the treasure itself untouched. Today that locked fund holds roughly two point three trillion dollars: about four hundred thousand dollars for every Norwegian.

[VISUAL @ "The match": Cream. Two cards side by side: "NORWAY, 1969 · OLD, STABLE DEMOCRACY" and "PERU, 1840s · YOUNG REPUBLIC, AFTER CIVIL WARS". At "a choice", the two gauges stand side by side: Norway's full and padlocked, Peru's empty and pinned with IOU slips.]

The match is not quite fair. Norway struck oil as an old, stable democracy, while Peru's boom hit a young republic fresh out of years of civil war. Yet the sharpest divide was a choice. Norway spends what the treasure earns. Peru spent the treasure, and mortgaged the rest.

[PAUSE 3s]

## 6c The three rocks

[VISUAL: Dark slate, then ledger. DATE: PERU, 1876. REASON: -1. Three physical objects land one by one: a paper shovel (THE DIGGERS), the drained budget gauge with DEFAULT stamp, and the unfinished rail line halted on the mountain. Calm, no new motion.]

Count what Peru's white gold truly cost. It cost the diggers of the Chinchas, worked, as that witness wrote, to death. It left Peru an empty treasury, a mountain scraped to bare stone, and a railway its creditors had to carry over the Andes.

[VISUAL @ "And the three": Navy ocean. DATE: PERU, 1909. The three rocks from 1a and 3a, now bare grey stone; a small paper guard hut lands on the islands. At "left the birds alone", seabirds return and settle. At "eight centimetres", a ruler measures a thin new white-gold stripe: "≈ 8 CM A YEAR"; a paper hand holds beside it.]

And the three rocks? In 1909—the very year Fritz Haber pulled nitrogen from the air—Peru posted permanent guards on its guano islands and left the birds alone to breed. Under a busy colony, guano builds back about eight centimetres a year. That is roughly the width of a hand.

[VISUAL @ "Today": DATE: TODAY. Workers carry white sacks down a pale slope to a small wooden boat. Counter: "≈ 20,000 TONS A YEAR", placed beside the 1869 bar from 4b: "≈ 575,000 TONS".]

Today Peru still harvests it carefully, about twenty thousand tons a year, sold cheaply to local small farmers—almost thirty times less than the peak of 1869.

[VISUAL @ "This cannot": The three pale rocks off Peru at dusk, a thin white-gold layer gleaming on each as seabirds settle. Pardo's quote card returns, small: "This cannot be eternal." At "one layer, then two, then three", the white-gold crust thickens by one fine line on each word, echoing Malthus's steady count from 1a. Hold, no motion.]

"This cannot be eternal," Manuel Pardo warned. Norway turned that sentence into a law. Peru spent a centuries-old mountain in thirty years, showing how an unguarded fortune can break the country it enriches. Yet out on those three pale rocks off Peru, where the birds survive, they are building it back the way Malthus said food grows: one layer, then two, then three. A hand's width a year.

[PAUSE 3s]
