# White Gold (ep-003, guano, about 13 minutes): annotated script, v4

Fact base: `facts.md` (rows F1–F117). Every number, date, name and quote traces there.
v4 spine (owner, 2026-11-22): in time order. Farming's limit, Malthus's warning, the population squeeze, the guano
boom (from 1840), the bust (1876), Haber's nitrogen from the air (1909) as the way out, Norway as a short contrast.
The US islands story is cut; earlier versions are `script_annotated.v2.md` (old spine) and `.v3b.md` (v3).
Whole-video questions (opened 1a–1b): how did bird droppings help break Malthus's trap (answered 5b), and how does a
country that owns a mountain of treasure go bankrupt (answered 4c, then 6b)? Planted clues: Malthus's "one, two,
three" (1a), paid off in 6c; Pardo's "ten or twelve years" (4a), paid off in 4c; "oil emirate" (4a), paid off in 6a.
Named people who recur: Thomas Malthus, Manuel Pardo, Fritz Haber, William Crookes. Rising number: guano's share of
Peru's budget.

**Kit grammar** (as ep-001/ep-002, `kit/KIT_API.md` §13):
- **DATE** = top-left date label (`Kit.setDate`), plain. Every scene names it.
- **REASON** = top-right chapter icon bar (`Kit.setReason`), this episode's five icons:
  0 THE HUNGRY SOIL (wheat stalk), 1 THE MOUNTAIN (seabird), 2 THE WARNING (hourglass), 3 THE AIR (two linked
  circles, N≡N), 4 THE OTHER TREASURE (oil drop). `-1` = all muted.
- **Guano** is always drawn the same way: off-white chalky paper with a faint gold edge ("white gold").
  **Nitrogen** = small gold "N" tokens that rise out of guano and into crops. Keep this code in every scene.
- **Malthus's two rows** (1a): a row of paper people that doubles (1, 2, 4, 8) beside a row of loaves that adds one at
  a time (1, 2, 3, 4). It returns in 2b, 5b and 6c.
- **LIFT** finished elements off (`Kit.exit(..., { style: "lift" })`). Themes: navy ocean for the islands and the
  North Sea, cream paper for explanation, ledger paper (ruled, ink) for money and law, dark slate for 3c, 4c and 5a.
- **Quotes** go on a plain serif quote card with the source line under it, no added emphasis.
- **Rising number:** a small paper gauge, "GUANO SHARE OF PERU'S BUDGET", shown in 3b (<10% → ≈80%), in a corner
  through 4a–4b, and drained in 4c. In 6b a second gauge of the same design, "NORWAY'S OIL FUND", only ever fills.
- **(v2)** after a cue = the scene exists in the v2 build and can be re-timed.

## 1a The trap

[VISUAL: Cream, candlelit. DATE: ENGLAND, 1798. REASON: -1. A paper country church in Surrey; a small figure at a desk, name label THOMAS MALTHUS (portrait card if a public-domain likeness is sourced; otherwise label only). At "without his name", a plain book cover: "AN ESSAY ON THE PRINCIPLE OF POPULATION · 1798 · ANONYMOUS". At "geometrical", quote card: "Population, when unchecked, increases in a geometrical ratio. Subsistence increases only in an arithmetical ratio." — T. R. Malthus, 1798.]

England, 1798. A country curate named Thomas Malthus publishes a short book, without his name on it. Its argument is simple, and frightening. "Population, when unchecked, increases in a geometrical ratio. Subsistence increases only in an arithmetical ratio."

[VISUAL @ "In plain words": Malthus's two rows. Paper people double on each word: 1, 2, 4, 8. Loaves add one at a time: 1, 2, 3, 4. At "more mouths than bread", the people row runs off the edge of the frame; the loaves stop.]

In plain words: people multiply, one, two, four, eight. Food only adds up, one, two, three, four. Sooner or later, there would be more mouths than bread.

[VISUAL @ "He was wrong": The two rows LIFT off. A paper globe: "1800 · ≈ 1 BILLION" turns to "TODAY · OVER 8 BILLION". At "three small rocks", the globe pulls in to Peru's coast and three small white islands (guano code, gold edge). At "went bankrupt", a stamp lands on the coast: DEFAULT · 1876. Calm hold.]

He was wrong. Today the earth feeds more than eight billion people, about eight times as many as in his day. Part of the reason begins with bird droppings, on three small rocks off Peru. And the country that owned them went bankrupt.

[PAUSE 2s]

## 1b Five chapters

[VISUAL: Cream. DATE: TODAY. REASON: -1. Two serif headline cards, one under the other: "How did *bird droppings* break Malthus's trap?" and "How does a country that owns a *mountain of treasure* go bankrupt?". At "five chapters", the five icons light one by one in the bar as each is named.]

So how did bird droppings help break Malthus's trap? And how does a country that owns a mountain of treasure go bankrupt?

It has five chapters. The hungry soil. The mountain. The warning. The air. And the other treasure.

[PAUSE 3s]

## 2a The limit

[VISUAL: Cream. DATE: ENGLAND, 1700s. REASON: 0. Cutaway of a wheat plant with roots. Gold N tokens rise from the soil into the stalk (v2). At "every harvest", a cart carries the wheat and its N tokens away; the soil's stock of tokens thins.]

Start with the soil. Crops need nitrogen to grow, and every harvest takes some of it away. Leave a field to its own devices and, year by year, it gives less.

[VISUAL @ "So farmers": Three small paper fields side by side, each lighting on its word: one left bare (FALLOW · RESTED A YEAR), one with a manure heap and one N token (v2 manure heap), one with clover whose roots put N tokens back into the soil (CLOVER).]

So farmers rested their fields, spread manure, and planted clover, which puts nitrogen back. It helped. But it had a ceiling.

[VISUAL @ "Around 1800": A single paper acre. At "twenty bushels", twenty small sacks stack on it: "≈ 20 BUSHELS · ≈ ½ TONNE". At "Today", the same acre beside it with a stack five to six times taller: "TODAY · ≈ 3 TONNES".]

Around 1800, an English acre of wheat gave about twenty bushels, roughly half a tonne. The same acre today gives five or six times as much.

[VISUAL @ "And the air": A paper sky full of gold N tokens locked in pairs (N≡N), label "AIR · ≈78% NITROGEN"; the wheat reaches up and cannot take them.]

And the air is no help. Almost four fifths of it is nitrogen, but in a form most crops cannot use.

## 2b The squeeze

[VISUAL: Cream. DATE: ENGLAND, 1801–1851. REASON: 0. Malthus's two rows return. At "almost nine million", a census card: "1801 · 8.9 MILLION"; at "nearly eighteen million", "1851 · 17.9 MILLION"; the people row doubles to match. At "Double", hold.]

Then the mouths multiplied. In 1801, England and Wales counted almost nine million people. Fifty years later, nearly eighteen million. Double.

[VISUAL @ "Food prices": Ledger. A loaf of bread on a price tag that climbs. At "food riots", a few small paper figures crowd a bakery door, DATE: 1795 · 1800. At "grain abroad", paper sacks arrive on a ship at a British dock.]

Food prices were a constant worry. After bad harvests in the 1790s, there were food riots in England. Britain was starting to buy grain abroad.

[VISUAL @ "And the land": The tired paper field with thin, yellowing wheat (v2). At "Virginia", a small map pin and a worn tobacco field. At "Waterloo", a small paper battlefield map; at "selling the bones", paper bones lift out of it into a sack labelled FERTILISER (v2).]

And the land was wearing out. In Virginia, generations of tobacco had exhausted the soil. In Europe, newspapers reported men digging up the battlefield of Waterloo and selling the bones as fertiliser.

[VISUAL @ "Farmers wanted": The bones sack LIFTS off. Pull out across the Atlantic to Peru's coast and three small white islands. Calm hold.]

Farmers wanted something far stronger. It was sitting on three rocks off Peru.

[PAUSE 2s]

## 3a The mountain

[VISUAL: Navy ocean. DATE: PERU. REASON: 1. A paper map of Peru's coast; the shore shaded sand. At "almost never rains", a rain cloud drifts over and stays dry, crossed out. At "cold current", a blue band (HUMBOLDT CURRENT) runs along the coast, packed with tiny silver fish. (v2)]

Off the coast of Peru, it almost never rains. The shore is desert. But the sea beside it is alive. A cold current runs along this coast, and it swarms with small silver fish called anchoveta.

[VISUAL @ "Millions of seabirds": Three paper birds land on a rock in turn, each with its name: GUANAY CORMORANT, PERUVIAN BOOBY, PERUVIAN PELICAN. At "same small islands", a flock fills the rock. At "century after century", white layers stack up on it, a clock spinning beside them. (v2)]

Millions of seabirds eat those fish: cormorants, boobies, pelicans. Their droppings land on the same small islands, century after century.

[VISUAL @ "Anywhere else": Split frame. Left: a white heap under rain, gold N tokens washing away. Right: the same heap under a dry sky, the N tokens staying put. At "fifteen-storey building", the right heap grows beside a paper tower block with 15 floors; label "≈ 45–50 M, IN PLACES". (v2)]

Anywhere else, the rain would wash their droppings away. Here, nothing washes them. The droppings dry, and pile, and keep what's in them. On the Chincha Islands, in places, the heaps grew as tall as a fifteen-storey building.

[VISUAL @ "twenty to thirty times": The manure heap from 2a with one N token beside the guano heap with a stack of N tokens; label "≈ 20–30× THE NITROGEN, WEIGHT FOR WEIGHT". (v2) At "long before", quote card: "like the peaks of snowy mountains" — Garcilaso de la Vega, *Royal Commentaries*, 1609. (v2)]

Weight for weight, that guano carried twenty to thirty times the nitrogen of farm manure. People on this coast had used it on their fields long before Europe knew it. A writer of 1609 said that from far off the heaps looked "like the peaks of snowy mountains".

[VISUAL @ "Alexander von Humboldt": Portrait card (Humboldt, black and white). DATE: CALLAO, 1802. A small paper jar labelled GUANO travels by ship to Europe. At "almost nothing happened", a calendar strip flips thirty years; the jar gathers dust. (v2)]

The explorer Alexander von Humboldt reached Peru in 1802, and took a sample home. Then, for more than thirty years, almost nothing happened. The mountain sat there, waiting for a buyer.

[PAUSE 3s]

## 3b The golden age

[VISUAL: Ledger paper. DATE: 1840. REASON: 1. A paper ship loads white sacks at the Chinchas and sails to a paper map of Britain. (v2) At "one farm trial", two turnip plots side by side: a small sack "GUANO · 3 CWT" and a huge cart "MANURE · 20 TONS"; the guano plot's pile of turnips grows taller. At "two hundred thousand tons", a counter on the dock spins up to "200,000+ TONS · 1851". (v2)]

In 1840, a Peruvian leased the Chincha Islands and shipped guano to England. It worked. In one farm trial, a few sacks of guano grew more turnips than a load of manure a hundred times heavier. In 1851 alone, more than two hundred thousand tons arrived in England.

[VISUAL @ "Peru's plan": Ledger. Peru's state seal holds the guano heap. At "lent it money", a London merchant's paper hand passes a bag of coins to the seal; a dotted arrow shows guano going the other way. (v2)]

Peru's plan was simple. The state owned the guano. Foreign merchant houses lent it money up front, then shipped and sold the guano as its agents. The profits were enormous, and the state kept about two thirds.

[VISUAL @ "In 1846": The paper gauge appears: "GUANO SHARE OF PERU'S BUDGET". At "under one tenth", it reads <10% (1846); at "almost eighty", it fills to ≈80% (c. 1861), gold. (v2)]

In 1846, guano paid for under one tenth of Peru's budget. Fifteen years later, it paid for almost eighty percent. A government was living on bird droppings.

[VISUAL @ "The merchants": A paper country house rises on a green lawn, label TYNTESFIELD. At "foreign birds", a single line of verse on a small card, no emphasis. (v2)]

The merchants grew rich too. One partner of the firm that sold it in Britain rebuilt a great country house. As a rhyme of the day put it, they made their money "selling the turds of foreign birds".

[VISUAL @ "But a mountain": The house LIFTS off. Back to the white heap on the Chinchas, now with a single paper shovel standing in it. Calm hold. (v2)]

But a mountain of guano doesn't load itself into a ship. Somebody had to dig it.

## 3c The diggers

[VISUAL: Dark slate. DATE: CHINCHA ISLANDS, 1853. REASON: 1. A paper ship at anchor beside a cliff of guano; a small figure (PECK) at the rail with a notebook. At "about a thousand", rows of tiny paper figures appear on the heaps, counted up by a ticker to "≈ 1,000+". (v2)]

1853. An American writer, George Washington Peck, arrives at the Chincha Islands on a guano ship. He counts the men digging on two of the islands. There are about a thousand of them, Chinese contract workers.

[VISUAL @ "five tons": A single paper figure with a wheelbarrow at the foot of the heap. At "five tons", a stack of white blocks beside him grows to "5 TONS · EVERY DAY". At "elephant", a paper elephant stands level with it. At "Sundays", a calendar strip flips seven days, none crossed out. (v2)]

Each man had to dig and wheel five tons of guano a day. That's about the weight of an elephant. Every day, Sundays included. Overseers walked the heaps with heavy whips.

[VISUAL @ "He wrote": Quote card: "Almost every week some of them commit suicide by throwing themselves from the cliff." — G. W. Peck, 1854. At "more than sixty", a small tally fills to 60+ beside the words "IN TWO YEARS". (v2)]

He wrote: "Almost every week some of them commit suicide by throwing themselves from the cliff." A superintendent told him more than sixty had died that way in two years.

[VISUAL @ "He called": The quote card LIFTS off. Empty white heap under a hard sun. Nothing moves. (v2)]

He called it the worst and most cruel slavery he knew.

[PAUSE 2s]

[VISUAL @ "On the mainland": Ledger. Lima's skyline in paper; gold coins stream from the islands into the state seal. The budget gauge sits in the corner at ≈80%. Calm hold.]

On the mainland, the money was pouring in. The question was what Peru would do with it.

[PAUSE 3s]

## 4a The spending

[VISUAL: Ledger paper. DATE: PERU, 1854. REASON: 2. Budget gauge in the corner at ≈80%. A decree card: "1854 · SLAVERY ENDED". At "head tax", a second card: "INDIAN HEAD TAX DROPPED". At "compensated", coins move from the guano seal to a row of paper landowners.]

Some of it did real good. In 1854, Peru ended slavery, and dropped the head tax on its Indigenous people. Guano money compensated the slave owners.

[VISUAL @ "But much": Four ledger lines stamp in, one per item, each on its word. At "eight to ten times", a paper ministry building grows floor by floor: "THE STATE · ≈×8–10, 1850–1870". At "luxuries", crates labelled PARIS and LONDON land on a Lima dock. At "twenty-five million", a stack of claim papers: "$25 MILLION · OLD CLAIMS"; at "fraudulent", several turn red.]

But much of it went elsewhere. Between 1850 and 1870, the state grew roughly eight- to tenfold. Lima's rich families filled their houses with imported luxuries. And about twenty-five million dollars went to pay off old claims against the treasury, some of them fraudulent.

[VISUAL @ "Historians": Cream. A plain card: "RENTIER: lives on what it owns, not on what it makes." At "oil emirate", a small paper oil derrick appears beside the guano heap, faint; hold on the pair.]

Historians have a word for a country that lives like this. A rentier: it lives on what it owns, not on what it makes. One historian compared guano-age Peru to an oil emirate. Hold on to that thought.

[VISUAL @ "In 1860": Ledger. DATE: LIMA, 1860. A paper hand writes a column of sums; label MANUEL PARDO (name label only, no likeness). At "ten or twelve years", an hourglass card: "10–12 YEARS", sand starting to fall. At "cannot be eternal", quote card: "This cannot be eternal." — Manuel Pardo, 1860 (English: P. Gootenberg). At "railways", a paper rail line draws itself from the coast toward a wall of paper mountains; label PARDO'S CURE: GUANO → RAILWAYS.]

In 1860, a Peruvian named Manuel Pardo did the sums. Peru, he wrote, was consuming far more than it could produce. The best of the guano would last perhaps ten or twelve years. "This cannot be eternal."

And he had a cure. Turn the guano into railways, he argued, while there was still guano to turn.

Peru did build railways. But not the way he meant.

## 4b The railway

[VISUAL: Ledger paper. DATE: LIMA, 1870. REASON: 2. Two loan certificates stamp in: "LONDON, 1870 · £11.9 MILLION" and "LONDON, 1872". At "thirty million pounds", a total: "OVER £30 MILLION". At "borrowed against", IOU slips pin themselves to the guano heap, which is already smaller.]

It did spend on them: about a fifth of everything the guano earned. But it also borrowed against the guano itself. Around 1870, Peru raised two loans in London worth more than thirty million pounds, to be repaid with guano still in the ground.

[VISUAL @ "contractor": Navy-to-slate cutaway of the Andes. DATE: 1870. A paper rail line climbs from CALLAO in switchbacks; a small name label HENRY MEIGGS (no likeness). At "four thousand eight hundred", an altitude scale beside the line; at "Mont Blanc", a paper Mont Blanc stands beside it at the same height: "≈ 4,800 M".]

The money went to a contractor named Henry Meiggs. He would build a railway from the coast up and over the Andes. It was meant to cross at about four thousand eight hundred metres. That is about as high as the summit of Mont Blanc.

[VISUAL @ "Now watch": Split frame. Left: the rail line creeping up the mountain. Right: the white heaps on the Chinchas shrinking layer by layer (v2). At "five hundred and seventy-five thousand", a ledger line: "1869: ≈575,000 TONS"; at "more than a third", "1873: <350,000 TONS" (v2).]

Now watch the islands. In 1869, Peru shipped about five hundred and seventy-five thousand tons of guano. Four years later, exports had fallen by more than a third. The railway was climbing. The mountain was shrinking.

[VISUAL @ "What took centuries": The heaps reach bare grey rock. A clock spins back centuries, then forward thirty years. Calm hold.]

What took centuries to pile up was dug out in about thirty years.

[PAUSE 2s]

## 4c The crash

[VISUAL: Dark slate. DATE: PERU, 1872. REASON: 2. The budget gauge, full size. At "nearly all", its gold fill turns grey from the top down, label "→ INTEREST". At "first civilian president", a presidential sash card: "PRESIDENT, 1872–1876". At "Manuel Pardo", his name label lands under it, with the 1860 quote card from 4a small beside it.]

By 1872, nearly all of Peru's guano money went on interest. And that year, Peru got its first civilian president. Manuel Pardo. The man who had done the sums, and named the cure, was now in charge.

[VISUAL @ "twelve years": The hourglass card from 4a: "10–12 YEARS", the last grains falling; under it "1860 → 1872". Hold.]

Twelve years had passed since his warning.

[PAUSE 2s]

[VISUAL @ "It was too late": Ledger. A debt column climbs: "FOREIGN DEBT, 1875: ≈ £35 MILLION · LARGEST IN LATIN AMERICA". At "defaulted", the gauge drains to empty; stamp DEFAULT · 1876 (v2 stamp).]

It was too late. By 1875, Peru owed more abroad than any other country in Latin America: about thirty-five million pounds. In 1876, it defaulted.

[VISUAL @ "The railway": The Andes cutaway again. The rail line stops partway up the mountain; label "1877 · UNFINISHED". At "creditors", the line is completed in a different ink: "1893 · OVER THE ANDES, UNDER THE BONDHOLDERS".]

The railway stopped partway up the mountain. The contractor died in 1877 with it unfinished. It crossed the mountains only sixteen years later, under Peru's creditors.

[VISUAL @ "The world's farmers": A paper map of the Atacama desert; white nitrate crystals. At "war", red arrows between Chile and Peru–Bolivia, DATE: 1879; at "Chile won", a Chilean flag settles on the desert. (v2)]

The world's farmers turned to another fertiliser, nitrate from the Atacama desert. In 1879, Chile went to war with Peru and Bolivia, largely over it. Chile won.

[VISUAL @ "Chile was now": The Chilean flag on the white desert. At "how long", an hourglass card lands beside it, sand already falling. Calm hold.]

Chile was now the world's nitrogen supplier. But for how long?

[PAUSE 3s]

## 5a The peril

[VISUAL: Cream, gaslight tint. DATE: BRISTOL, 1898. REASON: 3. A paper lecture hall; a small figure at a lectern, name label SIR WILLIAM CROOKES (no likeness). At "deadly peril", quote card: "England and all civilised nations stand in deadly peril of not having enough to eat." — Sir William Crookes, 1898.]

Bristol, England, 1898. Sir William Crookes gives the president's address to the British Association, and it is a warning. "England and all civilised nations," he says, "stand in deadly peril of not having enough to eat."

[VISUAL @ "Chile's nitrate": The Atacama map from 4c, its white crystals thinning; an hourglass card: "20–30 YEARS". At "1931", a wheat-field line and a population line cross at a pin: "1931".]

Chile's nitrate, he says, will be exhausted in twenty to thirty years. By his sums, the wheat fields can keep up with the bread-eaters only until 1931.

[VISUAL @ "one way out": The paper sky of locked N≡N pairs from 2a returns over the thin wheat. At "the chemist", quote card: "It is the chemist who must come to the rescue of the threatened communities." — Crookes, 1898.]

He saw one way out. The air itself is mostly nitrogen. Someone had to pull it down. "It is the chemist," he said, "who must come to the rescue."

## 5b The air

[VISUAL: Cream. DATE: 2 JULY 1909. REASON: 3. A paper laboratory bench, a tall steel tube with gauges; name label FRITZ HABER (no likeness). At "out of thin air", gold N tokens are drawn out of a paper sky, pair up, and drip as clear liquid labelled AMMONIA into a flask. (v2)]

Eleven years later, one did. On the second of July, 1909, the chemist Fritz Haber showed visitors from the chemical firm BASF a machine. It made ammonia, the nitrogen plants need, out of thin air.

[PAUSE 1s]

[VISUAL @ "until 1931": The 1931 pin from the wheat chart returns; a second pin lands at 1909, a bracket between them: "22 YEARS TO SPARE". At "Carl Bosch", the bench scales up into a paper factory: "OPPAU · 1913".]

Crookes had given the world until 1931. The answer came with twenty-two years to spare. By 1913, BASF's Carl Bosch had turned it into a factory.

[VISUAL @ "explosives": Dark slate, brief. The ammonia pipe splits: one branch to a wheat field, one to a row of paper shells; label "1914–1918".]

It had a second use. In the First World War, the same ammonia was turned into explosives for Germany.

[VISUAL @ "about half": Cream. A paper globe with small figures around it; half of them light up gold. Label "≈ HALF OF HUMANITY · FED BY NITROGEN FROM THE AIR". (v2) At "Malthus's trap", his two rows return small; the loaves row climbs to keep pace with the people.]

And today, about half the people alive are fed by nitrogen pulled from the air. Malthus's trap had not closed. Nitrogen no longer had to be dug out of islands or deserts.

[PAUSE 2s]

[VISUAL @ "Could it": Cream. The guano heap and the faint paper oil derrick from 4a side by side; the derrick turns solid. Calm hold.]

Could it have gone another way for Peru? Sixty years after Haber's machine, another country found a treasure of its own.

[PAUSE 3s]

## 6a The other treasure

[VISUAL: Navy ocean, grey northern light. DATE: NORTH SEA, 23 DECEMBER 1969. REASON: 4. A paper drilling rig on a cold sea; label EKOFISK. At "found oil", a black column rises under the seabed. A paper map of Norway slides in at the right.]

Two days before Christmas, 1969. The oil company Phillips reports to the government of Norway. It has found oil under the North Sea.

[VISUAL @ "like Peru's": Split frame: the white guano heap on its rock, the black oil pool under its sea. Three matching labels stamp in on their words: OFFSHORE · STATE-CONTROLLED · RUNS OUT.]

Norway's treasure was like Peru's. It lay offshore. The state controlled it. And one day, it would run out.

[VISUAL @ "at first": Ledger, Norwegian colours. Coins flow from the rig straight into a spending column that climbs through the 1970s. At "1986", an oil-price line falls off a cliff; label "OIL PRICE, 1986". At "pants down", quote card: "we were caught with our pants down." — Øystein Noreng, economist.]

And at first, Norway did what Peru did. It spent the money as it came in. Then, in 1986, the oil price collapsed. As one Norwegian economist put it, "we were caught with our pants down."

Norway had started down Peru's road. The difference is what it did next.

## 6b The rule

[VISUAL: Ledger paper. DATE: OSLO, 1990. REASON: 4. A law card: "22 JUNE 1990 · THE PETROLEUM FUND ACT". At "into a fund", a pipe runs from the rig to an empty gauge of the same design as Peru's, labelled NORWAY'S OIL FUND. At "invested abroad", small arrows leave the fund for a paper world map. At "two billion kroner", DATE: MAY 1996; a first thin gold line in the gauge.]

In 1990, Norway passed a law. Oil money would go into a fund, and the fund would be invested abroad. The first deposit came in May 1996.

[VISUAL @ "second rule": DATE: 2001. A rule card: "SPEND ONLY THE EXPECTED RETURN · 2001: ≈4% · FROM 2018: ≈3%". The gauge keeps its gold; a thin stream drips from the top only. At "not touched", a lock closes on the gauge.]

In 2001 came a second rule. The government may spend only what the fund is expected to earn, about three percent a year now. The treasure itself is not touched.

[VISUAL @ "Today": DATE: TODAY. The fund gauge fills to the top: "≈ $2.3 TRILLION". At "four hundred thousand", one paper figure beside a stack: "≈ $400,000 EACH".]

Today that fund holds about two point three trillion dollars: roughly four hundred thousand for every Norwegian.

[VISUAL @ "not quite fair": Cream. Two cards side by side: "NORWAY, 1969 · OLD, STABLE DEMOCRACY" and "PERU, 1840s · YOUNG REPUBLIC, AFTER CIVIL WARS". At "a choice", the two gauges stand side by side: Norway's full and locked, Peru's empty with IOU slips.]

The comparison is not quite fair. Norway struck oil as an old, stable democracy. Peru's guano boom came to a young republic, just out of years of civil war. But the sharpest difference is a choice. Norway spends what the treasure earns. Peru spent the treasure, and then borrowed against the rest.

[PAUSE 3s]

## 6c The three rocks

[VISUAL: Dark slate, then ledger. DATE: PERU, 1876. REASON: -1. Three items land one by one: a paper shovel (THE DIGGERS), the drained budget gauge with DEFAULT stamp, the rail line stopped on the mountain. Calm, no new motion on "creditors".]

So count what the guano age cost. It cost the diggers of the Chinchas, worked, as one witness wrote, to death. It left Peru an empty treasury, and a railway its creditors had to carry over the mountains.

[VISUAL @ "And the three": Navy ocean. DATE: PERU, 1909. The three rocks from 3a, now bare, then a coast map with a string of small guano islands; at "guards", a small paper guard hut appears on several of them. At "left the birds alone", birds return and settle. At "eight centimetres", a ruler beside a thin new white layer: "≈ 8 CM A YEAR"; a paper hand measures it.]

And the three rocks? In 1909, the year of Haber's machine, Peru put guards on its guano islands and left the birds alone to breed. Under a busy colony, guano builds back about eight centimetres a year. That is about the width of a hand.

[VISUAL @ "Today": DATE: TODAY. Workers with sacks on a white slope, a small boat. Counter: "≈ 20,000 TONS A YEAR". At "thirty times", it sits beside the 1869 line from 4b: "≈ 575,000 TONS".]

Today Peru still harvests it, about twenty thousand tons a year, sold cheaply to small farmers. In 1869, it shipped almost thirty times that.

[VISUAL @ "This cannot": The three islands at dusk, a thin white-gold layer on each, birds settling. Pardo's quote card returns, small: "This cannot be eternal." At "one layer, then two, then three", the layer thickens by one line on each word. Hold, no motion.]

"This cannot be eternal," Manuel Pardo wrote. Norway turned that sentence into a law. Peru spent a mountain in thirty years. Where the birds survive, they are building it back the way Malthus said food grows: one layer, then two, then three. A hand's width a year.

[PAUSE 3s]
