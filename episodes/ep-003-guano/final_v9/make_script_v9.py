"""Write the v9 script from the v8 one: the owner's six notes on the v8 review page and the two cuts agreed in chat.
Run from episodes/ep-003-guano:  python final_v9/make_script_v9.py   -> build_v9/{script.md,script_annotated.md,sections.json,map.json}
map.json: for each v9 paragraph, the v8 paragraph it reuses ("old") and whether its words changed ("new")."""
import json, re, pathlib
OUT = pathlib.Path('build_v9')
src = pathlib.Path('script_annotated.md').read_text(encoding='utf8')

# ---- old blocks: P index -> (list of [..] lines before it, text)
old, sec_of, pend, idx = {}, {}, [], -1
for b in re.split(r'^## ', src, flags=re.M)[1:]:
    h, _, body = b.partition('\n')
    for c in [c.strip() for c in body.split('\n\n') if c.strip()]:
        if c.startswith('['): pend.append(c)
        else:
            idx += 1; old[idx] = (pend, c); pend = []
assert idx == 51, idx
vis = lambda i: [p for p in old[i][0] if p.startswith('[VISUAL')]
txt = lambda i: old[i][1]
P2, P3 = '[PAUSE 2s]', '[PAUSE 3s]'

N0 = ("England, 1798. Three years ago, in towns like Birmingham, hungry crowds rioted, after bad harvests nearly doubled "
      "the price of bread. Now a country curate named Thomas Malthus publishes a book. Its argument is simple, and grim.")
N2 = ("Clearly, he was wrong. Today the earth feeds more than eight billion people, about eight times as many as in his "
      "day. So where did he go wrong? Part of the answer can be found halfway across the world: a chalky white substance, "
      "piled high on three pale rocks off the coast of Peru. It made Peru rich. And that same white treasure drove Peru to "
      "bankruptcy.")
N11 = ("Millions of seabirds eat those fish: cormorants, boobies, pelicans. Century after century, they return to the same "
       "small islands. Almost anywhere else, rain would wash away what they leave behind. Here, it dries in place and piles "
       "up. What looked like snow was a mountain of bird droppings, and it was full of nitrogen. Guano.")
N22 = "The money poured into Lima. The question was what Peru would do with it."
N23 = ("Some of it did real good. In 1854, Peru ended slavery and dropped a tax that only Indigenous people had to pay. "
       "Guano money paid off the slave owners.")
N24 = txt(24).replace(' Hold on to that thought.', '')
assert N24 != txt(24)
N25 = ("In 1860, a Peruvian named Manuel Pardo did the sums. The best guano would last perhaps ten or twelve years. \"This "
       "cannot be eternal,\" he wrote. His advice: turn it into something lasting, before it ran out.")
# Reason: railways were Pardo's own advice (F82), so "Instead, Peru borrowed" contradicted it; the loans paid for several
# railways (F78), one of them over the Andes; "white mountain", because the Andes are a mountain too.
N26 = ("Peru tried, on borrowed money. Around 1870, it raised two loans in London worth more than thirty million pounds, "
       "pledged against guano still on the rocks. The money went into railways. The one over the Andes stopped partway up.")
N27 = "And the white mountain was vanishing. In four years, guano exports fell by more than a third."
N28 = ("By 1872, nearly all the guano income went on interest. That year, Pardo himself became president. He cut spending "
       "and raised taxes. It was too late. In 1876, Peru defaulted.")
N29 = "What had taken centuries to pile up was dug out in about thirty years."
N49 = "Count what Peru's white gold cost. It left Peru an empty treasury, and a mountain scraped to bare stone."

V0 = ['[VISUAL: Cream. DATE: ENGLAND, 1798. REASON: -1. A paper map of Britain; the camera pushes in on England. At "Three years ago", DATE: BIRMINGHAM, 1795, and a pin lands on Birmingham; push through it into the town. A dusk street with a bakery (loaves on the shelves of a bow window, a hanging loaf-shaped sign with no word on it, an oven chimney smoking, flour sacks at the door). At "hungry crowds rioted", a mob: raised fists, torches, BREAD placards, a bonfire in the street. (Torches, fire and placards are illustration, not sourced: F122.) At "nearly doubled the price of bread", the street lifts off: one loaf, and beside it a stack of coins that grows to twice its height as a red price line climbs; card "PRICE OF A LOAF · 1794 → 1795 · ≈ ×2". At "Now a country curate", a paper country church, name label THOMAS MALTHUS; at "publishes a book", the cover: "AN ESSAY ON THE PRINCIPLE OF POPULATION · 1798".]']
V1 = ['[VISUAL @ "People multiply": Two pyramids side by side, no quote card. LEFT, PEOPLE: a row of 1, then 2, 4, 8 below it, each on its word. RIGHT, FOOD: loaves in rows of 1, 2, 3, 4 at the same four heights, each on its word. At "Sooner or later", the people double once more, a row of 16 that runs across the bottom of the frame; at "more mouths than bread", everyone past the ten loaves turns red.]']
V2 = ['[VISUAL @ "Clearly": Both pyramids LIFT off. A paper globe turned to England: "1800 · ≈ 1 BILLION" becomes "TODAY · OVER 8 BILLION". At "where did he go wrong", a question mark over England. At "halfway across the world", the globe turns and a route draws itself from England to Peru; it pulls in to three small chalky white islands with a faint gold edge: unlabelled, no birds. At "bankruptcy", a red stamp lands on the mainland coast: DEFAULT · 1876. Calm hold.]']
V7 = ['[VISUAL: Cream. DATE: ENGLAND AND WALES, 1801–1851. REASON: 0. Split screen. LEFT, 1801: an outline of England and Wales fills with paper people, one for each million; at "almost nine million", 9 people and the card "8.9 MILLION". RIGHT, 1851: the same outline; at "nearly eighteen million", 18 people and "17.9 MILLION". At "Double", a ×2 between the halves.]']
V11 = [vis(11)[0].replace('gold N tokens washing away; right, the same heap under a dry sky, the N tokens staying put, white-gold layers stacking high. (v2) At "Guano"', 'the droppings washing away; right, under a dry sky, white-gold layers pile up. At "full of nitrogen", gold N tokens burst out all over the mountain. At "Guano"')]
assert V11 != vis(11)
V17 = ['[VISUAL @ "The British agents": A grand paper country house rises on a green lawn, label TYNTESFIELD. At "foreign birds", a plain verse card: "selling the turds of foreign birds". Hold.]']
V22 = ['[VISUAL @ "The money poured": Ledger. DATE: LIMA, 1850s. Lima\'s skyline in paper; coins stream from the islands into the state seal. The budget gauge sits in the corner at ≈80%. Calm hold.]']
V23 = [vis(23)[0].replace('At "head tax", a second card: "INDIAN HEAD TAX DROPPED"', 'At "dropped a tax", a second card: "TAX ON INDIGENOUS PEOPLE · DROPPED"')]
assert V23 != vis(23)
V25 = ['[VISUAL @ "In 1860": Ledger. DATE: PERU, 1860. A paper hand writes a column of sums; name label MANUEL PARDO (no likeness). At "ten or twelve years", an hourglass card: "10–12 YEARS", sand starting to fall. At "cannot be eternal", quote card: "This cannot be eternal." — Manuel Pardo, 1860 (English: P. Gootenberg). At "something lasting", a slice of the white heap becomes a stone viaduct with a small train on it.]']
V26 = ['[VISUAL: Ledger paper. DATE: LONDON, c. 1870. REASON: 2. At "borrowed money", a London bank; two loan certificates stamp in: "£11.9 MILLION · 1870", "≈ £21.5 MILLION · 1872"; at "pledged", a chain closes round the white heap. At "railways", cutaway of the Andes, a paper rail line climbs from the coast; at "stopped partway up", it halts at a barrier.]']
V27 = ['[VISUAL @ "And the white mountain": Navy ocean. DATE: CHINCHA ISLANDS, 1869–1873. The three white islands are stripped layer by layer; at "four years", "1869 · ≈575,000 TONS" falls to "1873 · <350,000 TONS".]']
V28 = ['[VISUAL: Dark slate. DATE: PERU, 1872. REASON: 2. The budget gauge, full size; at "interest", its gold fill turns to red INTEREST. At "Pardo himself", name card MANUEL PARDO · PRESIDENT, 1872. At "cut spending", "raised taxes", two paper cards land on their words. At "too late", they LIFT off; DATE: PERU, 1876; at "defaulted", the gauge drains and a red stamp lands: DEFAULT · 1876. Hold.]']
V29 = ['[VISUAL @ "What had taken": Two bars, "CENTURIES TO PILE UP" very long, "≈30 YEARS TO DIG OUT" very short, over the last bare rock. Hold.]']
V49 = ['[VISUAL: Dark slate, then ledger. DATE: PERU, 1876. REASON: -1. At "empty treasury", the drained budget gauge with its DEFAULT stamp; at "scraped to bare stone", the white mountain is cut down to bare rock. Calm, no new motion.]']

# v9 order: (section id, title, chapter, [(old index, new text or None, visuals or None, pause line before it or None), ...])
S = [
 ('1a', 'The trap', 'intro', [(0, N0, V0, None), (1, None, V1, None), (2, N2, V2, None)]),
 ('1b', 'Five chapters', 'intro', [(3, None, None, P2), (4, None, None, None)]),
 ('2a', 'The limit', 'ch1', [(5, None, None, P3), (6, None, None, None)]),
 ('2b', 'The squeeze', 'ch1', [(7, None, V7, None), (8, None, None, None), (9, None, None, None)]),
 ('3a', 'The mountain', 'ch2', [(10, None, None, P3), (11, N11, V11, None), (12, None, None, P2), (13, None, None, None)]),
 ('3b', 'The golden age', 'ch2', [(14, None, None, P2), (15, None, None, None), (16, None, None, None), (17, None, V17, None), (22, N22, V22, None)]),
 ('4a', 'The spending', 'ch3', [(23, N23, V23, P3), (24, N24, None, None), (25, N25, V25, None)]),
 ('4b', 'The loans', 'ch3', [(26, N26, V26, None), (27, N27, V27, None)]),
 ('4c', 'The crash', 'ch3', [(31, N28, V28, None), (30, N29, V29, P2), (35, None, None, P2)]),
 ('5a', 'The peril', 'ch4', [(36, None, None, P3), (37, None, None, None)]),
 ('5b', 'The air', 'ch4', [(38, None, None, None), (39, None, None, P2), (40, None, None, None), (41, None, None, P2)]),
 ('6a', 'The other treasure', 'ch5', [(42, None, None, P3), (43, None, None, None), (44, None, None, None), (45, None, None, None)]),
 ('6b', 'The rule', 'ch5', [(46, None, None, None), (47, None, None, None), (48, None, None, None)]),
 ('6c', 'The three rocks', 'ch5', [(49, N49, V49, P3), (50, None, None, None), (51, None, None, None)]),
]
# the kept paragraphs must carry the pauses they had in v8
for sid, _, _, ps in S:
    for o, new, _, pause in ps:
        had = next((p for p in old[o][0] if p.startswith('[PAUSE')), None)
        if new is None and had != pause: print('pause differs', sid, 'P%d' % o, 'v8', had, 'v9', pause)

head = f"""# White Gold (ep-003, guano, about 10½ minutes): annotated script, v9

v9 (2026-12-23) = v8 with the owner's six notes on the v8 review page (shots 1a-1, 1a-2, 1a-3, 2b-1, 3a-2, 4a-2) and two cuts
agreed in chat: the Chinese labourers (old 3b end and all of 3c) are out, and the Peru part (old 4a end, 4b, 4c) is told in
five short paragraphs. The full notes on spine, clues and kit grammar are in `../script_annotated.md` (v8); they still hold,
except: named people are now Malthus, Pardo, Crookes, Haber and, once, Carl Bosch (Peck and Meiggs are out).
Fact base: `../facts.md` (new rows F122–F123: the 1795 riot and the price of bread).

"""
script, ann, secs, mp = [], [head.rstrip()], [], []
last_pause = None
for sid, title, chap, ps in S:
    script.append(f'## {sid} {title}'); ann.append(f'## {sid} {title}')
    secs.append(dict(id=sid, title=title, wpm=148, pause=0.8, style='', chapter=chap))
    for o, new, v, pause in ps:
        t = new or txt(o)
        if pause: ann.append(pause)
        ann += (v or vis(o)); ann.append(t); script.append(t)
        mp.append(dict(i=len(mp), section=sid, old=o, new=bool(new), text=t))
ann.append(P3)
OUT.joinpath('script.md').write_text('\n\n'.join(script) + '\n', encoding='utf8')
OUT.joinpath('script_annotated.md').write_text('\n\n'.join(ann) + '\n', encoding='utf8')
OUT.joinpath('sections.json').write_text(json.dumps(secs, indent=2), encoding='utf8')
OUT.joinpath('map.json').write_text(json.dumps(mp, indent=1, ensure_ascii=False), encoding='utf8')
w = lambda s: len(re.findall(r"[\w'’]+", s))
print(len(mp), 'paragraphs;', sum(w(m['text']) for m in mp), 'words (v8:', sum(w(t) for _, t in old.values()), ')')
