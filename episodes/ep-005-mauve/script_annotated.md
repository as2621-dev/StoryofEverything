# Mauve (ep-005, mauve, about 12 minutes): annotated script, v2 (after critic round 1)

Fact base: `facts.md` (rows M1–M141, corrections X1–X19; M121–M141 are the 2026-11-22 follow-up). Every number, date, name and quote traces there; weak rows are hedged on air or left out; wrong rows (M4/X13, M90/X11, M93) are not used. v1 is kept as `script_annotated.v1.md`; critic round 1 is `critique.md`.
Spine (owner, 2026-11-22): in time order. An 18-year-old, William Perkin, fails to make quinine from coal tar in 1856 and finds the first synthetic dye to found an industry, mauve. Why quinine (2a) and why tar, as a bet in three reasons (2b), the black precipitate (2c); what in tar makes colour, where colour came from before, and the flood (3a–3c); synthetic indigo breaks India's blue, Bengal 1859 and Champaran 1917 (4a–4c); Ehrlich's stains become drugs built to hit one germ, Salvarsan and Prontosil (5a–5b); the dye firms become giants, from aspirin and fertiliser to Ypres and Monowitz, then the split (6a–6c); the ledger and the quinine bookend, 1944 on paper and 2008 in the flask (6d).
v2 changes (critic round 1): serious Gate A fixes A2 ("drugs built to hit one germ", M131), A12 ("the machine from our guano story"), A13 (orchestrator: "about half the people alive today", M140/M141, matching ep-003), A14/A16 ("the dye industry also had chlorine, and the chemistry to turn it into a weapon"; "the same tar, the same industry"); all small Gate A fixes; fix 4 ("So why tar?"); Gate B lifts for items 10–14; cuts C1–C10 (C10 replaces C7; C6 drops the heroin line); runtime cuts also took the Queen Victoria silk line and the cathedral simile (now "atoms are bricks, not a plan"). Prontosil now solid (M127/M128), hedge dropped. Queen Victoria left out (the M38 silk line did not fit the word budget; the 1858 gown stays out).
Whole-video question (1b, one paradox and one clue): how could one flask of black sludge cure a child, and stand beside a death camp (child answered 5b, death camp 6c); and did anyone ever make the quinine (held to 6d, past the 90% mark)?
Planted clues: "no quinine" (1a, 2c), kept alive by spoken counts in 3c ("thirteen years") and 5a ("thirty-five years"), paid off in 6d; aniline "named after indigo" (2c, "Remember it"), paid off in 4b; Perkin's trade name "Tyrian purple" (2c), paid off in 3b–3c; the Perth dyers (2c), who return in 3b with "has always been fugitive"; the six-carbon ring (3a), paid off in 3c, 4b; the eighteen million gold marks (4b), recalled on screen in 6a; the ammonia machine "from our guano story" (6a), turned in 6b (explosives, and its inventor at Ypres).
Named people who recur (3, under the cap of 4): William Perkin, Mohandas Gandhi, Gerhard Domagk. Named in one paragraph only: Nero, Paul Ehrlich, Fritz Haber. On screen only: Hofmann, Kekulé, Markham, Tower, Levinstein, Woodward, Doering. Everyone else by role (his teacher, a magistrate, a tenant farmer, two chemists, a team in Paris).
Rising number: "YEARS SINCE THE FLASK · STILL NO QUININE", corner counter on screen and now spoken three times: 3c ("Thirteen years after Perkin's flask, there was still no quinine"), 5a ("Thirty-five years on"), 6d ("eighty-eight years after Perkin's flask", on paper). Screen: 0 (2a) → 13 (3c) → 61 (4c) → 79 (5b) → 88, on paper (6d at "1944", stamp turns to an outline) → 152, made (6d at "2008", stamp lifts). Spoken falling number inside chapter 4: India's indigo (Calcutta ≈5,600 → <1,000 tons → "about nine-tenths" gone by 1913; Champaran acres "more than tripled" in the war, then "practically vanished"), with the acreage gauge on screen (≈96,000 → 8,100 → 26,848 → empty).

**Kit grammar** (as ep-003, `kit/KIT_API.md` §13):
- **DATE** = top-left date label (`Kit.setDate`), plain. Every scene names it.
- **REASON** = top-right chapter icon bar (`Kit.setReason`), this episode's five icons:
  0 THE SLUDGE (small glass flask, black inside), 1 THE COLOURS (one white paper hexagon), 2 THE BLUE (indigo leaf),
  3 THE STAIN (microscope slide with one coloured dot), 4 THE GIANTS (factory chimney). `-1` = all muted.
- **Mauve** is always the same swatch: a strip of silk in one fixed mauve (#8E4585 family) with a frayed edge. It first
  appears inside the black sludge in 1a and returns wherever Perkin's dye is meant. Nothing else on screen uses it.
- **Ring code ("colour from rings")**: benzene is a white paper hexagon. Linked hexagons snap into a chain. A thin paper
  light strip (violet to red) slides in from the left: a lone hexagon lets all of it through (only a band beyond violet,
  label UV, is clipped); a chain cuts one band out of the strip, and the leftover colour glows on a cloth swatch beside
  it. Same grammar every time it appears (3a, 3c, 4b, 5a, 5b, 6d).
- **Quinine code**: a paper cinchona bark curl. The corner counter (rising number) sits bottom-right at each chapter
  opening, "YEARS SINCE THE FLASK · STILL NO QUININE", with a small red stamp NO QUININE; in 6d it turns to an outline
  ON PAPER at 1944 and lifts off at 2008.
- **LIFT** finished elements off (`Kit.exit(..., { style: "lift" })`). Themes: gaslight brown for Victorian London,
  cream paper for chemistry and explanation, indigo-blue paper for India, ledger paper (ruled, ink) for money and law,
  dark slate for Ypres and Monowitz.
- **Quotes** go on a plain serif quote card with the source line under it, no added emphasis.
- People: portrait cards only for public-domain likenesses (Perkin, Ehrlich, Domagk, Gandhi, Kekulé are likely
  sourceable); otherwise name labels or small anonymous paper figures. **Monowitz (6c) uses no figures at all**: plain
  text cards, a site map, a fence line, numbers. No cut-out prisoners, no camp photographs.
- Lists land item by item, each visual change on its own word (noted in each cue).

## 1a No quinine

[VISUAL: Gaslight brown. DATE: EAST LONDON, EASTER 1856. REASON: -1. A paper terraced house; cutaway to a back room with a bench, a spirit lamp and glassware; a small figure, name label WILLIAM PERKIN · 18. At "a medicine", a paper cinchona bark curl floats over the bench, label QUININE. At "out of tar", a black jar labelled COAL TAR.]

East London, Easter 1856. In a rough laboratory at home, an eighteen-year-old, William Perkin, is trying to make a medicine out of tar.

[VISUAL @ "The medicine": A tiny paper mosquito crosses the frame; label MALARIA. At "no quinine", a flask fills with brown powder; red stamp NO QUININE lands on it. At "black sludge", a second flask fills with black. At "Inside the black", a fold of the black peels back to show the mauve swatch. Hold.]

The medicine is quinine, for malaria. What he gets, in his own words, is "no quinine." He tries a simpler chemical, and gets a black sludge.

Inside the black, there is purple.

[PAUSE 2s]

[VISUAL @ "That purple": The mauve swatch slides out of the flask; at "that industry", a row of paper chimneys rises behind it. Four small cards follow, each on its word: at "colour", a rack of bright dresses; at "blue", an indigo cake cracking; at "germ", a microscope slide with one dot; at "aspirin", a pill bottle; at "Auschwitz", a plain black card with the word AUSCHWITZ. Calm hold.]

That purple became the first synthetic dye to found an industry. And that industry would colour the world, break India's blue, turn dyes into drugs built to hit one germ, and build giants whose record runs from aspirin to Auschwitz.

[PAUSE 1.6s]

## 1b Five chapters

[VISUAL: Cream. DATE: TODAY. REASON: -1. Two serif headline lines stack cleanly, each on its spoken question: "How could one flask of *black sludge* cure a child, and stand beside a *death camp*?" / "And did anyone ever make the *quinine*?" At "Five chapters", the five icons light one by one in the bar as each is named.]

How could one flask of black sludge cure a child, and stand beside a death camp? And did anyone ever make the quinine?

Five chapters: the sludge, the colours, the blue, the stain, and the giants.

[PAUSE 3s]

## 2a The fever

[VISUAL: Gaslight brown. DATE: SOUTH AMERICA, 1856. REASON: 0. Counter bottom-right: "YEARS SINCE THE FLASK · 0". A paper cinchona tree on an Andean slope; a paper hand strips a curl of bark. At "wild trees", a single dotted line carries the bark across the Atlantic to London. At "expensive", a price tag with no number, just "££££".]

Quinine came from the bark of the cinchona tree. In 1856, every grain came from wild trees in South America, and it was expensive.

[VISUAL @ "Britain needed": A paper map of India in the empire's red. At "million and a half", quote card: "upwards of a million and a half annually" — Clements Markham, 1880, on fever deaths in India. At "four thousand", a day-calendar page with a row of small paper figures counting to "≈ 4,000 A DAY". At "in a factory", a paper factory chimney beside the bark curl; the "££££" tag shrinks to "£". Hold.]

Britain needed it. One official later put fever deaths in India at "upwards of a million and a half annually": about four thousand people a day. Make quinine cheaply, in a factory, and you could save lives.

[PAUSE 1.6s]

## 2b The bet

[VISUAL: Gaslight brown. DATE: LONDON, 1849. REASON: 0. At "So why tar?", the tar jar centre frame, a question mark over it. Three reasons land in turn, each on its own card stacked at the left: at "Gasworks", a paper gasworks and gas lamps; at "rivers", a barrel tips black tar into a paper river (card 1: "WASTE · FREE"); at "Nobody wanted it", the barrel sits alone on a quay. At "in 1849", name label AUGUST HOFMANN, TEACHER (portrait card if sourced); a tar jar slides toward the cinchona bark curl, a small card between them: "+ A LITTLE WATER" (card 2: "NEARLY QUININE").]

So why tar? Gasworks baked coal to make town gas, and the black waste, coal tar, was often dumped in rivers. Nobody wanted it. But in 1849, Perkin's teacher had written that one coal-gas chemical could become a crystal short of quinine by only a little water.

[VISUAL @ "Chemists then": Cream. A paper tray of loose atom tokens: C, H, N, O. At "joined", the tokens jumble; a question mark hovers over them. At "So Perkin", Perkin's equation builds on its words: at "double it", two clusters "C10H13N"; at "three atoms of oxygen", three O tokens; at "one water", an H2O card slides away; at "quinine", the result "C20H24N2O2" matches the label on the bark curl (card 3: "THE SUMS ADD UP"). Small source line: "Perkin's atom counting, as he told it in 1896".]

Chemists then could count a substance's atoms, but not see how they were joined. So Perkin did the sums. Take a coal-tar chemical, change it a little, and double it. Add three atoms of oxygen, take away one water, and the atoms add up exactly to quinine.

[VISUAL @ "So that was the bet": The three reason cards (WASTE · FREE / NEARLY QUININE / THE SUMS ADD UP) slide together into one stack beside the tar jar. At "bricks", a heap of loose paper bricks beside a paper cathedral; at "could never work", the bricks shuffle and fall into a shapeless pile. Calm hold.]

So that was the bet. The tar cost nothing, and on paper, its chemicals were nearly quinine already.

But atoms are bricks, not a plan. His method could never work.

[PAUSE 1.6s]

## 2c The purple

[VISUAL: Gaslight brown. DATE: EAST LONDON, EASTER 1856. REASON: 0. The back-room bench from 1a returns. At "expecting quinine", a dotted outline of the cinchona curl hovers over the flask. At "reddish-brown", the flask fills with brown and the NO QUININE stamp lands. At "aniline", a new bottle, label ANILINE; at "indigo", a small card: "ANIL = INDIGO (PORTUGUESE)". Keep this card; it returns in 4b. At "black precipitate", the second flask fills black.]

Back to Easter 1856. Perkin oxidised his chemical, expecting quinine, and got "a dirty reddish-brown precipitate." So he tried a simpler one, aniline, whose name comes from the Portuguese for indigo. Remember it. This time, he got "a black precipitate."

[VISUAL @ "In the black": The black peels back to the mauve swatch. At "silk", the swatch drapes over a skein of silk. At "fade", a paper sun swings over it; the colour holds.]

In the black sludge, he found a purple. It dyed silk, and it did not fade in the light.

[PAUSE 2s]

[VISUAL @ "Dyers in Perth": A paper envelope flies north to a map pin, PERTH. Quote card: "If your discovery does not make the goods too expensive, it is decidedly one of the most valuable that has come out for a very long time" — Pullars of Perth, 12 June 1856. Keep this card; it returns in 3b.]

Dyers in Perth, in Scotland, wrote back: if it did not make the goods too expensive, it was "decidedly one of the most valuable" discoveries "for a very long time."

[VISUAL @ "He quit college": A college door closes; a builder's purse (his father's money) changes hands. A skein in a silk dyer's vat turns mauve. At "aniline purple", a trade label in Victorian type: "ANILINE PURPLE, OR TYRIAN PURPLE"; at "Roman emperors", a faint paper emperor's cloak behind the label. At "mauve", a French label slides over it: "MAUVE". At "black tar", the mauve swatch and the tar jar side by side, a question mark between them. Calm hold.]

He quit college to make it, and sold it as "aniline purple, or Tyrian purple": the name of the dye Roman emperors wore. The French gave it a better name: mauve. But why should black tar hold a colour at all?

[PAUSE 3s]

## 3a The rings

[VISUAL: Cream. DATE: HUNDREDS OF MILLIONS OF YEARS AGO. REASON: 1. A paper swamp forest with giant ferns. At "buried", layers of paper earth press down; the forest flattens into a black seam, COAL, which slides into the tar jar. At "benzene", RING CODE: a single white paper hexagon, label BENZENE · 6 CARBONS, with a small card beside it: "RING: KEKULÉ, 1865".]

The colour came out of ancient forests. Coal is swamp forest buried hundreds of millions of years ago, and its tar holds one shape that matters here: benzene, a ring of six carbon atoms.

[VISUAL @ "On its own": RING CODE. The paper light strip slides in and passes straight through the lone hexagon; only the band beyond violet, label UV, is clipped. At "join enough rings", hexagons snap together into a chain, one per beat. At "drink", the chain cuts the blue band out of the strip. At "looks yellow", a cloth swatch beside the chain glows yellow. Hold.]

On its own, a benzene ring has no colour. It soaks up only ultraviolet, which we can't see. But join enough rings into one long chain, and the molecule starts to drink visible light. What it doesn't drink is the colour we see. A molecule that swallows blue looks yellow.

[VISUAL @ "Mauve was": RING CODE, three chains on their words: at "Mauve", a chain that leaves the mauve swatch glowing; at "madder", a three-hexagon cluster beside a red root, label ALIZARIN · MADDER; at "indigo", a chain beside an indigo cake, glowing blue. At "on purpose", a paper blueprint unrolls under all three. At "a flaw", the red and blue swatches start, very slightly, to pale. Calm hold.]

Mauve was a chain like that. So were the old natural dyes: madder's red is three fused rings, indigo's blue the same kind of chain. With the ring in hand, chemists could copy nature's colours on purpose. That mattered, because the old colours had a flaw.

[PAUSE 1.6s]

## 3b Before

[VISUAL: Cream, older paper. DATE: BEFORE 1856. REASON: 1. A paper market stall. Each source lands on its own word with its colour swatch: at "madder root", a red root; at "weld", a yellow-flowered plant; at "woad", a leaf with a blue swatch; at "indigo", an indigo cake; at "cochineal", a tiny paper insect, deep crimson. At "silver", the cochineal sack on one pan of a scale, silver on the other: "HALF ITS WEIGHT OR MORE IN SILVER".]

Before 1856, almost every colour on cloth came from a plant or an insect. Red, from madder root. Yellow, from weld. Blue, from woad or indigo. Crimson, from Mexican cochineal insects, worth half their weight or more in silver.

[VISUAL @ "And much of it": A green swatch splits into two layers: BLUE + YELLOW. At "yellow went first", the yellow layer fades under a paper sun and the swatch drifts blue. At "fugitive", the Perth quote card from 2c returns with a second line: "lilac on silk ... has always been fugitive" — Pullars of Perth, 1856; a lilac swatch bleaches pale beside it.]

And much of it faded. Green was nearly always blue plus yellow, and the yellow went first. Lilac on silk, the Perth dyers had warned, "has always been fugitive."

[VISUAL @ "Tyrian purple": DATE: ANCIENT ROME. A spiral paper sea snail, label MUREX. At "two bromine atoms", RING CODE: the indigo chain from 3a with two small tokens clipped on, Br and Br; label "TYRIAN PURPLE = INDIGO + 2 BROMINE". At "twelve thousand", paper snails pile up to a counter "12,000"; at "1.4 grams", a tiny vial beside a sugar cube, the vial smaller: "1.4 G · PURE PIGMENT · 1909 LAB". At "Nero", name label EMPEROR NERO and a small paper figure losing a purple robe. Calm hold.]

Tyrian purple came from murex sea snails: chemically, indigo with two bromine atoms. In 1909, a chemist worked through twelve thousand snails for 1.4 grams of pigment: less than a sugar cube. Nero had a woman stripped of her property for wearing it. Purple belonged to power.

[PAUSE 1.6s]

## 3c The flood

[VISUAL: Gaslight brown. DATE: 1856–1869. REASON: 1. A yellow swatch, label PICRIC ACID, fading under a paper sun; the mauve swatch, unfaded, beside it. At "opened the gate", a paper factory gate swings open.]

Mauve wasn't the first man-made dye. A yellow, picric acid, came earlier, but faded in sunlight. Mauve opened the gate.

[VISUAL @ "Purple had belonged": Nero's purple robe from 3b; at "out of waste", it dissolves into the tar barrel from 2b and re-forms as the mauve swatch. Hold.]

Purple had belonged to emperors. An eighteen-year-old had made it out of waste.

[VISUAL @ "By 1869": DATE: 1869; RING CODE: the three-ring alizarin cluster from 3a assembles out of the tar jar. At "a German firm", two patent cards, "PERKIN" and "BASF", side by side, a one-day bracket between them: "JUNE 1869". At "out of cultivation", quote card: "the effect of this discovery was to throw madder out of cultivation" — Ivan Levinstein, 1883; a field of madder roots folds flat. At "Thirteen years", the corner counter "YEARS SINCE THE FLASK · 13" grows to centre with its NO QUININE stamp, then shrinks back.]

By 1869, Perkin and a German firm had each found a way to make madder's red from coal tar. The tar red threw madder, one chemist said in 1883, "out of cultivation." Thirteen years after Perkin's flask, there was still no quinine.

[VISUAL @ "Within decades": Swatches multiply across the frame; label "HUNDREDS OF NEW COLOURS". At "Red had fallen", the swatch wall dims to one blank space. At "Blue", an indigo cake slides into it. Calm hold.]

Within decades, hundreds of new colours poured out of the tar. Red had fallen. The next prize was bigger. Blue.

[PAUSE 3s]

## 4a The leaf

[VISUAL: Indigo-blue paper. DATE: BIHAR, INDIA, 1890s. REASON: 2. A green paper indigo plant. Two vats light on their words: at "ferment", leaves in a steeping vat, the liquid turning greenish-yellow; at "beat air", paper paddles churn it and blue grains settle. At "four hundred kilos", a scale: a heap of leaves (with a paper grand piano for scale) against one small cake: "≈ 400 KG → 1 KG". At "turns blue", a pale cloth lifts out of a yellow vat and turns blue from the edges in as paper air-swirls reach it. At "world's blue", a world map with blue trade lines out of Calcutta.]

Bihar, northern India, the 1890s. Indigo's green leaves ferment in a vat into a yellow-green liquid; workers beat air into it until blue dye settles out: one kilo from four hundred kilos of plant. On cloth, it goes on pale and turns blue in the air. India was the great supplier of the world's blue.

[VISUAL @ "That blue": DATE: BENGAL, 1859. A paper coin bag pressed into a farmer's hand, a contract chained to it: "ADVANCE". At "refused to sow", rows of small paper farmers stand beside empty seed baskets: "NADIA · MARCH 1859". At "human blood", quote card: "Not a chest of indigo reached England without being stained with human blood." / "That expression is mine" — E. W. L. Tower, former magistrate, to the Indigo Commission, 1860. At "Bihar", a map arrow from Bengal west to Bihar.]

That blue had a history. In 1859, Bengal's peasants, bound to planters by forced advances, refused to sow it, and a former magistrate told the inquiry that no chest of indigo reached England "without being stained with human blood." The planters moved on, to Bihar.

[PAUSE 1.6s]

## 4b The tar blue

[VISUAL: Cream. DATE: GERMANY, 1880–1897. REASON: 2. A paper factory, label BASF. RING CODE: the indigo chain from 3a builds hexagon by hexagon out of the tar jar. At "seventeen years", a calendar strip flips 17 times; at "eighteen million", a stack of gold coins grows; at "share capital", it rises past the company's own share certificate: "18 MILLION GOLD MARKS · BASF'S FIGURE". At "July 1897", a cask lands: "INDIGO PURE BASF · JULY 1897". At "borrowed", the ANILINE bottle and "ANIL = INDIGO" card from 2c return beside the cask.]

In Germany, BASF set out to make the blue from tar. By its own account, it took seventeen years and eighteen million gold marks: more than the whole company's share capital. In July 1897, it launched "Indigo Pure." The tar had borrowed indigo's name, in aniline. Now it came for indigo itself.

[VISUAL @ "Watch the exports": Indigo-blue paper. The falling gauge appears: "INDIGO EXPORTS FROM CALCUTTA". At "mid-1890s", it reads "1895–96 · 111,714 CWT (≈ 5,600 TONS)"; at "under a thousand", it drops to "1905–06 · 19,062 CWT (< 1,000 TONS)". At "nine-tenths", ten paper crates on a dock; nine lift away.]

Watch the exports. In the mid-1890s, Calcutta shipped about five and a half thousand tons of indigo a year. Ten years later, under a thousand. By 1913, India's indigo exports had fallen by about nine-tenths.

[VISUAL @ "So what does": A single paper planter's bungalow; a question mark over it. Calm hold.]

So what does a planter do when his crop stops paying?

[PAUSE 1.6s]

## 4c Champaran

[VISUAL: Ledger paper, indigo tint. DATE: CHAMPARAN, BIHAR. REASON: 2. A field divided into twenty strips; at "three parts", three strips turn indigo: "TINKATHIA · 3 IN 20". The acreage gauge sits in the corner: "CHAMPARAN · ACRES UNDER INDIGO · 1890s ≈ 96,000". At "1912", DATE: 1912–1914; two ledger lines stamp in on their words: at "rent", "SHARAHBESHI · RENT UP, FOR EVER"; at "lump sum", "TAWAN · A LUMP SUM, OR A LOAN AT 12%". At "dying crop", a card: "ONE COUNT · ≈ 6,000 TENANCIES · RENT +58%".]

In Champaran district, tenants had to plant three parts in every twenty of their land with indigo: the tinkathia system. From 1912, as the dye stopped paying, planters sold tenants release from it, for a permanent rise in rent or a lump sum. Tenants paid to escape a dying crop.

[VISUAL @ "Then the war": DATE: 1914–1917. Counter bottom-right: "YEARS SINCE THE FLASK · 61". A paper ship marked GERMAN DYE is blocked by a red bar. The acreage gauge, at "1914 · 8,100", rises to "1917 · 26,848". At "grow it again", the three indigo strips in the field darken again. Hold.]

Then the war cut off German dye. Champaran's indigo acres more than tripled, and the planters made the tenants grow it again.

[PAUSE 2s]

[VISUAL @ "A tenant farmer": DATE: MOTIHARI, APRIL 1917. A paper train arrives at a small station; name label MOHANDAS GANDHI (portrait card if sourced). At "leave at once", an order card: "LEAVE AT ONCE". At "conscience", quote card: "in obedience to the higher law of our being, the voice of conscience" — M. K. Gandhi, 18 April 1917. At "withdrawn", the order card lifts off and a stack of tenant statements builds behind him: "≈ 8,000 STATEMENTS · 850 VILLAGES".]

A tenant farmer pursued Mohandas Gandhi until he came, in April 1917. Ordered to leave at once, he refused, telling the court he obeyed "the voice of conscience." The case was withdrawn.

[VISUAL @ "The next year": DATE: 1918. A law card: "CHAMPARAN AGRARIAN ACT · 1918". Three result lines land on their words: at "ended tinkathia", "CROP CONDITIONS VOID" (the twenty-strip field turns plain); at "a fifth to a quarter", "RENT RISES CUT 20–26%, NOT CANCELLED"; at "one estate", "25% OF TAWAN REFUNDED · BETTIAH ESTATE ONLY". At "planters' raj", quote card: "the planters' raj came to an end" — Gandhi, *Autobiography*. At "ten years", the acreage gauge drains to empty: "c. 1928 · PRACTICALLY CEASED".]

The next year, a new law ended tinkathia. But rent rises were only cut, by a fifth to a quarter, and a quarter of the lump sums was repaid, on one estate. Gandhi wrote that "the planters' raj came to an end." Within ten years, indigo had practically vanished from Champaran.

[VISUAL @ "The dyes had": RING CODE: a chain of hexagons shrinks and slides under a paper microscope lens toward a paper outline of a hand. Calm hold.]

The dyes had broken a crop. They were about to enter the body.

[PAUSE 3s]

## 5a The magic bullet

[VISUAL: Cream. DATE: GERMANY, DECADES EARLIER. REASON: 3. A paper microscope; under the lens a slice of tissue. Name label PAUL EHRLICH (portrait card if sourced). At "methylene blue", a dropper falls; RING CODE chain label METHYLENE BLUE · COAL-TAR DYE; a few cells turn blue, the rest stay clear. At "poison", a paper bullet follows the dye into one cell and skips the rest. At "magic bullet", a word card: "MAGIC BULLET".]

Decades earlier, coal-tar dyes had found a second life under the microscope. The German doctor Paul Ehrlich saw methylene blue colour some cells and leave others clear. If a dye could pick out one kind of cell, he reasoned, so could a poison: a magic bullet, to hit the germ and spare the patient.

[VISUAL @ "In 1891": DATE: 1891. Two small paper hospital beds, a blue dropper beside each. At "no better than quinine", the cinchona bark curl lands beside the dropper, level with it. At "Thirty-five years", the corner counter "YEARS SINCE THE FLASK · 35" grows to centre with its NO QUININE stamp, then shrinks back.]

In 1891, he tried methylene blue on two malaria patients. It was no better than quinine. Thirty-five years on, no one could make quinine either.

[VISUAL @ "Compound six": A shelf of paper bottles numbered 1, 2, 3 ... racing to "606". At "syphilis", DATE: 1909; a syringe card: "FIRST PATIENTS · SPRING 1909". At "Salvarsan", a box label: "SALVARSAN · 1910". At "a dye works", the maker's line appears on the box: "HOECHST", with a dye-vat logo.]

Compound six hundred and six worked against syphilis. Named Salvarsan in 1910, it was made by a dye works.

[PAUSE 1.6s]

## 5b The red cure

[VISUAL: Cream. DATE: GERMANY, 1932. REASON: 3. A paper laboratory, sign "IG FARBEN · OLD BAYER WORKS". Name label GERHARD DOMAGK (portrait card if sourced). RING CODE chain glowing red: PRONTOSIL. At "mice", a row of paper mice; at "cured", they get up and move. At "Late in 1935", DATE: LATE 1935; counter bottom-right: "YEARS SINCE THE FLASK · 79"; a very small paper sewing needle on a plain field; a small faceless paper child in a bed. At "Prontosil", a red bottle beside the bed. At "recovered", the bed is empty and a window opens. Hold.]

In 1932, Gerhard Domagk's team found that a red dye, Prontosil, cured mice of streptococcal infections. Late in 1935, his six-year-old daughter got blood poisoning from a sewing needle. He gave her Prontosil. She recovered.

[PAUSE 2s]

[VISUAL @ "Then the twist": RING CODE: the red Prontosil chain splits in two; one half carries the red away and fades out; the other half, plain white, label SULFANILAMIDE · COLOURLESS, stays on the germ. Caption: "PASTEUR INSTITUTE, PARIS · NOVEMBER 1935".]

Then the twist. That same year, a team in Paris showed that the body breaks Prontosil apart, and the part that works has no colour. The red had never been the cure.

[VISUAL @ "Domagk's employer": The lab sign from the start of 5b, "IG FARBEN", grows large and dark. Calm hold.]

Domagk's employer was IG Farben. How had a dye firm grown that big?

[PAUSE 3s]

## 6a The firms

[VISUAL: Ledger paper. DATE: GERMANY, 1890s. REASON: 4. Three paper factories with chimneys: BASF, BAYER, HOECHST. At "research", the gold-coin stack from 4b returns beside the BASF factory, label "18 MILLION GOLD MARKS · ONE BLUE". At "went into drugs", the Bayer chimney sprouts a glass-roofed lab wing. At "Aspirin", a paper pill bottle, label "ASPIRIN · REGISTERED 1899". Hold.]

Go back to the 1890s. Dye money was paying for research, and one dye firm, Bayer, went into drugs. In 1899, it registered the name Aspirin.

[VISUAL @ "In 1913": DATE: OPPAU, 1913. A paper sky of gold N tokens locked in pairs (ep-003 code) pulled down into a factory: "BASF · OPPAU · 1913 · AMMONIA FROM THE AIR". At "guano story", a small white-gold guano rock (ep-003 code) sits in the corner, unchanged. At "about half", a paper globe ringed with small figures; half of them light gold: "≈ HALF OF HUMANITY · FOOD GROWN WITH IT" (same graphic as ep-003 5b).]

In 1913, BASF opened the first plant to make ammonia from the air: the machine from our guano story. Today, about half the people alive eat food grown with it.

[PAUSE 1.6s]

## 6b The war

[VISUAL: Dark slate. DATE: 1914. REASON: 4. A paper ship of Chilean saltpetre blocked by a red bar; the ammonia factory's pipe runs into a shell casing. At "chlorine", a plain grey paper cylinder labelled CL, no firm's name. At "Ypres", DATE: YPRES, 22 APRIL 1915; a paper trench line along a map, label "≈ 7 KM". At "six thousand", small grey cylinders line the trench, counter "≈ 6,000". At "a hundred and fifty tons", a grey paper cloud lifts and drifts across the line: "≈ 150 TONS CHLORINE"; at "blue whale", a pale paper outline of a blue whale on a balance against the cloud. At "Fritz Haber", name label FRITZ HABER (no likeness) at the trench edge. No figures.]

In war, that machine made explosives. The dye industry also had chlorine, and the chemistry to turn it into a weapon. At Ypres, on 22 April 1915, about six thousand cylinders released around a hundred and fifty tons of it, about the weight of a blue whale. Fritz Haber, the ammonia machine's inventor, supervised in person.

[PAUSE 2s]

## 6c Monowitz

[VISUAL: Dark slate. DATE: 1925. REASON: 4. The three factories from 6a slide together with three smaller ones; a single nameplate drops over all six: "IG FARBEN · 2 DECEMBER 1925". At "In 1941", DATE: OCCUPIED POLAND, 1941; a plain paper site map: a rail line, the name AUSCHWITZ, and beside it a factory outline, "MONOWITZ · SYNTHETIC RUBBER AND FUEL". At "its own concentration camp", a thin fence line draws itself around a block beside the factory: "1942". At "eleven thousand", a text counter: "JULY 1944 · 11,000+ PRISONERS". No figures; numbers only.]

In 1925, the dye giants merged into IG Farben. In 1941, it chose a site near Auschwitz for a synthetic rubber and fuel plant, Monowitz, and in 1942 built its own concentration camp there. By July 1944, the camp held more than eleven thousand prisoners.

[VISUAL @ "Prisoners died": Plain text cards, one per figure, no motion: at "ten", "AUSCHWITZ MEMORIAL · ≈ 10,000"; at "thirty thousand", "BASF'S OWN HISTORY · UP TO ≈ 30,000". Hold in silence.]

Prisoners died in the camp hospital, and in selections for killing: between ten and thirty thousand, depending on what is counted.

[PAUSE 2s]

[VISUAL @ "And the gas": A plain paper tin, label ZYKLON B, no imagery. At "part-owned", a single ownership card: "DEGESCH · IG FARBEN 42.5%". At "extermination", quote card: "supplied to concentration camps in large quantities for extermination purposes" — US Military Tribunal, Nuremberg, 1948. At "acquitted", a small stamp on the ownership card: "ACQUITTED ON THIS CHARGE".]

And the gas? Zyklon B was sold by Degesch, a pest-control firm that IG Farben part-owned: forty-two and a half percent. At Nuremberg, judges found the gas had gone to the camps "for extermination purposes," but acquitted the Farben men on that charge: the evidence fell short.

[VISUAL @ "Thirteen": DATE: NUREMBERG, 1948. Twenty-three small blank name cards on a paper bench; 13 turn grey: "13 CONVICTED · 10 ACQUITTED". At "eight years", one card: "LONGEST SENTENCE · 8 YEARS · SLAVE LABOUR". At "early 1950s", the IG FARBEN nameplate lifts off the six factories; three light up on their words: at "Bayer", at "Hoechst", at "BASF". Calm hold.]

Thirteen IG Farben men were convicted. The longest sentence was eight years, for slave labour. In the early 1950s, the company was broken up. Bayer, Hoechst and BASF rose again.

[PAUSE 3s]

## 6d The quinine

[VISUAL: Cream. DATE: 1856 → TODAY. REASON: -1. The mauve swatch in the centre. Objects land around it on their words, then hold: at "Colour", the street of bright clothes, with the tar barrel at its foot; at "Aspirin", the pill bottle; at "germ", the microscope slide with one dot; at "Fertiliser", a gold wheat stalk; then, darker, at "India's blue", the cracked indigo cake; at "Ypres", a grey cylinder; at "Auschwitz", the plain fence line. At "same tar", the tar jar from 1a sits at the centre of them all.]

Count what came out of Perkin's sludge. Colour, out of waste. Aspirin, and drugs built to hit one germ. Fertiliser for billions. And India's blue broken, chlorine at Ypres, a factory at Auschwitz. The same tar, the same industry.

[PAUSE 2s]

[VISUAL @ "And the quinine": DATE: 1944. The cinchona bark curl returns beside a paper blueprint of ring structures; name labels ROBERT WOODWARD and WILLIAM DOERING. At "1944", the corner counter comes to centre: "YEARS SINCE THE FLASK · 88", and the NO QUININE stamp turns to a dotted outline: "ON PAPER". At "1918", a yellowed card slides under the blueprint: "LAST STEPS FROM 1918 · NOT RERUN". At "2008", DATE: 2008; the counter runs on to "152"; a small paper flask; a tiny white crystal forms: "QUININE · SMALL YIELD". The stamp lifts off.]

And the quinine? In 1944, eighty-eight years after Perkin's flask, two chemists made it on paper, borrowing their last steps from a 1918 method they never ran. In 2008, a team finally ran it, and got quinine. A little.

[VISUAL @ "Back in 1856": Gaslight brown. DATE: EAST LONDON, EASTER 1856. The back-room bench from 1a, exactly as at the start: the brown flask with its NO QUININE stamp, the black flask beside it. At "purple inside", the black peels back to the mauve swatch. Hold, no motion.]

Back in 1856, an eighteen-year-old set out to make quinine and got, in his words, "no quinine." Only a black sludge, with purple inside. And everything that came after it.

[PAUSE 3s]
