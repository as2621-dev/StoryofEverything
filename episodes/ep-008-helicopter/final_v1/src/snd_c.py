"""The sounds of chapter five (Mars) and the end. See snd.py."""
from snd import bed, card, dot, go, num, run, tag, turn, world


def lift1(A, B, W, E):
    T1, T3, T4, T5, br = W("it lifted"), W("it bounced"), W("crashed"), W("its side"), W("pieces") - .06
    return [turn(A + .1, "the chamber", -13), bed(A + .1, "drone_small", -5, "the small helicopter", T1 + .3), bed(T1 - .2, "drone_small", 0, "it lifts off", T4 + .1), go(T1 + .5, "up", -10), *[(W("it wobbled") + .3 + .55 * i, "ui_whoosh_short", -12 - i, "it wobbles") for i in range(3)], (T3 - .02, "thud", -4, "it bounces"), (T4 - .05, "thud", -3, "it crashes"), (T5 - .05, "thud", 0, "on its side"), (T5 - .02, "cable_snap", -7, "on its side"), *run(br, 6, .08, "wood_block", -4, "pieces of its blades fly"), (br + .72, "thud", -6, "it slides down")]


def ground21(A, B, W, E):
    return [turn(A + .1, "Mars", -13), bed(A, "storm", -17, "a thin wind", B + .1), bed(A + .9, "crane_motor", -7, "a robot car comes", W("carried") + .5), go(W("under its belly") - .1, "closer", -14), dot(W("under its belly") + .15, "the helicopter", -10), (W("and now") - .12, "boot", -3, "it stands on the ground"), bed(W("and now"), "crane_motor", -7, "the robot car drives away", W("alone") + .5)]


def flights(A, B, W, E):
    t1, te, t2, tz = W("for five") - .1, E("five flights") + .05, W("it made") + .05, E("seventy two") + .35
    return [turn(A + .1, "far over the land", -13), bed(A, "mars_whirr", -4, "the blades", B), *[(t1 + (i + .9) * (te - t1) / 5, "ui_pop", -9, "a flight") for i in range(5)], tag(W("for five"), "built for 5 flights"), *[(t2 + i * (tz - t2) / 28, "ui_click_soft", -14 - i % 3, "flight after flight") for i in range(1, 28)], num(tz, "72 flights", -7)]


def fast(A, B, W, E):
    s0 = W("five times") - .1
    return [turn(A + .1, "the blades", -13), bed(A, "mars_whirr", 0, "the blades spin", B + .1), go(W("about five") - .1, "beside it: a helicopter here", -11), bed(W("about five") - .1, "rotor_quiet", -9, "a helicopter here (slowed down)", B), *[(s0 + (i + 1) / 2.5, "ui_pop", -9, "one turn on Mars") for i in range(5)], (s0 + 2.06, "stamp", -12, "one turn here")]


C5 = {
    "card5": lambda A, B, W, E: card(W, "mars"),
    "ask5": lambda A, B, W, E: [turn(A + .1, "the page"), tag(W("can it fly"), "the fifth question", -11)],
    "air100": lambda A, B, W, E: [turn(A + .1, "two boxes of air", -12), *run(A + .25, 2, .12, "ui_pop", -13, "a box"), num(W("a hundred"), "100 times thinner", -9), *run(W("a hundred") + .1, 9, .07, "ui_pop", -17, "the dots go"), tag(W("than ours"), "ours", -13)],
    "twice": lambda A, B, W, E: [turn(A + .1, "high over the Earth", -12), bed(A, "storm", -16, "high wind", B), go(W("more than") + .1, "up", -11), num(W("twice") + .1, "more than twice as high", -9), dot(W("any helicopter"), "the highest helicopter", -11), go(W("to find") + .2, "further up", -12), dot(W("air like"), "air like on Mars", -10)],
    "motor": lambda A, B, W, E: [turn(A + .1, "an electric motor", -12), bed(W("an electric") - .2, "drone_small", -7, "an electric motor", B), num(W("does not mind") + .3, "it does not mind", -12), dot(W("but the blades"), "the blades", -11), go(W("push against") + .1, "something to push against", -12)],
    "chamber": lambda A, B, W, E: [turn(A + .1, "a big chamber", -11), bed(A, "fridge_hum", -14, "the hall", W("pumped") + .3), go(W("engineers") - .1, "the engineers", -14), bed(W("a small") - .25, "crane_motor", -6, "down into the chamber", W("into a big") + .4), (W("into a big") + .42, "boot", -3, "it stands"), bed(W("pumped") - .15, "vac_pump", 2, "the pump takes the air out", B + .1), tag(W("as thin") + .35, "as thin as on Mars")],
    "joy": lambda A, B, W, E: [turn(A + .1, "a joystick", -12), (W("joystick") + .05, "key_down", -4, "the joystick"), dot(W("joystick") + .1, "the joystick", -12)],
    "same": lambda A, B, W, E: [turn(A + .1, "two pictures", -12), dot(W("in here"), "in here", -11), dot(W("on mars"), "on Mars", -11), num(W("on mars") + .3, "the same thin air", -13)],
    "lift1": lift1,
    "steer": lambda A, B, W, E: [turn(A + .1, "a note", -12), num(W("could fly") + .3, "it can fly", -11), num(W("steer it") + .25, "but nobody can steer it", -7)],
    "mimi": lambda A, B, W, E: [turn(A + .1, "MiMi Aung", -12), tag(W("mimi aung"), "MiMi Aung", -10), dot(W("solve this"), "the joystick, crossed out", -11)],
    "burma": lambda A, B, W, E: [turn(A + .1, "a map", -12), dot(W("burma"), "Burma", -10), dot(W("malaysia"), "Malaysia", -10), *run(W("math") - .05, 6, .09, "ui_pop", -13, "numbers and signs")],
    "america": lambda A, B, W, E: [turn(A + .1, "over the Pacific", -12), *run(A + .59, int((W("to america") + .5 - A - .59) / .588) + 1, .588, "boot", -14, "she walks"), bed(W("she flew") - .1, "train", -20, "the airplane", B), go(W("she flew") + .4, "across the ocean", -12), dot(W("to america") + .3, "America", -10), tag(W("alone"), "16, alone", -12)],
    "notpossible": lambda A, B, W, E: [turn(A + .1, "what people said", -12), *run(W("a lot of"), 3, .2, "ui_pop", -10, "somebody says"), *run(W("not possible") + .15, 3, .15, "stamp", -12, "not possible"), dot(W("she says"), "she says", -12)],
    "hand": lambda A, B, W, E: [turn(A + .1, "a hand on a joystick", -12), bed(A, "drone_small", -7, "the helicopter", B), *run(W("a hand"), 5, .3, "key_down", -5, "the stick moves"), num(W("not good") + .4, "not good enough", -9)],
    "nohand": lambda A, B, W, E: [turn(A + .1, "Mars", -13), bed(A, "storm", -13, "a thin wind", B + .1), go(W("not even"), "far away", -14), dot(W("a hand"), "no hand", -11)],
    "fifteen": lambda A, B, W, E: [turn(A + .1, "from the Earth to Mars", -13), (W("a radio"), "radio_ping", -7, "a signal"), bed(W("a radio") - .1, "clock_tick", -7, "the clock turns", W("to get there") + .4), num(W("fifteen"), "15 minutes", -9)],
    "toolate": lambda A, B, W, E: [turn(A + .1, "here and there", -12), (W("move the"), "key_down", -3, "the joystick"), (W("joystick here"), "radio_ping", -10, "the signal goes"), go(W("far too") - .4, "on Mars it has tipped over", -11), num(W("far too") + .1, "far too late", -7)],
    "balance": lambda A, B, W, E: [turn(A + .1, "Mars", -13), bed(A, "mars_whirr", 0, "the blades", B + .1), go(W("balance"), "it holds itself", -13), num(W("five hundred"), "500 times a second", -9), *run(W("five hundred") + .1, 26, .06, "ui_click_soft", -15, "push, push, push")],
    "blink": lambda A, B, W, E: [turn(A + .1, "an eye", -12), go(W("blink"), "one blink", -12), *[(W("blink") + .05 + i * (E("of your eye") - W("blink")) / 24, "ui_click_soft", -14 - i % 3, "fifty marks") for i in range(24)], num(W("fifty"), "50 times", -8), dot(W("or more") + .05, "or more", -11)],
    "phonechip": lambda A, B, W, E: [turn(A + .1, "its computer", -12), dot(W("computer"), "a computer", -10), dot(W("in a phone"), "a phone", -10), tag(W("in a phone") + .25, "a phone", -13)],
    "ground21": ground21,
    "speech": lambda A, B, W, E: [turn(A + .1, "a night on Earth", -12), dot(W("written") - .2, "a sheet of paper", -13), bed(W("written") - .1, "quill", -7, "her speech", W("in case") + .3), tag(W("a speech"), "a speech"), num(W("it failed") + .2, "in case it failed", -11)],
    "fast": fast,
    "up39": lambda A, B, W, E: [bed(A, "mars_whirr", 4, "the blades", B + .1), turn(A + .1, "the same place", -14), go(W("it lifted") + .5, "it lifts off", -10), bed(W("it stayed"), "clock_tick", -8, "thirty-nine seconds", E("nine seconds") + .2), num(E("nine seconds") + .02, "39 seconds", -9), (W("it landed") + .55, "boot", -3, "it stands")],
    "waiting": lambda A, B, W, E: [turn(A + .1, "the dark screen", -12), bed(A, "clock_tick", -5, "they wait", B + .1), dot(W("nobody") + .1, "?", -11), num(W("more than"), "more than 3 hours", -9)],
    "firstpic": lambda A, B, W, E: [turn(A + .1, "the screen", -13), *[(W("the first picture") + i * (E("came in") + .35 - W("the first picture")) / 13, "ui_click_soft", -10 - i % 2, "line by line") for i in range(1, 14)], go(W("small shadow") + .1, "closer", -12), dot(W("small shadow") + .2, "a shadow", -9)],
    "inair": lambda A, B, W, E: [turn(A + .1, "Mars", -13), bed(A, "mars_whirr", 1, "the blades", B + .1), (W("the helicopter was") + .6, "ui_whoosh", -9, "from its shadow up to it"), num(W("in the air"), "in the air", -9)],
    "tore": lambda A, B, W, E: [turn(A + .1, "MiMi Aung", -13), (W("tore up") + .05, "paper_tear", 5, "she tears up the speech"), bed(W("tore up") + .1, "crowd_cheer", -3, "everybody cheers", B + .7)],
    "flights": flights,
    "closely": lambda A, B, W, E: [turn(A + .1, "the helicopter", -12), bed(W("two rotors") - .2, "mars_whirr", -4, "its blades", B), dot(W("two rotors"), "one", -10), dot(W("two rotors") + .28, "two", -10), go(W("opposite") + .1, "one this way", -11), go(W("opposite") + .4, "one that way", -11)],
    "batagain": lambda A, B, W, E: [turn(A + .1, "the room in Iowa", -11), bed(A, "toy_whirr", -5, "the bat", B), (W("bumped") + .02, "thud", -9, "it bumps against the ceiling"), (W("bumped") + .02, "wood_block", -10, "the ceiling"), (W("the ceiling") + .02, "wood_block", -12, "and again"), (W("in iowa") + .05, "wood_block", -14, "and again")],
    "cloth": lambda A, B, W, E: [turn(A + .1, "Mars", -12), dot(W("solar panel") + .05, "the solar panel", -10), tag(W("solar panel") + .3, "the solar panel", -13), (W("small piece"), "paper_rustle", -16, "a small piece of cloth"), tag(W("of cloth"), "a small piece of cloth", -10)],
    "wing1903": lambda A, B, W, E: [turn(A + .1, "the airplane of 1903", -12), bed(A, "engine_run", -8, "the airplane", B), (W("comes from") + .4, "ui_whoosh", -11, "the cloth flies to its wing"), dot(W("the airplane") + .22, "there", -11), dot(W("two boys"), "the two boys", -11), num(W("1903"), "1903", -10)],
    "page5": lambda A, B, W, E: [turn(A + .05, "the page"), num(A + .4, "the fifth question is answered", -8)],
}


def roof6(A, B, W, E):
    return [turn(A + .1, "a roof in the evening", -12), bed(A, "crickets", -15, "the evening", B), bed(W("a quiet") - .4, "rotor_quiet", -9, "a quiet helicopter", B + .1), tag(W("a quiet") + .35, "hoped for", -11), dot(W("a battery"), "a battery", -10), (W("from your roof") + .1, "boot", -6, "it lands")]


def planets6(A, B, W, E):
    return [(A + .1, "ui_whoosh_cinematic", -12, "out into space"), bed(A, "deep_sea", -10, "space", B + .1), *run(W("the whole") - .1, 8, .12, "ui_pop", -14, "planet after planet"), dot(W("titan"), "Titan", -9), tag(W("a moon"), "Saturn", -11), (B - .5, "ui_whoosh", -12, "down to Titan")]


def up6(A, B, W, E):
    u1, u2, u3 = W("up"), W("and up"), W("and up", 2)
    return [bed(A, "paper_spin", -11, "the paper screw turns", u3 + 2.2), (u1 + .4, "ui_whoosh", -13, "up"), (u2 + .5, "ui_whoosh", -12, "and up"), (u3 + .6, "ui_whoosh_cinematic", -10, "and up, out of the haze"), (u3 + 1.3, "glow", -10, "Saturn"), bed(B - .7, "waves", -11, "the sea of the banner rises", B + .4)]


def end6(A, B, W, E):
    """the closing card, the same in every film (ep-007)"""
    e, b = A, W("subscribe")
    return [(e, "waves", -9, "the sea sinks", 2.2), (e + .02, "ui_whoosh", -12, "the sea sinks"), (e, "waves", -17, "the sea to the end", round(B - e, 3)), *world(e + .45), (e + .95, "ui_whoosh_short", -13, "the compass"), tag(W("interesting"), "Interesting", -10), dot(W("twice"), "twice a week", -12), *[(b - 1.75 + i * .47, "wing_flap", -14 + i, "the pelican") for i in range(4)], num(b, "the button", -6), tag(b + .75, "the button is pressed", -9), *[(b + .35 + i * .42, "wing_flap", -13 - 2 * i, "the pelican flies home") for i in range(4)], (e + 2.35, "train", -26, "the train", 4.0), (e + 3.6, "rumble", -14, "the rocket", 5.0)]


C6 = {
    "open6": lambda A, B, W, E: [turn(A + .1, "the page", -13), go(W("one thing") + .5, "closer to the drawing", -14), dot(W("still open") + .1, "still open", -9), bed(W("he wanted"), "ship_creak", -8, "the men who push", E("themselves")), go(W("to lift") + .2, "up", -12)],
    "atlas6": lambda A, B, W, E: [turn(A + .1, "a field in Canada", -12), dot(W("a man"), "a man", -12), *run(W("four giant") + .35, 4, .16, "ui_pop", -10, "a rotor"), bed(W("four giant"), "rotor_giant", -9, "four giant rotors", B + .1), go(W("half a") + .2, "from one end to the other", -13), num(W("half a") + .4, "half a football field", -10)],
    "pedal6": lambda A, B, W, E: [bed(A, "bike_chain", -9, "he pedals", B), bed(A, "rotor_giant", -6, "the giant blades", B + .1), go(W("he went up") + .3, "up", -10), num(W("eleven"), "11 feet", -9), dot(W("his legs"), "only his legs", -11)],
    "slowbig": lambda A, B, W, E: [turn(A + .1, "two rotors", -12), bed(A, "drone_small", -10, "small and fast", W("big blades") + .1), *run(A + .4, 5, .09, "ui_pop", -14, "five batteries"), bed(W("big blades") - .1, "rotor_giant", -5, "big and slow", B), dot(W("very little"), "one battery", -10), num(W("power") + .15, "very little power", -12)],
    "roof6": roof6,
    "taxis6": lambda A, B, W, E: [turn(A + .1, "over the water", -13), bed(A, "drone_small", -9, "a flying taxi", B + .1), bed(A, "waves", -16, "the water", B), tag(W("being tested"), "being tested", -10)],
    "notyet6": lambda A, B, W, E: [turn(A + .1, "the roof", -12), bed(A, "crickets", -14, "the evening", B), bed(A, "drone_small", -13, "a taxi far away", B), num(W("yet"), "not yet", -8)],
    "top6": lambda A, B, W, E: [turn(A + .1, "the top of Everest", -13), bed(A, "storm", -12, "the wind", B + .1), bed(A, "rotor_quiet", -7, "a helicopter with giant blades", B + .1), tag(W("maybe one"), "maybe one day", -11), (W("everest") + .1, "boot", -5, "it lands")],
    "mask6": lambda A, B, W, E: [turn(A + .1, "somebody with a mask", -12), bed(A, "storm", -14, "the wind", B), dot(W("a mask") + .1, "a mask", -9), (W("a mask") + .45, "hiss", -13, "a breath")],
    "planets6": planets6,
    "thick6": lambda A, B, W, E: [turn(A + .1, "two boxes of air", -12), *run(A + .15, 2, .12, "ui_pop", -13, "a box"), num(W("four times"), "four times thicker", -9), *run(W("four times") + .1, 10, .07, "ui_pop", -16, "more and more air")],
    "weigh6": lambda A, B, W, E: [turn(A + .1, "a scale", -12), *run(W("you weigh"), 5, .06, "ui_click_soft", -13, "the scale"), num(W("seventy") + .05, "70 pounds", -9), dot(W("only ten"), "10 pounds", -9), (W("only ten") + .3, "ui_whoosh", -9, "a jump on Titan")],
    "dfly6": lambda A, B, W, E: [turn(A + .1, "Titan", -13), bed(A, "storm", -14, "the air of Titan", B + .1), bed(A, "rotor_quiet", -7, "a helicopter with eight rotors", W("on titan") + 1.2), tag(W("in 2034"), "2034", -11), dot(W("as big") + .05, "a small car", -11), go(W("small car") + .1, "as long as a small car", -13), tag(W("supposed"), "planned", -11), (W("on titan") + .25, "boot", 0, "it lands")],
    "didhe6": lambda A, B, W, E: [turn(A + .1, "Leonardo's table", -12), go(W("ever tried"), "up?", -15), dot(W("ever tried") + .05, "?", -10), bed(W("paper screw") - .1, "paper_spin", -14, "it stands there", B)],
    "child6": lambda A, B, W, E: [turn(A + .1, "Titan", -13), bed(A, "storm", -17, "the air of Titan", B), tag(W("maybe one"), "maybe one day", -11), dot(W("a child") + .1, "a round piece of paper", -11), (W("makes one") - .1, "paper_rustle", -14, "pulled up into a screw")],
    "glove6": lambda A, B, W, E: [(W("thin steel") + .1, "glass_clink", -14, "the thin wire goes in"), dot(W("in the middle") + .15, "in the middle", -14), (W("twists") + .1, "paper_rustle", -17, "twist"), (W("twists") + .78, "paper_rustle", -17, "twist"), bed(W("lets go"), "paper_spin", -8, "the paper turns and rises", B + .1)],
    "up6": up6,
    "end6": end6,
}
