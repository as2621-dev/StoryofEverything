"""The sounds of ep-011 The Sleep, cut v1, part by part: (time in the part, name in assets/sfx, gain, what it is[, length]). A quiet film: most sounds are soft, and nothing startles.
The breath of a sleeper is this film's own sound; the pens of the drum, the one chord from Geneva, the golden ring and the whale come back at their places."""
from lib import w, we
tag = lambda t, note, g=-13: (t, "ui_click_soft", g, note)
dot = lambda t, note, g=-11: (t, "ui_pop", g, note)
num = lambda t, note, g=-9: (t, "stamp", g, note)
turn = lambda t, note, g=-12: (t, "paper_slide", g, note)
go = lambda t, note, g=-14: (t, "ui_whoosh_short", g, note)
air = lambda t, note, g=-14: (t, "ui_whoosh", g, note)
card = lambda p, name: [turn(.32, "chapter card", -9), tag(w(p, "chapter"), "chapter"), num(w(p, name), name, -10)]
run = lambda t, n, step, name, g, note: [(t + i * step, name, g - (i % 3), note) for i in range(n)]
breath = lambda t, g=-13, note="the breath of a sleeper": (t, "sleep_breath", g, note)
night = lambda t, sec, g=-23: (t, "crickets", g, "a warm night", sec)
click = lambda t, note, g=-9: (t, "lamp_click", g, note)
ring = lambda t, g=-13: (t, "glow", g, "the golden ring")


stars = lambda: [w(4, x) - .1 for x in ("sends the", "brain switch", "when to sleep", "when do we", "change a dream")]   # the five stars (c0/stars.js: Q)
signal = lambda: [w(54, "left right"), w(54, "right"), w(54, "left right", 2), w(54, "right", 2)]   # left, right, left, right (c5/signal.js: T)


def c0(a):
    q, o = a("intro"), [w(1, "one"), w(1, "two")]
    def world(t0, fast=1.9):
        L = [(0, "paper_slide", -11, "the shore"), (.16, "paper_slide", -14, "the hills"), (.42, "paper_slide", -13, "the dunes"), (.46, "ui_pop", -16, "the city"), *[(.6 + .15 * i, "ui_pop", -18 + i % 2, "a tower") for i in range(5)], (.8, "ui_pop", -15, "the stone man"), (.86, "ui_pop", -15, "the elephant"), (.93, "ui_pop", -16, "the igloo"), (1.0, "ui_pop", -16, "the sphinx"), *[(1.1 + .12 * i, "ui_pop", -17, "a pyramid") for i in range(4)], (1.22, "ui_pop", -14, "the moon"), (1.5, "ui_pop", -16, "the satellite"), (1.62, "ui_pop", -13, "the rocket"), *[(1.58 + .1 * i, "ui_pop", -17, "a windmill") for i in range(3)]]
        return [(round(t0 + t / fast, 3), n, v, note) for t, n, v, note in L]
    return [
        night(.05, 12.3, -24), (1.6, "ui_whoosh", -15, "the flight through the lit window"), (2.95, "scroll", -13, "the scribe and his book of dreams"), go(w(0, "if you looked") - .15, "the dream rises out of the book"), dot(w(0, "looked out") - .05, "the window"), dot(w(0, "hear you call") - .15, "somebody hears", -13), tag(w(0, "that was good") + .35, "good"),
        turn(a("red") + .05, "the book itself"), dot(w(0, "were bad"), "bad", -13), (w(0, "written in red") - .25, "quill", -13, "written in red", 1.7),
        turn(a("cure") + .05, "the cure"), (w(0, "bread and herbs"), "mug", -16, "the bread on the table"), (w(0, "herbs") - .25, "paper_rustle", -17, "herbs", .9), (w(0, "wet them") + .1, "splash", -19, "beer", .9), (w(0, "rubbed") - .1, "grains", -19, "rubbed on the face"),
        air(a("nap") + .05, "America, a few years ago"), (a("nap") + .1, "fridge_hum", -22, "the laboratory", 9.0), (w(1, "nap") - 1.75, "ui_whoosh", -16, "the flight through the window of the control room"), (w(1, "nap"), "lamp_click", -13, "the light goes out"), breath(a("nap") + 1.0, -14), go(w(1, "he was dreaming") - .1, "his dream opens"), dot(w(1, "he was dreaming") + .1, "the game", -13), (w(1, "then he heard"), "radio_ping", -19, "a voice from outside"), tag(w(1, "eight minus six") - .05, "8 - 6"),
        turn(a("answer") + .05, "his eyes", -14), *[z for k in (0, 1) for z in (go(w(1, "left and right", k + 1) - .05, "the eyes: left", -18), go(w(1, "left and right", k + 1) + .45, "the eyes: right", -18), dot(o[k] - .03, ["one", "two"][k]))], tag(w(1, "correct") - .12, "correct"), ring(w(1, "correct"), -17),
        breath(a("asleep") + .15, -8),
        turn(a("fromto") + .05, "from the bread"), dot(w(2, "bread"), "bread", -13), go(w(2, "to talking") - .45, "to today"), dot(w(2, "to talking") + .45, "the talking bubble"),
        night(a("onewindow") + .05, q - a("onewindow")),
        (q, "waves", -9, "the sea rises", 4.6), (q, "ui_whoosh", -9, "the sea rises"), *world(q + .58), (q + 1.75, "rumble", -17, "the rocket", 2.4), (q + .72, "wing_flap", -11, "the pelican"), (q + 1.1, "wing_flap", -11, "the pelican"), (q + 1.47, "wing_flap", -12, "the pelican"), (q + 1.8, "wing_flap", -14, "the pelican"),
        (q + 1.66, "stamp", -7, "the toy whale lands on the compass"), (q + 1.68, "ui_pop", -10, "a soft toy"), (q + 1.86, "ui_whoosh_short", -12, "the name opens"), (q + 2.5, "ui_click_soft", -10, "Interesting"), (q + 2.6, "splash", -6, "the whale is in the sea"), (q + 3.9, "waves", -8, "the sea rises again", 2.0), (q + 3.95, "ui_whoosh", -11, "the sea rises again"),
        night(a("nora") + .1, 12.4), dot(w(3, "nora"), "Nora", -13), tag(w(3, "nine"), "nine"), (w(3, "several") - .3, "deep_sea", -21, "something dark over the roofs", 6.0),
        night(a("stars") + .1, 13.6, -25), *[(t, "ui_pop", -14, "a star") for t in stars()], ring(w(4, "five"), -19),
        *run(a("roadmap") + .12, 5, .09, "paper_slide", -15, "five covers"), tag(w(5, "five"), "five chapters"), (w(5, "the temple") + .05, "stone_scratch", -17, "chapter one, the temple", 1.0), (w(5, "the drum") + .05, "pens_wild", -13, "chapter two, the drum", 1.1), (w(5, "the cave") + .05, "chain", -20, "chapter three, the lantern in the cave", .9), (w(5, "the tomato") + .1, "splat", -11, "chapter four, the tomato"), (w(5, "the new") + .1, "quill", -13, "chapter five, the pencil", 1.0)]


def c1(a):
    t11, L, n13 = w(11, "thunder"), w(13, "for more than"), w(13, "nobody knew"); step = max(.5, (n13 - L) / 4)
    return [
        *card(6, "one"), night(a("temple") + .1, 6.4), tag(w(7, "in greece") + .3, "Greece, about 350 BC"), (a("temple") + .5, "march", -21, "people walk up to the temple", 3.2),
        turn(a("hall") + .05, "the long hall"), *[dot(w(7, "brought") - .1 + i * .16, "a small gift", -16) for i in range(5)], *[(w(7, "evening") + .1 + i * .36, "screen_dark", -18, "a lamp goes out") for i in range(5)], (w(7, "dogs lived"), "paper_rustle", -19, "a dog lies down", .8), (w(7, "asclepius") - .3, "glow", -17, "the god's place"), breath(w(7, "everybody waited") + .4, -15),
        turn(a("euphanes") + .05, "one of them, a boy"), breath(a("euphanes") + .6, -17), tag(w(8, "euphanes"), "Euphanes"), go(w(8, "he dreamed") - .1, "his dream opens"), (w(8, "he dreamed") + .3, "glow", -16, "the god"), dot(w(8, "what will") - .05, "what will you give me?", -14), dot(w(8, "ten knucklebones") - .05, "ten knucklebones", -14), *[(w(8, "ten knucklebones") + .05 + i * .11, "bead", -14 - i % 3, "the little bones") for i in range(6)],
        air(a("morning") + .05, "morning", -16), *[(a("morning") + 1.0 + i * .13, "bead", -13 - i % 2, "he catches the bones") for i in range(4)], tag(w(8, "he was well") + .25, "well again"),
        turn(a("stone") + .05, "the stone"), (w(9, "you can still") - .4, "stone_scratch", -16, "you can still read it"), dot(w(9, "is it true") - .05, "is it true?"),
        go(a("temples") + .05, "all over the Greek world"), *run(w(9, "people believed") - .1, 9, .16, "ui_pop", -18, "temples"), num(w(9, "people believed") + .5, "more than 300 temples", -11),
        turn(a("aristotle") + .05, "Aristotle"), tag(w(10, "aristotle"), "Aristotle"), breath(a("aristotle") + 1.2, -18, "the dog sleeps"), (w(10, "dogs bark") + .55, "dog_bark", -13, "it barks in its sleep"), (w(10, "dogs bark") + 1.05, "dog_bark", -15, "and again"), go(w(10, "so dogs dream") - .1, "the dog's dream"), dot(w(10, "and why") - .05, "why a dog?"), (w(10, "from inside") - .1, "glow", -16, "from inside us"),
        turn(a("thunder") + .05, "a sleeper", -14), (w(11, "a tiny sound"), "radio_ping", -21, "a tiny sound"), go(w(11, "there it grows") - .1, "into the dream"), (t11 - .75, "thunder", -10, "it grows to thunder"),
        turn(a("dinner") + .05, "dinner"), dot(w(12, "from dinner") + .1, "dinner"), (w(12, "like steam") - .2, "boil", -20, "a pot of soup", 3.4), (w(12, "something warm"), "ui_whoosh", -19, "something warm rises"), breath(w(12, "nodded off") + .15, -13),
        num(w(13, "wrong") + .15, "not dinner", -11), go(w(13, "but he was"), "inside us"), (w(13, "inside us"), "glow", -16, "inside us"),
        turn(a("lamps") + .05, "how do you look inside?", -14), *[(L - .1 + i * step, n, g, note, sec) for i, (n, g, note, sec) in enumerate([("fire", -20, "an oil lamp", 1.2), ("fire", -21, "a candle", 1.2), ("hiss", -21, "a gas lamp", .8), ("lamp_click", -11, "a light bulb", .17)])],
        night(a("bed10") + .1, 13.5), breath(a("bed10") + 1.6, -13), breath(a("bed10") + 6.6, -14)]


def c2(a):
    n20 = w(20, "the pens did")
    return [
        *card(15, "two"), turn(a("lampheads") + .05, "a lamp in every head"), *[click(w(16, "lamp at night") - .35 + i * .33, "a lamp clicks out", -11) for i in range(5)],
        night(a("stonehouse") + .1, 5.2), tag(w(17, "in the 1930s") + .2, "near New York, 1930s"), air(w(17, "stone house") - .2, "towards the window", -17),
        turn(a("wires") + .05, "the house cut open"), tag(w(17, "named henry") + .35, "Henry"), (w(17, "wires all over") - .1, "paper_rustle", -18, "wires", 1.2), *[(w(17, "wires all over") + i * .2, "bead", -18, "a wire on his head") for i in range(5)], go(w(17, "alfred loomis") - .5, "his father behind the wall"), tag(w(17, "alfred loomis"), "Alfred Loomis"),
        turn(a("germany") + .05, "a doctor in Germany"), *[(w(18, "tiny electric") + i * .55, "spark", -27, "a tiny spark", .3) for i in range(3)], (w(18, "a pen can"), "quill", -14, "the pen draws", 2.4), tag(w(18, "it does not"), "it does not hurt"),
        turn(a("nobelief") + .05, "the paper"), *[dot(w(18, "did not believe") - .1 + i * .22, "?", -14) for i in range(3)],
        turn(a("couch") + .05, "their machines"), *run(w(19, "their machines") + .1, 3, .18, "ui_pop", -15, "their machines"), go(w(19, "a drum") - .35, "the drum"), (w(19, "a drum") - .05, "crane_motor", -25, "the drum turns", 3.0), go(w(19, "long as a couch") - .35, "a couch beside it"), dot(w(19, "long as a couch") + .55, "as long as a couch"), (w(19, "paper wrapped") - .1, "scroll", -14, "paper round the drum"), (w(19, "the pens") + .1, "pens_calm", -17, "the pens", 2.4),
        (a("pens") + .1, "pens_calm", -11, "small, quick waves", 3.9), breath(w(20, "fell asleep") - .1, -15, "Henry falls asleep"), (n20 - .3, "pens_slow", -9, "the pens do not stop", 6.0),
        (a("waves") + .1, "pens_slow", -15, "big and slow", 3.2), (w(21, "far out") - .7, "waves", -15, "the sea far out at night", 5.4),
        turn(a("sailboat") + .05, "a trick", -14), breath(a("sailboat") + .4, -14), *[(w(22, "played a trick") - .3 + i * .42, "boot", -17, "his father on tiptoe") for i in range(4)], go(w(22, "sailboat") - .6, "his sailboat"), (w(22, "on fire") - .1, "fire", -12, "on fire", 1.9),
        (w(22, "henry flew") - .1, "ui_whoosh", -9, "Henry flies out of bed"), (w(22, "the wires") - .1, "cable_snap", -14, "the wires"), (w(22, "the wires") + .15, "chain", -20, "the wires", 1.1), *[(w(22, "climb up") - .1 + i * .52, "boot", -9, "he runs up the wall") for i in range(5)], (w(22, "the wall") + .3, "thud", -15, "the picture on the wall shakes"),
        (a("fine") + .1, "waves", -17, "the boat is fine", 3.6), (a("fine") + .9, "gulls", -23, "morning", 2.4), (a("fine") + .5, "ship_creak", -21, "it rocks"),
        turn(a("listen") + .05, "deep sleep", -15), breath(a("listen") + .4, -16), (w(22, "is listening"), "glow", -16, "one small light stays awake"),
        turn(a("twocards") + .05, "the lamp in the head"), num(w(23, "does not switch off") + .3, "it stays on", -12), turn(w(23, "the sun outside"), "the sun outside"), turn(w(23, "something inside"), "something inside us"),
        night(a("bed11") + .1, 9.2), breath(a("bed11") + 1.2, -13), (w(24, "big slow") - .5, "ui_whoosh_cinematic", -21, "slow waves of light")]


def c3(a):
    r, k, n, s31 = w(30, "his body had"), w(28, "alarm clock"), w(28, "no sun"), w(31, "sixteen")
    return [
        *card(25, "three"), turn(a("sunhouse") + .05, "the house"), dot(w(26, "who tells") + .1, "who tells us when to sleep?", -14), (w(26, "you have to go") - .35, "ui_whoosh_cinematic", -14, "down through the earth"), (w(26, "never shines") - .2, "drip", -13, "a cave"), (w(26, "never shines") + .8, "drip", -15, "a cave"),
        tag(w(27, "kentucky") + .2, "Kentucky, June 1938"), *[(a("kentucky") + .6 + i * 1.7, "march", -18, "two men with lanterns", 1.75) for i in range(4)], tag(w(27, "nathaniel"), "Nathaniel Kleitman"), tag(w(27, "one of his"), "his student"), (w(27, "moved into"), "drip", -14, "the cave"),
        air(a("deep") + .05, "under the ground", -15), *run(w(27, "ten story") - .55, 9, .1, "bead", -18, "floor by floor"), num(w(27, "ten story") + .3, "ten stories down", -12), go(w(27, "it was so cold") - .5, "down to the men"), (w(27, "it was so cold"), "storm", -27, "cold air", 5.5), (w(27, "heavy coats"), "paper_rustle", -19, "coats", .8), turn(w(27, "in june") - .05, "June"),
        dot(n, "no sun"), num(n + .35, "no sun", -13), (k - .35, "alarm_ring", -15, "the alarm clock"), (k + .9, "clock_tick", -18, "it ticks", 4.2), go(w(28, "made a day") - .45, "two days side by side"), num(w(28, "twenty eight") - .1, "28 hours", -12), dot(w(28, "if the body") + .05, "which day does the body follow?"),
        turn(a("twomen") + .05, "two men"), breath(a("twomen") + .5, -16), (w(29, "got used") - .7, "alarm_ring", -17, "the alarm clock", 1.1), tag(w(29, "got used"), "got used to it"), tag(w(29, "kleitman's did") + .35, "did not"), (w(29, "it was night") - .5, "clock_tick", -19, "whatever the clock says", 3.4),
        *run(a("out32") + .2, 7, .3, "bead", -17, "the days"), num(w(30, "thirty two days") + .1, "32 days", -11), *[(w(30, "they walked") + .1 + i * .62, "boot", -16, "they walk out") for i in range(3)], (w(30, "they walked") + .4, "ui_whoosh", -18, "sunlight"), dot(w(30, "new beard"), "a new beard", -14), dot(r - .1, "a small clock in each of them", -14), (w(30, "so there is") + .1, "glow", -14, "a clock inside us"), (w(30, "a clock"), "clock_tick", -19, "it ticks", 2.6),
        turn(a("spot") + .05, "the clock", -15), (w(31, "a tiny spot"), "glow", -17, "a tiny spot"), (w(31, "old watch") - .6, "clock_tick", -17, "an old watch", 3.2), tag(w(31, "a few minutes"), "a few minutes late"), (w(31, "the morning light"), "ui_whoosh", -18, "the morning light"), tag(w(31, "sets it right"), "set right"),
        (a("station") + .05, "ui_whoosh_cinematic", -16, "the space station"), (a("station") + .1, "fridge_hum", -22, "the station", 6.2), num(s31 - .05, "16 sunrises a day", -12), click(w(31, "special lamps") + .1, "a blue lamp", -10), click(w(31, "special lamps") + 1.0, "a red lamp", -12),
        turn(a("screen") + .05, "a bright screen", -14), (w(31, "a bright screen"), "ui_click_soft", -14, "the screen"), (w(31, "tells your clock"), "ui_whoosh_short", -17, "the clock jumps back"), num(w(31, "still day") - .1, "still day!", -12),
        night(a("bed1") + .1, 11.3), breath(a("bed1") + 1.2, -13), (w(32, "a small clock") - .1, "glow", -17, "a small clock"), (w(32, "a small clock") + .4, "clock_tick", -22, "it ticks", 3.6)]


def c4(a):
    T1, T2, ag, wk = w(39, "throwing") - .25, w(39, "throwing", 2) - .2, w(42, "but the next"), w(41, "wake them"); D = ("left", "right", "up", "down"); j35 = [w(35, x) for x in D]
    return [
        *card(33, "four"), (a("chicago") + .1, "storm", -25, "snow and wind", 9.8), dot(w(34, "when do we") + .1, "when do we dream?", -14), tag(w(34, "chicago") + .1, "Chicago, December 1951"),
        turn(a("machine") + .05, "the basement"), (w(34, "old machine") - .35, "ui_whoosh_short", -15, "the old machine"), (w(34, "old machine") + .1, "ship_creak", -21, "it is very old"), (w(34, "its pens"), "pens_wild", -14, "its pens", 2.6), tag(w(34, "armond"), "Armond"), dot(w(34, "who was eight"), "eight", -14),
        *[(a("dad") + .4 + i * .52, "boot", -16 - (i % 2) * 2, "hand in hand down the corridor") for i in range(7)],
        turn(a("jump") + .05, "wires beside his eyes"), *[(w(35, "taped") - .2 + i * .22, "bead", -17, "a wire") for i in range(3)], *[z for i, t in enumerate(j35) for z in (go(t - .05, D[i], -17), (t, "quill", -15, "the pens jump along", .45))],
        click(w(35, "went out"), "the light goes out"), (w(35, "went out") + .3, "pens_calm", -17, "the machine", 3.4), dot(w(35, "coffee") - .05, "coffee", -15), (w(35, "coffee") + .1, "mug", -15, "coffee"), (w(35, "pretzels"), "ice_crack", -25, "a pretzel", .3),
        (a("swing") + .1, "clock_tick", -20, "hours later", 1.6), (w(36, "began to swing") - .15, "pens_wild", -9, "the pens begin to swing", 3.9),
        turn(a("look") + .05, "he must be awake", -15), (w(36, "he went in") - .3, "ship_creak", -17, "the door"), *[(w(36, "he went in") + .1 + i * .5, "boot", -18, "on tiptoe") for i in range(2)], breath(w(36, "but the boy") - .2, -12),
        (a("broken") + .05, "pens_wild", -9, "the pens go on swinging", 3.6), num(w(36, "broken again"), "broken again?", -13),
        turn(a("really") + .05, "it is not broken", -15), (w(37, "the eyes really") - .1, "pens_wild", -13, "the eyes are moving", 3.6), dot(w(37, "the eyes really") - .05, "under closed lids", -14),
        (a("longago") + .1, "fire", -16, "a fire", 2.8), (a("longago") + 2.6, "fire", -17, "a fire", 2.6), breath(w(37, "a sleeping child") + .1, -14), go(w(37, "or on a dog") - .25, "a dog"), (w(37, "or on a dog") + .7, "dog_bark", -18, "it runs in its sleep"),
        *run(a("many") + .15, 4, .22, "ui_pop", -15, "many people"), breath(a("many") + 1.0, -16), turn(w(38, "it happened") - .6, "one whole night"), (w(38, "it happened") - .1, "pens_wild", -14, "several times a night", 2.6), tag(w(38, "several"), "several times"), *run(w(38, "and when he") + .35, 4, .42, "ui_pop", -13, "a dream"),
        turn(a("tomato") + .05, "what are the eyes looking at?", -15), *[z for k in (1, 2) for z in (go(w(39, "left and right", k) - .05, "left", -18), go(w(39, "left and right", k) + .45, "right", -18))], (w(39, "woke the") - .15, "ui_click_soft", -14, "he wakes the sleeper up"), dot(w(39, "and asked"), "?", -14), go(w(39, "two people") - .6, "the dream"), *[z for i in range(4) for z in ((T1 + i * .95, "ui_whoosh_short", -15 - i, "a tomato flies"), (T1 + .62 + i * .95, "splat", -11 - i, "a tomato"))],
        turn(a("basket") + .05, "another sleeper", -15), go(w(39, "up and") - .05, "up", -18), go(w(39, "down") - .05, "down", -18), *[z for i in range(3) for z in ((T2 + i * 1.1, "ui_whoosh_short", -16 - i, "a ball flies"), (T2 + .8 + i * 1.1, "flag", -14 - i, "through the net"), (T2 + 1.15 + i * 1.1, "thud", -17 - i, "the ball on the floor"))], tag(w(39, "so sometimes") + .1, "sometimes, the eyes follow the dream"),
        breath(a("still") + .2, -15), go(w(40, "throw a ball"), "a ball in the dream"), tag(w(40, "arms and legs"), "arms and legs rest"), (w(40, "but your eyes") - .3, "pens_wild", -16, "only the eyes keep moving", 2.8), tag(w(40, "but your eyes") + .1, "the eyes keep moving"),
        night(a("outside") + .1, 9.5, -25), (w(41, "most likely"), "glow", -17, "most likely dreaming"), (w(41, "a bad dream") - .6, "deep_sea", -20, "a gray cloud", 2.6), click(wk - .03, "the light goes on"), dot(wk + .15, "the cloud is gone", -15),
        night(a("bed3") + .1, 10.8), breath(a("bed3") + .7, -14), (w(42, "nora's eyes") - .3, "pens_wild", -21, "her eyes begin to move", 2.4), go(w(42, "we see") - .35, "her dream", -16), (w(42, "something big") - .8, "deep_sea", -16, "something big and dark", 3.6),
        (a("again") + .1, "ui_whoosh_short", -14, "she wakes up"), click(w(42, "light on") - .03, "the light"), night(a("again") + 1.0, 10.5, -25), breath(w(42, "fall asleep") + .1, -14), go(ag - .15, "the next night", -16), (w(42, "the shadow") - .4, "deep_sea", -15, "the shadow is back", 3.0)]


def c5(a):
    e, b, g49 = lambda x, n=1: w(54, x, n), lambda x: w(46, x), w(49, "one chord"); S4 = signal()
    return [
        *card(43, "five"), night(a("windows25") + .1, 13, -25), (w(44, "everybody"), "ui_whoosh", -20, "small gray clouds"), num(w(44, "about one") + .12, "1 in 25", -12), (w(44, "again and"), "deep_sea", -22, "again and again", 3.0), *run(w(44, "and some") + .1, 3, .35, "ui_pop", -16, "some children too"),
        turn(a("habit") + .05, "a meadow"), (a("habit") + .5, "march", -18, "always the same way", 3.3), (a("habit") + 3.9, "march", -19, "the path gets deeper", 2.6), tag(w(45, "like a habit"), "a habit"), go(w(45, "something better"), "a new way"), (w(45, "something better") + .3, "march", -19, "a new path", 2.8), (w(45, "something better") + .2, "glow", -18, "something better"),
        turn(a("newmexico") + .05, "New Mexico"), tag(a("newmexico") + .5, "New Mexico, 1987"), turn(w(45, "told people") - .3, "another ending", -13),
        (b("the monster") - .35, "ui_pop", -12, "a monster"), (b("as small") + .05, "ui_whoosh_short", -13, "it gets small"), dot(b("ant") - .1, "as small as an ant", -15), (b("blows it") - .1, "hiss", -17, "and it is blown away", 1.2),
        turn(a("picture") + .05, "eyes closed", -15), (w(46, "picture the"), "glow", -18, "the new ending"), tag(w(46, "a few"), "a few minutes a day"), *run(w(46, "children who") + .3, 6, .14, "ui_pop", -17, "children"), tag(w(46, "small study"), "a small study"), *run(w(46, "fewer") + .1, 4, .28, "ui_click_soft", -15, "fewer nightmares"), turn(w(46, "nine months") - .75, "nine months later"), tag(w(46, "still true"), "still true"),
        turn(a("table") + .05, "the kitchen table"), (w(47, "draws the") - .1, "quill", -13, "she draws the shadow", 3.2), dot(w(47, "beside her") + .6, "her toy whale", -14), dot(w(47, "what if") + .1, "what if?", -14), (w(47, "she draws") - .2, "quill", -13, "the shadow gets a face", 4.0), (w(47, "is the whale"), "glow", -16, "it is the whale"),
        (w(47, "hangs it"), "paper_rustle", -14, "she hangs it up", .9), dot(w(47, "hangs it") + .5, "a pin", -14), night(a("hang") + .2, 5.0, -25),
        click(a("dark") + .75, "the light goes out"), night(a("dark") + 1.0, 12.5, -24), dot(w(48, "how do") + .1, "?", -15), breath(w(48, "asleep") - .3, -15), turn(w(48, "a part") - .3, "a part of us is listening", -14), turn(w(48, "and a tiny") - .3, "a tiny sound", -14), (w(48, "sound") + .3, "radio_ping", -20, "a tiny sound"),
        (a("icecream") + .2, "bell", -12, "the ice cream truck", 2.2), (a("icecream") + 1.9, "bell", -15, "it comes nearer", 1.9), dot(w(49, "of ice cream"), "ice cream", -12),
        turn(a("geneva") + .05, "Geneva"), tag(a("geneva") + .5, "Geneva, Switzerland"), go(w(49, "a soft") - .4, "a piano", -16), (g49 - .05, "piano_chord", -4, "one chord on a piano"),
        *run(a("thirtysix") + .3, 12, .06, "ui_pop", -20, "36 people"), num(a("thirtysix") + .6, "36", -13), go(w(49, "and half") - .2, "one half hears it", -16), (w(49, "the chord"), "piano_chord", -9, "the chord"), (w(49, "the new ending") - .1, "glow", -16, "the new ending"),
        night(a("headband") + .1, 13.2, -26), turn(a("headband") + .05, "a headband", -15), (w(50, "it read") - .1, "pens_calm", -16, "it reads the waves", 3.6), go(w(50, "like the drum") - .45, "like the drum", -16), (w(50, "most likely"), "ui_click_soft", -15, "now"), (w(50, "the chord") - .05, "piano_chord", -8, "the chord, very softly"), (w(50, "then it played"), "ui_click_soft", -17, "it plays"),
        turn(a("twoweeks") + .05, "two weeks later"), *run(a("twoweeks") + .7, 7, .2, "bead", -18, "night after night"), num(w(51, "had almost") + .35, "almost none", -12), tag(w(51, "but still"), "about one a week"), tag(w(51, "small study"), "a small study"), go(w(51, "so others") - .3, "others try it again"),
        (a("help") + .2, "deep_sea", -19, "a gray cloud", 5.4), dot(w(52, "can you") + .1, "can you call for help?", -14), *[(w(52, "can you") + .5 + i * .8, "glow", -23, "a small light", 1.2) for i in range(2)],
        breath(a("rest") + .2, -16), tag(a("rest") + .55, "arms and legs rest"), (w(53, "but your eyes") - .1, "pens_wild", -17, "the eyes do not", 2.6), go(w(53, "that is how") - .1, "the young man", -16), dot(w(53, "answer") - .1, "2", -13),
        turn(a("nov26") + .05, "November 2026"), tag(a("nov26") + .45, "November 2026"), (e("she had") - .35, "deep_sea", -18, "a nightmare", 3.4), (e("suddenly") + .1, "glow", -14, "suddenly she knows"), tag(e("it was a dream") + .1, "it is a dream"),
        *[go(t, x, -17) for t, x in zip(S4, ("left", "right", "left", "right"))], *[(t, "quill", -16, "the pen", .4) for t in S4], tag(e("i know") - .1, "I know that I am dreaming"),
        *[(e("woke people") - .1 + i * .3, "ui_click_soft", -15, "they wake people up") for i in range(2)], go(e("so now") - .3, "so now", -16), *[go(e("to call") + .1 + i * .35, "the signal", -17) for i in range(4)], (e("to call") + .3, "radio_ping", -18, "a call for help"), *run(e("to call") + .5, 3, .24, "boot", -18, "somebody runs to wake her"),
        (a("sec34") + .1, "clock_tick", -15, "thirty-four seconds", 2.6), num(a("sec34") + .1, "34 seconds", -13), click(w(55, "she was awake") - .12, "awake"), dot(w(55, "oh my") - .12, "Oh my!", -12), breath(w(55, "and then") + .6, -14),
        turn(a("window") + .05, "nobody before"), tag(w(56, "nobody had"), "nobody before"), tag(w(56, "and others"), "others still have to check"), (w(56, "in the old") - .3, "scroll", -14, "the old book"), dot(w(56, "a window") - .1, "a window", -14), go(w(56, "now somebody") - .45, "now", -16), (w(56, "somebody did") - .1, "glow", -13, "somebody hears"),
        turn(a("parents") + .05, "practice"), *run(w(57, "but it takes") + .35, 6, .09, "bead", -18, "practice"), *run(w(57, "if bad") + .2, 4, .42, "boot", -19, "her parents come to her"), go(w(57, "or a doctor") - .25, "a doctor", -17), tag(w(57, "you do not", 2), "you do not have to do it alone"),
        night(a("bed3b") + .1, 7.6), breath(a("bed3b") + .5, -14), (w(58, "the shadow") - .8, "deep_sea", -14, "the shadow comes again", 6.0),
        (w(59, "looks up") - .1, "ui_whoosh_cinematic", -20, "she looks up"), (w(59, "it is her"), "glow", -9, "it is her whale"), (w(59, "it is her") + .25, "whale_call", -15, "the whale"), (w(59, "she climbs"), "ui_whoosh", -17, "she climbs onto its back"), (w(59, "back") + .2, "ui_whoosh_cinematic", -18, "they glide over the town")]


def c6(a):
    m, z, hit, h61 = lambda x, n=1: w(66, x, n), lambda x: w(67, x), w(63, "at four") + .25, w(61, "it helps")
    return [
        breath(a("bed7") + .3, -15), (w(60, "the sun") - .4, "ui_whoosh", -17, "the sun comes in"), (w(60, "sets"), "ui_click_soft", -14, "her clock is set"), (w(60, "clock") + .1, "clock_tick", -20, "it ticks", 1.8), turn(w(60, "the old book") + .1, "the old book", -14), dot(w(60, "bread") - .3, "bread and herbs", -15), (w(60, "nora has") - .3, "ui_whoosh_short", -15, "out of bed"), *[(w(60, "nora has") + .2 + i * .38, "boot", -19, "bare feet") for i in range(3)], (w(60, "whale"), "ui_pop", -13, "her whale"),
        turn(a("grow") + .05, "one open question"), dot(w(61, "why do") + .1, "why do we have to sleep?", -14), *run(h61 + .2, 4, .42, "ui_click_soft", -16, "a mark on the door frame"), (w(61, "the brain") - .1, "glow", -16, "it helps the brain"),
        turn(a("noagree") + .05, "at the table", -15), *[turn(w(61, "do not agree") - .45 + i * .16, "another card", -15 - i % 3) for i in range(6)],
        (a("mars") + .05, "ui_whoosh_cinematic", -15, "to Mars"), (a("mars") + .2, "storm", -28, "thin wind", 12.6), breath(a("mars") + .8, -16), go(w(62, "a day there") - .45, "two clocks", -16), (w(62, "a day there"), "clock_tick", -18, "Earth and Mars", 3.4), num(w(62, "about forty"), "40 minutes longer", -12), (w(62, "a robot car") - .5, "crane_motor", -20, "the robot car", 3.4), (w(62, "lives by"), "engine_pass", -26, "it rolls on", 2.4),
        turn(a("desk") + .05, "California"), tag(a("desk") + .5, "California, 2012"), (a("desk") + .6, "ui_typing", -20, "he works on", 5.6), *[(a("desk") + 1.4 + i * 2.1, "ui_whoosh", -22, "dark and light") for i in range(3)], tag(w(62, "on mars time") - .1, "Mars time"),
        turn(a("breakfast") + .05, "his family"), dot(w(63, "did it with") - .1, "on Mars time", -14), (w(63, "breakfast"), "mug", -13, "breakfast"), (w(63, "breakfast") + .35, "glass_clink", -20, "spoons"), (w(63, "at three") - .5, "clock_tick", -17, "three in the afternoon", 1.6),
        (a("bowling") + .1, "rumble", -13, "the ball rolls", max(.6, hit - a("bowling") - .05)), (hit - .12, "bowling", -9, "the pins fall"), (hit + .5, "crowd_cheer", -24, "all five are happy", 2.2), tag(w(63, "in the morning"), "4 in the morning"),
        night(a("sister") + .1, 2.6, -24), (a("sister") + .3, "glass_clink", -21, "a spoon"), turn(w(64, "but his sister") - .3, "his sister", -14), (w(64, "her clock") - .4, "ui_pop", -14, "her clock"), (w(64, "her clock"), "clock_tick", -17, "it does not want to follow", 3.6), go(w(64, "just like") - .3, "just like Kleitman", -15), dot(w(64, "just like") + .35, "the same clock", -15),
        night(a("maybe") + .1, 8.2, -24), *run(a("maybe") + .15, 4, .18, "paper_slide", -16, "her drawings"), dot(w(65, "maybe one day"), "maybe one day", -14), (w(65, "your dream") - .35, "paper_rustle", -13, "she takes one", .9), ring(w(65, "your dream"), -19), click(w(65, "the light") - .05, "the light goes out"),
        (a("marsnight") + .05, "ui_whoosh_cinematic", -17, "Mars, some night in the future"), (a("marsnight") + .2, "storm", -29, "thin wind", 14), breath(m("a child") + .2, -13), (m("the eyes") - .1, "pens_wild", -22, "the eyes begin to move", 2.4), (m("and outside") - .1, "deep_sea", -17, "a glow over the hills", 6.0), (m("a whale") - .1, "whale_call", -14, "a whale", 4.6), ring(m("swims by"), -11),
        (a("end") + .05, "waves", -15, "our own sea", 108.62 - a("end")), (z("story of") - .3, "ui_whoosh", -13, "the logo opens"), (z("story of") - .25, "glow", -12, "the logo"), (z("interesting"), "ui_click_soft", -12, "Interesting"), (z("twice") - .1, "ui_click_soft", -13, "new stories twice a week"), (z("follow us") - .1, "ui_pop", -12, "the button"), (z("subscribe") - .02, "ui_click_soft", -8, "Subscribe"), (z("subscribe") + 2.2, "whale_call", -20, "far away", 4.8)]


UP = 2.0   # dB, all effects: the first mix lay 2 to 4 dB under the effects of ep-007 v2 (final_v1/check_levels.py)


def sounds(P):
    out = {}
    for ch, f in (("c0", c0), ("c1", c1), ("c2", c2), ("c3", c3), ("c4", c4), ("c5", c5), ("c6", c6)):
        out[ch] = sorted(((max(0.0, round(q[0], 3)), q[1], q[2] + UP, *q[3:]) for q in f(lambda id: next(h["start"] for h in P[ch] if h["id"] == id))), key=lambda q: q[0])
    return out
