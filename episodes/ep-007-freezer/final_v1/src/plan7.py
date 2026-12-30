"""The scenes of ep-007 cut v1, part by part: where each one starts, by the words that are said. See lib7.py."""
from lib7 import LENG, N, w, we
P, SFX = {}, {}
P["c0"] = [
    N("orbit", 0),                                    # the night side of the Earth, China's space station
    N("box", w(0, "there is") - .35),                 # as big as a fridge; November 2026; in through the window
    N("colder", w(0, "colder than pluto") - .4),      # the scale: Pluto, empty space, the cloud below both
    N("onlycloud", w(1, "only the") - .4),            # only the cloud is cold
    N("lowest", w(1, "but as far") - .15, src="colder"),   # nothing colder has ever been measured
    N("people", w(1, "and people") - .35),
    N("pond0", w(2, "two hundred") - .5),             # two hundred years ago
    N("split", w(2, "so how did") - .4),              # from that to this
    N("atoms", w(3, "everything around") - .5),       # tiny bits
    N("jet", w(3, "in the air") - .35),               # a thousand miles an hour
    N("slow", w(3, "the slower") - .4),               # slower is colder; absolute zero
    N("dig", w(4, "from melting") - .5),              # 492 degrees, one step for each
    N("roadmap", w(5, "the story") - .4),
]
P["c1"] = [
    N("card1", 0),
    N("boston", w(7, "in the winter") - .7),          # winter 1806: the pond near Boston, the men with axes and saws
    N("thick", w(7, "the ice had") - .4),             # more than a foot thick
    N("cut", w(8, "the men cut") - .4),               # rough blocks
    N("weigh", w(8, "a hundred") - .5),               # 130 tons, 20 elephants
    N("plan", w(9, "tudor was") - .45),               # 22 years old; the Caribbean
    N("boy", w(9, "his family") - .4),                # the ice house; ice cream in summer
    N("captains", w(10, "but nobody") - .4),
    N("ownship", w(10, "so he bought") - .35),
    N("nojoke", w(10, "a boston") - .3),
    N("sail", w(11, "the ship") - .45),               # three weeks to Martinique
    N("hatch", w(11, "was there") - .4),              # the closed hatch; then it opens
    N("cafe", w(13, "the owner") - .5),
    N("churn", w(13, "the next morning") - .5),
    N("cafenight", w(13, "that first") - .45),        # three hundred dollars
    N("takehome", w(14, "other people") - .4),
    N("wool", w(14, "tudor told") - .4),
    N("plate", w(14, "but ice was") - .4),
    N("tub", w(14, "another put") - .4),
    N("noicehouse", w(15, "and the island") - .4),
    N("poorer", w(15, "the rest") - .5),
    N("icehouse", w(16, "tudor kept") - .5),          # double walls, sawdust
    N("cutter", w(16, "years later") - .35),
    N("square", w(16, "it made") - .35),
    N("oneblock", w(17, "packed together") - .4),
    N("cube", w(17, "one big ice cube") - .45),
    N("india", w(18, "packed like") - .45),           # 1833
    N("halffull", w(18, "after four") - .35),
    N("colddrinks", w(19, "now people") - .45),
    N("waitwinter", w(20, "but tudor") - .4),
    N("topstep", w(20, "he could keep") - .4),
]
P["c2"] = [
    N("card2", 0),
    N("australia", w(22, "in the middle") - .5),      # ice from Boston, more than four months away
    N("printer", w(22, "the story goes") - .4),       # James Harrison
    N("letters", w(22, "was cleaning") - .35),        # the metal letters turn cold; trick one
    N("pool", w(23, "you know") - .4),
    N("drop", w(23, "the fastest") - .4),             # slow means cold
    N("gone", w(24, "but once") - .4),
    N("loop", w(24, "so harrison") - .2),
    N("firstice", w(24, "by 1854") - .4),
    N("kitchen", w(25, "the fridge") - .45),
    N("meat", w(26, "with a cooling") - .5),
    N("globe", w(26, "in 1882") - .4),
    N("day98", w(26, "after ninety") - .4),
    N("lettuce", w(27, "on land") - .35),
    N("jones", w(27, "then in 1937") - .4),
    N("parts", w(27, "he had taught") - .35),
    N("salad", w(28, "now fresh") - .35),
    N("reefer", w(28, "whole ships") - .4),
    N("kiwi", w(28, "and bring") - .35),
    N("rush", w(29, "the fridge") - .45),
    N("bloodbank", w(29, "in 1937") - .4),
    N("vaccine", w(30, "vaccines") - .45),
    N("coldbox", w(30, "so they travel") - .35),
    N("lives", w(30, "in fifty") - .3),
    N("step32", w(31, "a freezer") - .5),             # 0 °F, 460 steps left
]
P["c3"] = [
    N("card3", 0),
    N("breath", w(33, "because") - .5),               # a mix of gases, one fifth is oxygen
    N("steel", w(33, "pure oxygen") - .4),
    N("ovens", w(33, "but in") - .4),                 # oxygen baked out of a powder
    N("linde", w(34, "carl linde") - .45),
    N("factories", w(34, "hundreds") - .5),
    N("plan", w(34, "now he") - .4),                  # liquid first, then one gas after another
    N("need300", w(35, "but for") - .4),
    N("chain", w(35, "others had") - .4),
    N("itself", w(35, "so linde") - .4),
    N("tire", w(36, "he used") - .4),                 # trick two
    N("colder18", w(36, "so linde") - .4),
    N("exchanger", w(37, "so he") - .4),              # the heat exchanger
    N("day1", w(38, "in may") - .5),
    N("day3", w(38, "but on") - .4),                  # liquid air in a tin bucket
    N("apart", w(39, "but linde") - .5),              # nitrogen, argon, oxygen
    N("cheaper", w(40, "oxygen made") - .4),
    N("hospital", w(41, "today") - .4),
    N("rocketo", w(41, "and it") - .4),
    N("chips", w(41, "the nitrogen") - .4),
    N("icedots", w(41, "and as") - .35),
    N("window", w(41, "the argon") - .4),
    N("n139", w(42, "from liquid") - .5),
    N("relay", w(42, "to get") - .4),                 # air, hydrogen, helium
    N("leiden", w(43, "in 1908") - .45),
    N("eight", w(44, "that leaves") - .45),
    N("wire", w(44, "in some") - .4),
    N("magnet", w(44, "with wires") - .4),
    N("scanner", w(44, "they help") - .4),
    N("maglev", w(44, "and in japan") - .35),
    N("frozen", w(45, "but helium") - .45),
    N("finger", w(45, "pushed") - .4),                # nothing may touch the atoms
]
P["c4"] = [
    N("card4", 0),
    N("sun", w(47, "light makes") - .45),             # light makes things warm
    N("jersey", w(47, "but around") - .4),            # the map: New Jersey, about 1985
    N("belllabs", w(47, "at bell labs") - .4),
    N("push", w(48, "light also") - .45),             # one atom, one tiny push
    N("six", w(48, "so they") - .4),                  # six beams from all sides; trick three
    N("hail", w(49, "carl wieman") - .4),
    N("fountain", w(50, "so what") - .45),            # clocks that toss up a ball of atoms
    N("tunnel", w(50, "and slow") - .4),              # less ground, less pull
    N("stuck", w(51, "but each") - .4),
    N("cocoa", w(52, "so scientists") - .45),         # back to trick one
    N("colorado", w(53, "one morning") - .4),
    N("march", w(53, "about two") - .4),              # in step, one big atom
    N("bose", w(53, "after the") - .35),
    N("loose", w(54, "everything") - .35),            # the atoms that did not join in
    N("snail", w(54, "moved only") - .4),
    N("pebble", w(55, "atoms this") - .45),
    N("falls", w(55, "but on earth") - .4),           # gone in less time than a blink
    N("hand", w(55, "so how") - .45),
]
P["c5"] = [
    N("card5", 0),
    N("youfall", w(57, "you don't") - .45),           # you don't: you fall with it
    N("tower", w(57, "at some") - .4),
    N("float", w(57, "you and") - .45),               # you and your seat; trick four
    N("bremen", w(58, "in bremen") - .4),
    N("capsule", w(58, "they packed") - .4),
    N("drop", w(58, "and let") - .3),                 # almost five seconds
    N("short", w(59, "but five") - .35),
    N("rocket", w(59, "so in") - .4),                 # 2017, Sweden
    N("arc", w(59, "up into") - .3),                  # six minutes
    N("best", w(60, "the best") - .4),                # a space station falls all the time
    N("ring", w(60, "it also") - .4),
    N("inside", w(60, "and everything") - .35),
    N("nasa", w(60, "in 2018") - .35),
    N("china", w(60, "in 2022") - .4),
    N("again", w(60, "the box") - .35),
    N("tricks", w(61, "in that") - .4),               # all four together
    N("thermo", w(62, "how cold") - .45),
    N("seven", w(62, "so they") - .2),
    N("fall800", w(62, "on earth") - .3),
    N("slower", w(62, "the slower") - .4),
    N("notone", w(63, "how many") - .4),
    N("gap", w(64, "on a real") - .5),                # less than the width of one atom
    N("never", w(64, "nobody can") - .3),             # no limit to how close
]
P["c6"] = [
    N("longer", 0),
    N("water", w(66, "nasa") - .45),                  # being built
    N("shaft", w(66, "and near") - .3),               # being built: 330 feet
    N("dark", w(66, "to look") - .35),
    N("floors", w(67, "and if") - .4),                # nobody knew on the floors above, either
    N("summer", w(68, "so on") - .4),                 # step 32 again, and down to the small blue light
    N("end", w(69, "this is") - .42, wipe=0),         # the closing card; the light opens into the logo
]

# ---------------------------------------------------------------- the sounds: (time in the part, sound, dB, what it is[, length]); each one on the word its picture moves on
at = lambda ch, id: next(h["start"] for h in P[ch] if h["id"] == id)
tag = lambda t, note, g=-12: (t, "ui_click_soft", g, note)
dot = lambda t, note, g=-9: (t, "ui_pop", g, note)
num = lambda t, note, g=-8: (t, "stamp", g, note)
turn = lambda t, note, g=-10: (t, "paper_slide", g, note)
go = lambda t, note, g=-12: (t, "ui_whoosh_short", g, note)
card = lambda p, name: [turn(.32, "chapter card", -8), tag(w(p, "chapter"), "chapter"), num(w(p, name), name, -10)]
run = lambda t, n, step, name, g, note: [(t + i * step, name, g - (i % 3), note) for i in range(n)]
walk = lambda t, g, note, sec, k=3.4: [(t + i * k, "march", g, note, min(k + .5, sec - i * k)) for i in range(int((sec - .6) // k) + 1)]   # one recording has a loud stone 4 s in: never longer than 3.9 s

SFX["c0"] = [
    (.05, "ui_whoosh_cinematic", -12, "over the night side of the earth"), (.05, "fridge_hum", -17, "the station", 3.3), tag(.4, "the station's name"),
    turn(at("c0", "box") + .05, "inside the station"), (at("c0", "box") + .1, "fridge_hum", -11, "the cabinet hums", 11.4),
    go(w(0, "the size of") - .15, "a big fridge beside it"), tag(w(0, "the size of") + .5, "the same height"), go(w(0, "in november") - .3, "the fridge leaves", -14), tag(w(0, "in november"), "November 2026"),
    (w(0, "what they") + .3, "ui_whoosh_cinematic", -13, "in through its window"), (w(0, "a tiny cloud"), "glass_clink", -13, "the tiny cloud"),
    go(at("c0", "colder") + .05, "the scale"), dot(w(0, "pluto"), "Pluto"), dot(w(0, "the empty space"), "empty space"), (at("c0", "colder") + 3.4, "glass_clink", -17, "the cloud, below both"),
    turn(at("c0", "onlycloud") + .05, "back to the cabinet", -11), (at("c0", "onlycloud") + .1, "fridge_hum", -12, "the cabinet hums", 3.7), tag(w(1, "the cloud was"), "cold"), dot(w(1, "not the cabinet"), "not cold"), *run(w(1, "not the cabinet") + .12, 5, .13, "ui_pop", -19, "warm air round it"),
    go(at("c0", "lowest") + .05, "the scale again", -13), (w(1, "nothing colder"), "glass_clink", -12, "nothing lower"), num(w(1, "nothing colder") + .5, "the coldest ever measured", -10),
    turn(at("c0", "people") + .05, "the people who made it"),
    (at("c0", "pond0") + .05, "ui_whoosh", -11, "two hundred years back"), tag(w(2, "two hundred") - .1, "200 years ago"), (at("c0", "pond0") + .1, "storm", -14, "winter wind", 6.6), (w(2, "if you wanted") - .3, "ice_saw", -11, "a saw in the ice", 1.7), (w(2, "you bought") + .1, "splash", -13, "the block comes up"), (w(2, "a block of ice") + .5, "hoofs", -10, "the horse"),
    turn(at("c0", "split") + .05, "from that to this"), (w(2, "from that") + .1, "ice_crack", -11, "that"), (w(2, "to this") + .1, "fridge_door", -9, "this"), dot(w(2, "and what is") + .05, "what is it good for?", -11),
    turn(at("c0", "atoms") + .05, "a kitchen"), *run(w(3, "tiny bits") - .3, 9, .09, "ui_pop", -16, "tiny bits"), num(w(3, "called atoms"), "atoms", -10), *run(w(3, "they never stop") - .1, 8, .11, "ui_click_soft", -15, "they never stop"),
    (at("c0", "jet") + .1, "ui_whoosh_cinematic", -11, "a passenger jet"), (at("c0", "jet") + .1, "rumble", -16, "the jet", 4.6), num(w(3, "a thousand"), "1,000 miles an hour"), (w(3, "faster than") + .7, "ui_whoosh", -9, "the atom goes past the jet"),
    turn(at("c0", "slow") + .05, "a box of atoms"), *run(at("c0", "slow") + .4, 5, .17, "ui_pop", -17, "fast atoms"), go(w(3, "the slower"), "slower"), go(w(3, "the colder"), "colder", -13), (w(3, "at almost"), "ice_crack", -13, "colder and colder"), tag(w(3, "sixty degrees") + .3, "minus 459.67"), (w(3, "they could not") + .1, "deep_sea", -12, "almost still", 6.0), num(w(3, "that is called") + .1, "absolute zero"),
    turn(at("c0", "dig") + .05, "melting ice"), (w(4, "from melting") + .3, "drip", -10, "melting ice"), (w(4, "from melting") + .9, "drip", -12, "melting ice"), (w(4, "down to there") - .3, "rumble", -8, "the ground opens", 3.2), (w(4, "down to there") + .1, "ui_whoosh_cinematic", -11, "all the way down"), tag(w(4, "down to there") + 1.05, "absolute zero"), num(w(4, "four hundred"), "492 degrees", -6),
    (w(4, "build a staircase") - .2, "ui_whoosh", -12, "back to the top"), *run(w(4, "build a staircase") + .8, 11, .13, "key_down", -9, "a step"), tag(w(4, "one step") + .35, "492 steps"), (w(4, "and walk down") - .5, "march", -11, "the child comes", 1.2),
    *run(at("c0", "roadmap") + .12, 5, .09, "paper_slide", -14, "five covers"), tag(w(5, "five"), "Five chapters"), (w(5, "the ice"), "ice_crack", -10, "chapter one, the ice"), (w(5, "the fridge") + .1, "fridge_door", -9, "chapter two, the fridge"), (w(5, "the air") + .1, "hiss", -11, "chapter three, the air"),
    (w(5, "the light") + .05, "glass_clink", -11, "chapter four, the light"), (w(5, "and space") + .3, "ui_whoosh_cinematic", -11, "chapter five, space"),
]
SFX["c1"] = [
    *card(6, "the ice"),
    (at("c1", "boston") + .05, "ui_whoosh", -12, "to Boston"), (at("c1", "boston") + .1, "storm", -14, "winter wind", 7.5), tag(w(7, "in the winter"), "the winter of 1806"), tag(w(7, "frederic") + .1, "Frederic Tudor"), (w(7, "sent men"), "march", -11, "the men walk onto the ice", 3.0),
    turn(at("c1", "thick") + .05, "the ice from the side"), go(w(7, "more than a") - .1, "from top to bottom", -14), num(w(7, "more than a") + .15, "more than a foot"), (w(7, "strong enough"), "thud", -12, "it holds the men"), (w(7, "horses") - .4, "hoofs", -9, "and the horse"),
    (at("c1", "cut") + .05, "ice_saw", -9, "the men cut", 1.7), *run(w(8, "rough blocks") - .3, 3, .22, "thud", -11, "a rough block"), (w(8, "rough blocks") + .1, "ice_crack", -15, "rough blocks"), (w(8, "horses pulled") - .2, "hoofs", -8, "the horse pulls them"),
    turn(at("c1", "weigh") + .05, "the scales"), (w(8, "a hundred"), "thud", -10, "a heavy pile of ice"), num(w(8, "a hundred") + .35, "130 tons"), *run(w(8, "as heavy as") + .15, 7, .2, "thud", -13, "elephants land"), tag(w(8, "twenty") + .1, "20 elephants"),
    turn(at("c1", "plan") + .05, "the map"), tag(w(9, "twenty two"), "22 years old"), go(w(9, "sell the ice") - .05, "to the south"), dot(w(9, "the caribbean"), "the Caribbean"), dot(w(9, "where it is"), "hot all year", -12),
    turn(at("c1", "boy") + .05, "the family's garden"), (w(9, "an ice house") - .2, "thud", -11, "the ice house"), dot(w(9, "so as a boy") - .05, "the boy", -11), (w(9, "ice cream"), "glass_clink", -12, "ice cream in summer"),
    turn(at("c1", "captains") + .05, "at the harbor", -11), (at("c1", "captains") + .1, "waves", -16, "the harbor", 2.5), dot(at("c1", "captains") + .45, "ice?", -12), tag(w(10, "nobody") + .1, "no", -9), tag(w(10, "nobody") + .5, "no", -9),
    (at("c1", "ownship") + .05, "ship_creak", -11, "his own ship"), (at("c1", "ownship") + .1, "waves", -14, "the harbor", 1.9), num(w(10, "so he bought") + .05, "his own ship", -10),
    turn(at("c1", "nojoke") + .05, "the newspaper", -8), *run(w(10, "two words") - .2, 5, .12, "ui_click_soft", -14, "the story starts"), num(w(10, "no joke"), "No joke.", -6),
    turn(at("c1", "sail") + .05, "the map"), (w(11, "sailed south") - .2, "waves", -13, "three weeks at sea", 3.4), tag(w(11, "three weeks"), "3 weeks"), dot(w(11, "martinique"), "Martinique"),
    (at("c1", "hatch") + .05, "waves", -17, "the ship", 8.4), (at("c1", "hatch") + .3, "ship_creak", -11, "the closed hatch"), (w(12, "there was") - .1, "thud", -7, "the hatch opens"), (w(12, "there was") + .15, "ship_creak", -12, "the hatch opens"), (w(12, "had melted") - .2, "drip", -9, "part of it melted"), (w(12, "had melted") + .35, "drip", -11, "part of it melted"), (w(12, "plenty"), "glass_clink", -10, "plenty is left"),
    turn(at("c1", "cafe") + .05, "the garden café"), tag(at("c1", "cafe") + .5, "Martinique"), dot(w(13, "told tudor") + .1, "ice cream?", -11), tag(w(13, "nobody could") + .3, "impossible", -8),
    turn(at("c1", "churn") + .05, "the next morning"), (at("c1", "churn") + .3, "grater", -13, "he turns the pot in the ice", 3.6), tag(w(13, "tudor came") - .1, "how he made it"), go(w(13, "probably") - .4, "a glass bowl", -14), (w(13, "the first ice cream"), "glass_clink", -9, "the first ice cream"),
    (at("c1", "cafenight") + .05, "crowd_cheer", -18, "a full café", 4.4), (at("c1", "cafenight") + .5, "glass_clink", -15, "a full café"), (at("c1", "cafenight") + 1.2, "glass_clink", -17, "a full café"), (w(13, "three hundred"), "coins", -8, "three hundred dollars"), num(w(13, "three hundred") + .1, "$300", -10),
    turn(at("c1", "takehome") + .05, "they take ice home", -11), (at("c1", "takehome") + .2, "march", -14, "they walk", 2.4), *run(at("c1", "takehome") + .6, 3, .6, "drip", -13, "it drips"),
    (w(14, "wrap it") - .1, "paper_rustle", -8, "the wool"), tag(w(14, "in wool"), "wool"), go(w(14, "keep the warmth") - .2, "the warmth stays out"),
    turn(at("c1", "plate") + .05, "a plate in the sun", -11), (at("c1", "plate") + .6, "glass_clink", -15, "a plate"), dot(w(14, "midday sun"), "the midday sun", -12), *[(w(14, "midday sun") + .5 + i * .62, "drip", -14 - i % 2, "it melts") for i in range(4)], go(w(14, "complained") - .4, "he complains"),
    (w(14, "in a tub"), "splash", -9, "into the water"), (w(14, "but ice melts") - .2, "thud", -13, "the other block"), *run(w(14, "but ice melts") + .15, 2, .3, "ui_click_soft", -14, "their names"), dot(w(14, "in water"), "in water", -11), dot(w(14, "in air"), "in air", -12), (w(14, "in air") - .5, "drip", -13, "it hardly melts"),
    turn(at("c1", "noicehouse") + .05, "the island"), dot(at("c1", "noicehouse") + .35, "an ice house", -14), tag(w(15, "no ice house"), "there is none", -8), tag(w(15, "no ice house") + .3, "there is none", -8),
    (at("c1", "poorer") + .05, "waves", -15, "on the ship", 7.2), *[(w(15, "the rest") + .1 + i * .5, "drip", -10 - i % 3, "the rest melts") for i in range(6)], (w(15, "and he went") - .1, "ship_creak", -12, "he goes home"), num(w(15, "thousands"), "thousands of dollars", -9),
    turn(at("c1", "icehouse") + .05, "he keeps trying"), (w(16, "double walls"), "thud", -10, "double walls"), (w(16, "double walls") + .25, "thud", -11, "double walls"), (w(16, "in sawdust") - .5, "paper_rustle", -9, "sawdust"), (w(16, "in sawdust") + .4, "paper_rustle", -11, "sawdust"),
    (at("c1", "cutter") + .05, "storm", -17, "the winter pond", 3.6), (w(16, "years later"), "hoofs", -8, "the horse pulls"), (w(16, "years later") + .4, "ice_saw", -11, "the cutter", 2.4),
    turn(at("c1", "square") + .05, "rough or square", -11), *run(w(16, "square blocks") - .2, 6, .1, "thud", -14, "a square block"), tag(w(16, "square blocks") + .1, "square"), tag(w(16, "rough ones"), "rough"), go(w(16, "they fit") - .1, "they move together"), (w(16, "without gaps") + .2, "thud", -9, "no gaps"),
    go(at("c1", "oneblock") + .05, "closer together", -13), (w(17, "one big block"), "thud", -8, "one big block"), go(w(17, "the warmth") - .15, "the warmth comes"), tag(w(17, "from the outside"), "only from the outside"), (w(17, "from the outside") + .5, "drip", -13, "it drips on the outside"),
    turn(at("c1", "cube") + .05, "two glasses", -11), (w(17, "one big ice cube"), "glass_clink", -9, "one big ice cube"), *run(w(17, "one big ice cube") + .6, 3, .17, "glass_clink", -15, "crushed ice"), tag(w(17, "crushed ice"), "crushed ice"),
    turn(at("c1", "india") + .05, "the map"), dot(w(18, "much farther") - .05, "farther", -13), tag(w(18, "in 1833"), "1833"), (w(18, "in 1833") + .1, "waves", -13, "four months at sea", 3.8), dot(w(18, "all the way") - .05, "India"),
    (at("c1", "halffull") + .05, "ship_creak", -10, "the hatch opens"), tag(w(18, "four months"), "after 4 months"), num(w(18, "more than half") + .1, "more than half"), (w(18, "more than half") + .7, "drip", -13, "it drips"),
    turn(at("c1", "colddrinks") + .05, "cold drinks"), (at("c1", "colddrinks") + .4, "glass_clink", -10, "a cold drink"), (w(19, "cold drinks"), "glass_clink", -11, "a cold drink"), (w(19, "an icebox"), "fridge_door", -10, "an icebox"),
    turn(at("c1", "waitwinter") + .05, "summer"), *[(w(20, "in the end") - .3 + i * .42, "drip", -13 - i % 3, "the ice melts") for i in range(5)],
    (at("c1", "topstep") + .05, "ui_whoosh", -12, "back to the stairs"), tag(at("c1", "topstep") + .5, "492"), dot(w(20, "we are still"), "the top step", -10), (w(20, "can you make") - .2, "deep_sea", -16, "it is dark down there", 5.0),
]
SFX["c2"] = [
    *card(21, "the fridge"),
    (at("c2", "australia") + .05, "ui_whoosh", -12, "to the other side of the map"), dot(w(22, "australia"), "Australia"), tag(w(22, "from boston") + .3, "Boston"), (w(22, "from boston") + .2, "waves", -13, "a long way by ship", 4.2), num(w(22, "more than four") + .35, "more than 4 months", -10),
    turn(at("c2", "printer") + .05, "a newspaper office"), tag(w(22, "james harrison"), "James Harrison"), *run(w(22, "a newspaper") - .1, 4, .14, "paper_slide", -15, "a page"), (w(22, "a newspaper") + .5, "key_down", -8, "the press"),
    turn(at("c2", "letters") + .05, "the metal letters", -12), (w(22, "cleaning") + .1, "paper_rustle", -10, "he wipes them"), (w(22, "cleaning") + 1.1, "paper_rustle", -12, "he wipes them"), (w(22, "dries very") + .1, "boil", -16, "the liquid flies off", 1.9), (w(22, "icy cold"), "ice_crack", -8, "icy cold"), num(w(23, "trick one"), "trick one", -6),
    (at("c2", "pool") + .05, "waves", -17, "the pool", 6.9), (w(23, "you climb") + .1, "splash", -9, "out of the pool"), (w(23, "the wind") - .1, "storm", -9, "the wind blows", 3.6), *run(w(23, "you shiver") - .1, 9, .08, "ui_click_soft", -15, "shivering"), dot(w(23, "a hot day"), "the hot sun", -12),
    turn(at("c2", "drop") + .05, "the bits of the water", -11), tag(w(23, "fastest bits"), "the fast ones"), *run(w(23, "fly off") - .15, 8, .09, "ui_pop", -14, "a fast one flies off"), go(w(23, "the slow ones") - .1, "the slow ones stay", -13), num(w(23, "slow means") + .15, "slow is cold", -10), (w(23, "slow means") + .5, "ice_crack", -12, "the skin turns cold"),
    turn(at("c2", "gone") + .05, "a dish of the liquid", -11), (w(24, "the liquid") - .3, "boil", -13, "it dries away", 2.0), dot(w(24, "it is gone") + .1, "gone"),
    (at("c2", "loop") + .3, "ui_whoosh", -13, "a loop of pipe"), (w(24, "a loop"), "chain", -15, "a loop of pipe"), (w(24, "inside a box") + .35, "thud", -9, "the box"), (w(24, "the liquid dries") + .2, "boil", -13, "it dries", 2.6), dot(w(24, "into a gas") + .25, "a gas", -12), go(w(24, "takes the warmth") - .2, "it takes the warmth"), tag(w(24, "outside") + .1, "outside"),
    (w(24, "a pump"), "thud", -7, "the pump"), (w(24, "a pump") + .1, "fridge_hum", -11, "the pump runs", at("c2", "kitchen") - w(24, "a pump") - .1), (w(24, "a pump") + .8, "hiss", -13, "it squeezes the gas"), (w(24, "back into") + .55, "drip", -10, "a liquid again"), go(w(24, "the warmth comes") - .1, "the warmth comes out"),
    num(w(24, "by 1854") + .35, "1854", -10), *[(w(24, "making ice") + .55 + i * .95, "thud", -10, "a block of ice") for i in range(3)], (w(24, "making ice") + .6, "glass_clink", -13, "ice"), dot(w(24, "without any"), "summer", -12),
    turn(at("c2", "kitchen") + .05, "the kitchen"), (at("c2", "kitchen") + .1, "fridge_hum", -13, "the fridge", 9.9), tag(w(25, "make cold") + .1, "it does not make cold", -9), go(w(25, "carries the") - .1, "it carries the warmth"), go(w(25, "out") - .5, "out at the back", -13), dot(w(25, "its back"), "the warm back", -12),
    turn(at("c2", "meat") + .05, "at sea", -12), (at("c2", "meat") + .1, "waves", -13, "at sea", 4.4), (w(26, "a cooling"), "thud", -10, "the cooling machine"), go(w(26, "on board") - .1, "cold air", -14),
    (at("c2", "globe") + .05, "ui_whoosh", -12, "the globe"), tag(w(26, "in 1882"), "1882"), dot(w(26, "new zealand"), "New Zealand"), (w(26, "new zealand") + .25, "waves", -13, "round the world", 3.6), dot(w(26, "london") + .35, "London"),
    turn(at("c2", "day98") + .05, "the calendar"), *run(at("c2", "day98") + .6, 9, (w(26, "ninety eight") + .3 - at("c2", "day98") - .6) / 9, "ui_click_soft", -14, "days go by"), num(w(26, "ninety eight") + .35, "98 days", -10), (w(26, "the meat") + .08, "thud", -4, "as hard as a stone"), tag(w(26, "still frozen") - .12, "still frozen"),
    (at("c2", "lettuce") + .05, "train", -10, "a train full of lettuce", 9.9), dot(w(27, "iceberg"), "iceberg lettuce", -13), *[(w(27, k) + d + .35, "ice_crack", -9, "new ice") for k, d in (("had to stop", -.2), ("again and again", .8))], (w(27, "again and again") + 1.7, "ice_crack", -11, "new ice"),
    turn(at("c2", "jones") + .05, "1937"), tag(w(27, "in 1937"), "1937"), tag(w(27, "frederick"), "Frederick Jones"), dot(w(27, "an idea"), "an idea", -7), (w(27, "a small cooling") + .5, "thud", -10, "a small machine"), go(w(27, "for trucks") - .1, "cold air for the truck"),
    turn(at("c2", "parts") + .05, "his workbench", -12), *[(w(27, "taught himself") - .5 + i * .09, "key_down", -8 - i % 3, "a part") for i in range(6)], (w(27, "built his") + .2, "chain", -10, "the parts come together"), (w(27, "built his") + .6, "thud", -8, "the first one"), num(w(27, "from junk") - .12, "partly from junk", -10),
    turn(at("c2", "salad") + .05, "a table", -11), (at("c2", "salad") + .35, "glass_clink", -12, "a salad"), *[(w(28, "all year") - .55 + i * .43, "paper_slide", -13, k) for i, k in enumerate(("spring", "summer", "fall", "winter"))],
    (at("c2", "reefer") + .05, "waves", -13, "a cold ship", 1.9), (w(28, "cold inside"), "fridge_door", -10, "cold inside"),
    dot(w(28, "kiwi fruit"), "kiwi fruit"), dot(w(28, "new zealand"), "New Zealand", -11), go(w(28, "new zealand") + .5, "across the sea", -13), dot(w(28, "to europe") + .15, "Europe"), dot(w(28, "america"), "America"),
    turn(at("c2", "rush") + .05, "the hospital"), tag(w(29, "changed medicine") + .05, "medicine"), dot(w(29, "a patient") + .25, "a patient needs blood", -11), (w(29, "somebody had") - .7, "march", -7, "somebody runs", w(29, "hospital") + 1.1 - w(29, "somebody had")), dot(w(29, "give it") + .35, "right away"),
    turn(at("c2", "bloodbank") + .05, "a big fridge"), (at("c2", "bloodbank") + .1, "fridge_hum", -14, "the fridge", 8.2), tag(w(29, "in 1937"), "1937"), tag(w(29, "chicago"), "Chicago"), num(w(29, "a blood bank") + .1, "a blood bank"), *run(w(29, "now blood") - .05, 8, .09, "glass_clink", -17, "a bottle"), (w(29, "wait in") - .1, "clock_tick", -9, "it can wait", 2.2), (w(29, "it was needed") - .6, "fridge_door", -11, "the door opens"), dot(w(29, "it was needed") + .45, "now it is needed", -11),
    turn(at("c2", "vaccine") + .05, "a vaccine", -11), (w(30, "vaccines"), "glass_clink", -10, "a little bottle"), dot(w(30, "the shots"), "a child", -13), go(w(30, "stop working") + .1, "the warmth comes"), num(w(30, "if they get"), "too warm", -9),
    (w(30, "in cold boxes") - .4, "ui_whoosh_short", -14, "into the box"), (w(30, "in cold boxes") + .42, "thud", -8, "the lid shuts"), (w(30, "planes") - .05, "ui_whoosh", -10, "planes"), (w(30, "trucks") - .1, "rumble", -12, "trucks", 1.2), (w(30, "boats"), "splash", -13, "boats"), (w(30, "sometimes") + .1, "march", -11, "a camel", 1.5),
    turn(at("c2", "lives") + .05, "the people", -11), go(w(30, "they have saved") - .7, "people", -12), *run(w(30, "they have saved") + .4, 9, .15, "ui_click_soft", -14, "the number climbs"), num(w(30, "a hundred") + .7, "154 million lives", -6),
    (at("c2", "step32") + .05, "ui_whoosh", -12, "back to the stairs"), (at("c2", "step32") + .1, "fridge_hum", -14, "the freezer", w(31, "cold enough") + .4 - at("c2", "step32")), tag(w(31, "zero degrees") + .05, "0 °F"), dot(w(31, "thirty two"), "step 32", -11), *run(w(31, "four hundred") - .05, 6, .13, "ui_click_soft", -14, "the number falls"), num(w(31, "four hundred") + .78, "460 left", -9),
    (w(31, "cold enough") + .4, "fridge_door", -7, "the door shuts"), (w(31, "any colder") - .7, "deep_sea", -14, "it goes on down", 4.6),
]
SFX["c3"] = [
    *card(32, "the air"),
    (w(33, "because") - .05, "hiss", -13, "a breath"), *run(w(33, "a mix") - .05, 6, .1, "ui_pop", -17, "a mix of gases"), num(w(33, "a fifth"), "one in five", -10), tag(w(33, "oxygen"), "oxygen"), go(w(33, "your body") - .1, "breathed in", -13),
    turn(at("c3", "steel") + .05, "a workshop", -11), (w(33, "pure oxygen") - .1, "hiss", -11, "pure oxygen", 1.4), (w(33, "a flame") - .05, "fire", -8, "the flame", 2.6), (w(33, "cuts steel") - .1, "spark", -8, "it cuts steel"), (w(33, "cuts steel") + .62, "thud", -7, "the piece falls"),
    turn(at("c3", "ovens") + .05, "the hot ovens"), (at("c3", "ovens") + .1, "fire", -12, "the hot ovens", 7.6), tag(w(33, "1890s"), "the 1890s"), *run(w(33, "baked") + .3, 5, .42, "ui_pop", -16, "a little oxygen"), (w(33, "expensive"), "coins", -7, "expensive"),
    turn(at("c3", "linde") + .05, "a blackboard"), (w(34, "carl linde") - .2, "quill", -13, "chalk", 1.7), tag(w(34, "carl linde"), "Carl Linde"),
    turn(at("c3", "factories") + .05, "the map", -11), *run(w(34, "hundreds") - .25, 9, .09, "ui_pop", -14, "a factory"), *run(w(34, "cooling machines") - .1, 5, .08, "ui_click_soft", -14, "cooling machines"),
    turn(at("c3", "plan") + .05, "his plan"), (w(34, "oxygen straight") - .35, "paper_slide", -9, "a sheet of paper"), (w(34, "oxygen straight") + .15, "quill", -14, "underlined", 1.1), go(w(34, "his plan") - .3, "the sheet goes up"), (w(34, "the air into") - .3, "quill", -12, "chalk", 2.6), (w(34, "take it apart") - .1, "quill", -14, "chalk", 1.3), dot(w(34, "one gas"), "one gas", -11), dot(w(34, "after another"), "after another", -11), dot(w(34, "after another") + .4, "after another", -12),
    turn(at("c3", "need300") + .05, "a box of air", -11), (w(35, "more than three") - .1, "ice_crack", -12, "colder and colder"), num(w(35, "below zero") + .2, "300 below zero", -9), (w(35, "the liquid in") - .1, "thud", -11, "his machine"), (w(35, "the liquid in"), "fridge_hum", -12, "it runs", 2.6), (w(35, "freeze solid"), "ice_crack", -5, "frozen solid"), tag(w(35, "freeze solid") + .35, "much too early"),
    *[(w(35, "a whole chain") - .1 + i * .55, "thud", -12, "a bath of cold liquid") for i in range(3)], (w(35, "each one") + .1, "drip", -12, "it cools the next"), (w(35, "the next") + .1, "drip", -13, "it cools the next"), (w(35, "complicated") - .1, "chain", -9, "pipes and wheels"), (w(35, "expensive") - .05, "coins", -7, "expensive"),
    turn(at("c3", "itself") + .05, "one pipe", -11), go(w(35, "something simpler") - .3, "one pipe"), (w(35, "the air cool") + .2, "ice_crack", -12, "the air cools itself"),
    num(w(36, "trick two"), "trick two", -6), go(w(36, "pump up") - .5, "a bicycle pump", -14), *[(w(36, "pump up") + .3 + i * .84, "hiss", -13 - i, "he pumps") for i in range(3)], dot(w(36, "gets warm"), "warm", -11), go(w(36, "let the air out") - .3, "the pump leaves", -15), (w(36, "let the air out") + .15, "hiss", -10, "the air comes out"), (w(36, "feels cool"), "ice_crack", -14, "cool"),
    turn(at("c3", "colder18") + .05, "his machine"), (w(36, "squeezed air") - .1, "thud", -7, "squeezed"), (w(36, "squeezed air"), "fridge_hum", -11, "the machine", 9.6), go(w(36, "waited until"), "the warmth goes", -13), (w(36, "waited until") - .1, "clock_tick", -10, "he waits", 1.8), (w(36, "let the air out it") + .15, "hiss", -7, "he lets it out"), num(w(36, "eighteen"), "18 degrees colder", -8), *run(w(36, "about twenty") - .1, 10, .1, "ui_click_soft", -13, "twenty times"), num(w(36, "about twenty") + .2, "20 times", -9),
    go(w(37, "one pipe") - .3, "one pipe"), (w(37, "one pipe") + .28, "thud", -9, "one pipe"), go(w(37, "inside another") - .3, "another round it"), (w(37, "inside another") + .32, "chain", -12, "inside another"), (w(37, "the cold air"), "hiss", -13, "cold air out"), tag(w(37, "on its way out"), "out"), (w(37, "the new air") - .1, "hiss", -14, "new air in"), tag(w(37, "on its way in"), "in"), (w(37, "cooled it"), "ice_crack", -13, "it cools the new air"),
    dot(w(37, "the next round") - .35, "round 1", -11), dot(w(37, "started colder"), "round 2", -9), (w(37, "started colder") + .2, "ice_crack", -11, "colder"), dot(w(37, "colder still"), "round 3", -8), (w(37, "colder still") + .2, "ice_crack", -8, "colder still"), num(w(37, "a heat"), "a heat exchanger", -6),
    turn(at("c3", "day1") + .05, "May 1895"), (w(38, "started") - .05, "thud", -8, "the machine starts"), (w(38, "started"), "rumble", -13, "the machine runs", w(38, "at night") - .1 - w(38, "started")), (w(38, "started") + .2, "chain", -14, "the machine starts"), tag(w(38, "one day"), "day 1"), tag(w(38, "at night"), "night", -13), (w(38, "at night") - .3, "ui_whoosh", -13, "it gets dark"), go(w(38, "was lost"), "some of the cold is lost", -13),
    turn(at("c3", "day3") + .05, "the third day"), (at("c3", "day3") + .1, "rumble", -15, "the machine runs", 5.2), num(w(38, "the third day"), "day 3", -8), (w(38, "it worked") + .1, "drip", -11, "the first drops"), (w(38, "it worked") + .75, "drip", -12, "the first drops"), (w(38, "rising clouds") - .2, "hiss", -10, "rising clouds", 2.6), (w(38, "the beautiful") + .1, "splash", -12, "it pours"), (w(38, "the beautiful") + .2, "boil", -11, "into the bucket", w(38, "it was air") - w(38, "the beautiful")), num(w(38, "it was air") + .15, "It was air.", -6),
    turn(at("c3", "apart") + .05, "the bucket", -11), dot(w(39, "the oxygen in"), "the oxygen in it", -11), (w(39, "very slowly"), "boil", -17, "it warms up", 14.0), *[(w(39, "each gas") - .3 + i * .18, "glass_clink", -12, "a jar") for i in range(3)], *run(w(39, "its own") - .3, 3, .22, "ui_click_soft", -12, "a temperature each"),
    dot(w(39, "three hundred and twenty") + .1, "320 below", -12), (w(39, "the nitrogen") + .1, "hiss", -9, "nitrogen flies off"), dot(w(39, "the nitrogen") + 1.7, "the cork"), dot(w(39, "three hundred and three") + .1, "303 below", -12), (w(39, "a gas called") + .1, "hiss", -10, "argon"), dot(w(39, "a gas called") + 1.7, "the cork"), dot(w(39, "two hundred and") + .1, "297 below", -12), (w(39, "the oxygen that") + .1, "hiss", -9, "oxygen"), dot(w(39, "the oxygen that") + 1.7, "the cork"),
    *[(w(39, "one by one") - .5 + i * .45, "glass_clink", -10, k) for i, k in enumerate(("nitrogen", "argon", "oxygen"))],
    turn(at("c3", "cheaper") + .05, "the ovens again"), (at("c3", "cheaper") + .2, "glass_clink", -13, "a jar of oxygen"), (w(40, "so much cheaper"), "coins", -8, "the price falls"), dot(w(40, "so much cheaper") + .8, "much cheaper", -10), (w(40, "switched"), "hiss", -9, "the ovens go out"), (w(40, "liquid air") + .2, "thud", -9, "liquid air instead"),
    turn(at("c3", "hospital") + .05, "a hospital", -11), (w(41, "the oxygen"), "hiss", -16, "oxygen", 1.8), dot(w(41, "to breathe"), "she breathes", -14),
    (at("c3", "rocketo") + .05, "rumble", -8, "a rocket", 5.0), (at("c3", "rocketo") + .2, "ui_whoosh_cinematic", -11, "up into space"), tag(w(41, "in rockets"), "oxygen"),
    turn(at("c3", "chips") + .05, "a bag of chips", -11), (at("c3", "chips") + .2, "glass_clink", -13, "a jar of nitrogen"), (w(41, "fills bags") - .1, "hiss", -11, "nitrogen goes in", 1.2), (w(41, "fills bags") + .5, "paper_rustle", -8, "the bag fills"), (w(41, "they stay") - .12, "paper_rustle", -7, "crisp"),
    turn(at("c3", "icedots") + .05, "a kitchen", -12), (w(41, "as a liquid"), "boil", -11, "liquid nitrogen", 2.6), (w(41, "freezes ice cream") + .1, "ice_crack", -9, "it freezes the ice cream"), *run(w(41, "into little") - .05, 9, .09, "ui_pop", -14, "a little dot"),
    turn(at("c3", "window") + .05, "a window", -11), tag(w(41, "the argon"), "argon"), (w(41, "between the two") + .1, "glass_clink", -9, "one pane"), (w(41, "between the two") + .37, "glass_clink", -10, "two panes"), go(w(41, "keep the warmth") - .3, "the warmth", -13), go(w(41, "keep the warmth") + .2, "it stays in", -14),
    (at("c3", "n139") + .05, "ui_whoosh", -12, "back to the stairs"), tag(w(42, "liquid nitrogen"), "−320 °F"), *run(w(42, "there are") + .05, 8, .18, "ui_click_soft", -14, "the number falls"), num(w(42, "a hundred") + .4, "139 steps to go", -9),
    turn(at("c3", "relay") + .05, "a race track"), (at("c3", "relay") + .25, "thud", -13, "liquid air"), *[(w(42, "scientists") - .3 + i * .32, "thud", -13, k) for i, k in enumerate(("hydrogen", "helium"))], tag(w(42, "the next one") + .2, "hydrogen"), dot(w(42, "trick two"), "trick two", -10), (w(42, "they cooled it") - .1, "march", -9, "liquid air runs", 1.5), (w(42, "liquid air first") + .1, "stamp", -11, "it hands over"), (w(42, "liquid air first") + .4, "ice_crack", -11, "hydrogen turns cold"),
    (w(42, "with liquid hydrogen") + .3, "march", -9, "hydrogen runs", 1.7), dot(w(42, "the same"), "trick two again", -10), (w(42, "helium the") - .25, "stamp", -11, "it hands over"), (w(42, "helium the") + .1, "ice_crack", -10, "helium turns cold"), go(w(42, "helium the") + .2, "party balloons"),
    turn(at("c3", "leiden") + .05, "the Netherlands, 1908"), (at("c3", "leiden") + .1, "rumble", -16, "the machines", 8.4), tag(w(43, "heike"), "Heike Kamerlingh Onnes"), (w(43, "the first"), "boil", -15, "the first liquid helium", 2.0), (w(43, "liquid helium") + .1, "glass_clink", -10, "liquid helium"), (w(43, "a little teacup") - .15, "glass_clink", -7, "a teacup"),
    (at("c3", "eight") + .05, "ui_whoosh", -13, "back to the stairs"), *run(at("c3", "eight") + .35, 7, .2, "key_down", -10, "a step"), num(w(44, "eight"), "8 steps left", -8),
    turn(at("c3", "wire") + .05, "inside a wire", -11), (at("c3", "wire") + .1, "spark", -13, "electricity"), *run(w(44, "this cold") - .3, 4, .07, "glass_clink", -16, "cold"), tag(w(44, "this cold") - .05, "−452 °F"), (w(44, "nothing slows") - .1, "ui_whoosh_cinematic", -10, "nothing slows it down"),
    turn(at("c3", "magnet") + .05, "a magnet", -11), *run(at("c3", "magnet") + .15, 8, .13, "key_down", -10, "wire round and round"), (w(44, "very strong") - .1, "ui_whoosh", -11, "the pull"), (w(44, "magnets") + .2, "thud", -5, "it sticks"), (w(44, "magnets") + .37, "glass_clink", -10, "a nail"),
    turn(at("c3", "scanner") + .05, "a hospital scanner", -13), (at("c3", "scanner") + .15, "mri", -9, "the scanner knocks"), go(w(44, "look inside") - .1, "a look inside", -14),
    (at("c3", "maglev") + .1, "ui_whoosh_cinematic", -7, "the train"), (at("c3", "maglev") + .1, "rumble", -14, "the train", 4.6), tag(w(44, "in japan"), "Japan"), dot(w(44, "just above"), "just above its track", -11),
    (at("c3", "frozen") + .05, "ui_whoosh", -13, "back to the stairs"), tag(at("c3", "frozen") + .3, "8 steps left"), dot(w(45, "the last gas"), "helium", -11), *[(w(45, "everything else") + i * .5, "ice_crack", -10 - i, "frozen solid") for i in range(3)],
    *run(w(45, "pushed to") - .3, 7, (w(45, "the last step") + .4 - w(45, "pushed to")) / 7, "key_down", -9, "a step"), num(w(45, "the last step") + .2, "the last step", -9), (w(45, "nothing may") - .2, "deep_sea", -16, "it is dark down here", 9.0), go(w(45, "nothing may") - .4, "a finger comes", -13), (w(45, "whatever") + .25, "boil", -12, "it warms up", 2.4), dot(w(45, "warms them"), "warm", -11), go(w(45, "so how do") - .1, "the finger goes", -13),
]
SFX["c4"] = [
    *card(46, "the light"),
    go(w(47, "makes things") - .25, "the light of the sun", -13), dot(w(47, "in the sun"), "warm", -12),
    (at("c4", "jersey") + .05, "ui_whoosh", -12, "the map"), dot(w(47, "around") - .05, "New Jersey"),
    turn(at("c4", "belllabs") + .05, "the laboratory", -11), tag(w(47, "bell labs"), "Bell Labs"), *run(w(47, "used light") + .1, 6, .12, "ui_click_soft", -12, "a laser"), (w(47, "something cold") - .1, "ice_crack", -11, "cold"), (w(47, "something cold") + .1, "glass_clink", -11, "cold"),
    turn(at("c4", "push") + .05, "one atom", -12), go(w(48, "gives") - .2, "light comes", -12), dot(w(48, "tiny push"), "a tiny push", -8), dot(w(48, "tiny push") + .55, "a tiny push", -10),
    turn(at("c4", "six") + .05, "a cloud of atoms", -12), *run(w(48, "six laser") - .05, 6, .17, "ui_whoosh_short", -13, "a laser beam"), dot(w(48, "from all") + .2, "pushed back", -8), dot(w(48, "from all") + 1.2, "pushed back", -8), num(w(48, "trick three"), "trick three", -6),
    (at("c4", "hail") + .05, "storm", -10, "a hail storm", at("c4", "fountain") - at("c4", "hail") - .1), tag(w(49, "carl"), "Carl Wieman"), *walk(w(49, "like running") - .5, -11, "he runs", w(49, "you stop") + .3 - w(49, "like running")), *[(at("c4", "hail") + .5 + i * .31 + .07 * (i * 7 % 5), "ui_click_soft", -17 - i * 5 % 4, "hail") for i in range(28)], (w(49, "you stop") - .05, "thud", -9, "he stops"),
    turn(at("c4", "fountain") + .05, "a clock"), tag(w(50, "clocks") + .05, "the time"), (w(50, "clocks"), "clock_tick", -8, "the clock", 5.8), *[(w(50, "toss up") - .05 + i * 2.05, "ui_whoosh_short", -12 - i, "up it goes") for i in range(3)], tag(w(50, "the time"), "the time"), dot(w(50, "your phone") - .3, "your phone"),
    turn(at("c4", "tunnel") + .05, "a field", -11), dot(w(50, "a pull"), "a tiny pull", -13), go(w(50, "above a hole") - .05, "above a hole", -13), tag(w(50, "a little less"), "a little less"), *walk(w(50, "that is how") - .1, -13, "she carries the sensor", w(50, "a tunnel") - w(50, "that is how")), (w(50, "a tunnel") - .1, "rumble", -12, "a tunnel", 1.6), num(w(50, "a tunnel") + .1, "a tunnel", -9), tag(w(50, "three feet"), "3 feet"),
    turn(at("c4", "stuck") + .05, "one atom", -12), dot(w(51, "light hits") + .25, "light hits it", -8), *[(w(51, "also jumps") + .1 + i * .7, "ui_pop", -10 - i % 2, "it jumps") for i in range(6)], num(w(51, "you get stuck") + .05, "stuck here", -7),
    turn(at("c4", "cocoa") + .05, "back to trick one", -11), num(w(52, "trick one"), "trick one", -7), *run(w(52, "fly off") - .3, 9, .1, "ui_pop", -14, "a fast one flies off"), (w(52, "steam") - .3, "hiss", -16, "steam", 1.8), (w(52, "a cup") - .1, "glass_clink", -12, "a cup of hot chocolate"), (w(52, "got colder"), "ice_crack", -12, "colder"), (w(52, "and colder"), "ice_crack", -9, "and colder"),
    (at("c4", "colorado") + .05, "ui_whoosh", -12, "the map"), tag(w(53, "in june") - .05, "June 1995"), dot(w(53, "in colorado"), "Colorado"),
    turn(at("c4", "march") + .05, "two thousand atoms", -12), *run(at("c4", "march") + .3, 7, .15, "ui_pop", -17, "a crowd"), *walk(w(53, "they began"), -8, "they march in step", w(53, "one big") - .1 - w(53, "they began")), (w(53, "one big") + .3, "ui_whoosh", -10, "they become one"), (w(53, "one big") + .8, "thud", -8, "one big atom"), num(w(53, "a bose"), "a Bose-Einstein condensate", -7),
    turn(at("c4", "bose") + .05, "the two men"), tag(at("c4", "bose") + .4, "Bose"), tag(at("c4", "bose") + .6, "Einstein"), num(w(53, "predicted") - .05, "70 years earlier", -9),
    (at("c4", "loose") + .05, "deep_sea", -13, "slow and quiet", 6.2), *run(w(54, "even the atoms") + .1, 6, .13, "ui_click_soft", -14, "the ones that did not join in"),
    turn(at("c4", "snail") + .05, "a ruler", -11), tag(w(54, "three feet"), "about 3 feet"), (w(54, "moved only") + .1, "clock_tick", -8, "an hour goes by", w(54, "in an hour") + .7 - w(54, "moved only")), (w(54, "a snail") - .3, "grater", -17, "a snail", 1.8), dot(w(54, "faster"), "faster", -10),
    turn(at("c4", "pebble") + .05, "a small stone", -12), (w(55, "can feel") - .2, "rumble", -14, "it rolls", 1.0), (w(55, "can feel") + .75, "thud", -10, "a small stone"), tag(w(55, "can feel") + .4, "its name", -14), go(w(55, "smaller pulls") - .2, "a tiny pull", -14), tag(w(55, "as long"), "the eye opens"), tag(w(55, "watch them"), "it watches"),
    turn(at("c4", "falls") + .05, "on Earth", -12), tag(w(55, "let go"), "let go"), (w(55, "it falls") + .15, "ui_whoosh", -8, "it falls"), (w(55, "it falls") + .57, "thud", -7, "it hits the bottom"), num(w(55, "in less") + .15, "less than a blink", -9), tag(w(55, "a blink"), "a blink", -9), tag(w(55, "a blink") + .55, "a blink", -11),
    turn(at("c4", "hand") + .05, "the cloud falls", -13), go(w(55, "so how") - .05, "a hand comes", -12), (w(55, "stop a cloud") - .1, "boil", -13, "it warms the cloud", 1.8), tag(w(55, "stop a cloud") - .2, "too warm", -11), go(w(55, "from falling") + .85, "the hand goes", -13), (w(55, "from falling") + 1.35, "ui_whoosh", -12, "it falls"),
]
SFX["c5"] = [
    *card(56, "space"),
    (w(57, "you fall") - .2, "thud", -7, "the floor opens"), (w(57, "you fall") + .15, "ui_whoosh_cinematic", -8, "you fall with it"),
    turn(at("c5", "tower") + .05, "an amusement park", -12), (at("c5", "tower") + .1, "crowd_cheer", -20, "the park", 2.9), (at("c5", "tower") + .2, "chain", -12, "the ride goes up"), (w(57, "drops down") + .25, "ui_whoosh_cinematic", -6, "it drops"), (w(57, "drops down") - .05, "crowd_cheer", -13, "it drops", 1.6), (w(57, "drops down") + .85, "hiss", -10, "the brakes"),
    (at("c5", "float") + .05, "storm", -11, "falling", at("c5", "bremen") - at("c5", "float") - .1), tag(w(57, "you and"), "you"), tag(w(57, "your seat"), "your seat"), dot(w(57, "equally"), "equally fast", -11), go(w(57, "you float") - .4, "you float", -13), num(w(57, "trick four"), "trick four", -6),
    turn(at("c5", "bremen") + .05, "Bremen"), tag(w(58, "in bremen"), "Bremen"), go(w(58, "a tower") - .1, "up the tower"), tag(w(58, "a tower") + .3, "how tall it is"), go(w(58, "just for"), "a look inside", -13),
    turn(at("c5", "capsule") + .05, "the capsule", -11), *[(w(58, "packed") + .5 + i * .36, "thud", -12, "into the capsule") for i in range(5)], tag(w(58, "a person"), "as tall as a person"),
    (w(58, "let it drop") + .33, "key_down", -5, "let go"), (w(58, "let it drop") + .55, "ui_whoosh_cinematic", -8, "it drops"), (w(58, "let it drop") + .4, "storm", -11, "it falls", we(58, "inside it floated") - .5 - w(58, "let it drop")), (we(58, "inside it floated") - .1, "thud", -3, "it lands in the foam"), (we(58, "inside it floated") - .02, "paper_rustle", -6, "foam balls"),
    turn(at("c5", "short") + .05, "a stopwatch", -11), (at("c5", "short") + .15, "clock_tick", -6, "less than five seconds", w(59, "watch it") - at("c5", "short") - .3), go(w(59, "watch it") - .05, "the cloud falls", -10),
    turn(at("c5", "rocket") + .05, "Sweden, 2017"), tag(w(59, "in 2017"), "2017"), tag(w(59, "put a lab"), "the lab on top"), (w(59, "it flew") - .5, "rumble", -7, "the rocket", 4.2), (w(59, "it flew") - .3, "hiss", -9, "the engine"), (w(59, "it flew") + .5, "ui_whoosh_cinematic", -12, "it flies up"),
    (at("c5", "arc") + .1, "deep_sea", -15, "up in space", 4.4), go(w(59, "fell back") - .1, "it falls back", -12), *run(w(59, "that gave") + .05, 6, .13, "ui_click_soft", -12, "minutes"), num(w(59, "six minutes") + .28, "6 minutes", -5),
    (at("c5", "best") + .05, "ui_whoosh", -12, "a space station"), go(w(60, "it falls"), "it falls", -12), num(w(60, "it falls") + .1, "all the time", -9),
    turn(at("c5", "ring") + .05, "round the Earth", -12), tag(w(60, "flies forward"), "forward"), *[(w(60, "so fast") + .1 + i * .62, "ui_whoosh_short", -12 - i, "faster") for i in range(3)], (w(60, "so it falls") + .3, "ui_whoosh_cinematic", -11, "round and round"),
    turn(at("c5", "inside") + .05, "inside the station", -11), (at("c5", "inside") + .1, "fridge_hum", -16, "the station", 2.7), (at("c5", "inside") + .5, "glass_clink", -15, "everything floats"),
    go(w(60, "nasa") - .05, "NASA's cold lab", -11), tag(w(60, "a cold lab"), "the Cold Atom Lab"), dot(w(60, "to one") + .1, "it docks"),
    go(w(60, "china") - .05, "China's cold lab", -11), tag(w(60, "china") - .1, "Tiangong"), dot(w(60, "station the box") - .1, "it docks"),
    turn(at("c5", "again") + .05, "the box from the beginning"), (at("c5", "again") + .1, "fridge_hum", -11, "the cabinet hums", 3.5), (w(60, "the box"), "glass_clink", -13, "the tiny cloud"),
    go(at("c5", "tricks") + .05, "into the box", -13), *run(w(61, "all four") - .3, 4, .16, "ui_click_soft", -11, "a trick"), dot(w(61, "light slowed") + .9, "trick three, light", -7), (w(61, "light slowed") + 1.1, "ice_crack", -14, "slower"), dot(w(61, "flew off"), "trick one, let it dry", -7), *run(w(61, "flew off") - .2, 7, .09, "ui_click_soft", -14, "a fast one flies off"), dot(w(61, "the cloud floated") + .25, "trick four, fall with it", -7), dot(w(61, "spread out"), "trick two, let go", -7), (w(61, "spread out") + .1, "hiss", -13, "it spreads out", 2.2), (w(61, "it got") + .4, "ice_crack", -9, "colder still"),
    turn(at("c5", "thermo") + .05, "how cold?", -12), go(w(62, "a thermometer") - .2, "a thermometer", -13), (w(62, "a thermometer") + .3, "boil", -13, "it warms the cloud", 1.6), tag(w(62, "warmed it") + .12, "no", -7),
    dot(w(62, "let it go"), "let go", -9), (w(62, "and watched"), "clock_tick", -5, "seven seconds", w(62, "it spread") + .4 - w(62, "and watched")), tag(w(62, "how fast"), "how fast it spreads", -13),
    turn(at("c5", "fall800") + .05, "on Earth", -13), (w(62, "have fallen"), "ui_whoosh_cinematic", -9, "it would fall"), (w(62, "have fallen"), "storm", -13, "it would fall", 2.2), num(w(62, "eight hundred") + .1, "800 feet", -8), (w(62, "eight hundred") + .35, "thud", -8, "it would hit the ground"),
    turn(at("c5", "slower") + .05, "two clouds", -12), go(w(62, "spreads") - .1, "one spreads fast", -14), dot(w(62, "the colder") - .3, "warmer", -12), dot(w(62, "the colder"), "colder", -9),
    (at("c5", "notone") + .05, "ui_whoosh", -13, "back to the stairs"), *run(w(63, "that leave") + .1, 9, (w(63, "not even") - .25 - w(63, "that leave")) / 9, "ui_click_soft", -12, "the number falls"), num(w(63, "not even") - .1, "almost nothing left", -7), num(w(63, "not even") + .12, "not even one", -5),
    turn(at("c5", "gap") + .05, "the bottom of the stairs", -12), (w(64, "that cloud"), "glass_clink", -13, "the cloud"), (w(64, "that cloud") + .2, "ui_whoosh_cinematic", -9, "closer and closer"), dot(w(64, "less than") + .46, "the gap", -9), tag(w(64, "one atom") - .1, "one atom"), dot(w(64, "above the"), "less than that", -13),
    (at("c5", "never") + .05, "deep_sea", -14, "the bottom", 7.6), *[(w(64, "nobody can") + x + .24, "ui_pop", -9 - i * 1.3, "one step down") for i, x in enumerate((.15, .5, .8, 1.05, 1.3))], tag(w(64, "the bottom itself"), "absolute zero", -9), (w(64, "but nobody") + .1, "ui_whoosh_cinematic", -10, "closer"), *[(w(64, "but nobody") - .05 + k * (LENG["c5"] - 1.1 - w(64, "but nobody")) + .26, "ui_pop", -11, "one more step") for k in (.559, .676, .793)], tag(w(64, "a limit"), "always one more step", -11),
]
SFX["c6"] = [
    turn(.1, "two clouds", -12), (.2, "deep_sea", -16, "slow and quiet", 9.4), go(w(65, "even colder") - .1, "one is colder", -13), go(w(65, "the longer") - .1, "the warm one is soon gone", -14), (w(65, "the smaller") - .05, "rumble", -16, "a small stone", 1.2), tag(w(65, "the smaller") - .15, "its name", -14), dot(w(65, "they can feel"), "it feels the stone", -11),
    (at("c6", "water") + .05, "ui_whoosh", -11, "out into space"), tag(w(66, "a sensor"), "being built"), go(w(66, "feel") - .1, "it feels a pull", -14), (w(66, "water") + .1, "splash", -13, "water"), (w(66, "water") + .2, "waves", -16, "under the ground", 2.4),
    turn(at("c6", "shaft") + .05, "an old shaft", -11), tag(w(66, "chicago"), "near Chicago"), *run(w(66, "getting") - .2, 5, .28, "thud", -13, "a piece of pipe"), num(w(66, "ready"), "330 feet", -10), *[(w(66, "clouds") + .2 + i * .95, "ui_whoosh_short", -13 - i % 2, "a cloud falls") for i in range(4)], tag(w(66, "will fall"), "colder than space", -12), (w(66, "colder than"), "ice_crack", -13, "colder than space"),
    (at("c6", "dark") + .05, "deep_sea", -11, "dark matter", 7.2), (w(66, "most") - .1, "ui_whoosh_cinematic", -14, "most of what there is"), dot(w(66, "ever seen"), "nobody has seen it", -11),
    turn(at("c6", "floors") + .05, "back to the stairs", -13), *run(at("c6", "floors") + .4, 5, .26, "key_down", -11, "a step"), (w(67, "but nobody") + .3, "ui_whoosh_cinematic", -10, "the whole staircase"), *run(w(67, "the floors") - .1, 4, .3, "ui_pop", -12, "a floor we passed"),
    (w(67, "shipped"), "ship_creak", -13, "the ice ship"), go(w(67, "rockets") - .5, "to the rocket", -12), (w(67, "rockets") + .2, "rumble", -14, "the rocket", 1.8), (w(67, "made liquid"), "hiss", -14, "liquid air"), go(w(67, "hospital") - .3, "to the scanner", -12), (w(67, "scanners") - .1, "mri", -14, "the scanner"),
    turn(at("c6", "summer") + .05, "a hot summer day", -12), (w(68, "open") + .1, "fridge_door", -7, "the freezer opens"), (w(68, "open") + .2, "fridge_hum", -14, "the freezer", 4.6), (w(68, "ice cream") - .2, "glass_clink", -10, "an ice cream"), go(w(68, "you are"), "the floor turns clear", -13), tag(w(68, "step"), "step 32"), num(w(68, "four hundred"), "460 more", -8), (53.95, "ui_whoosh_cinematic", -6, "all the way down"), (53.7, "rumble", -13, "all the way down", 2.7),
    (at("c6", "end") + .15, "glass_clink", -13, "a small blue light"), (at("c6", "end") + .2, "waves", -17, "the paper sea", 16.55), go(at("c6", "end") + .5, "it rises", -13), dot(w(69, "story of") - .1, "it opens", -10), turn(w(69, "story of"), "the logo", -11), tag(w(69, "interesting"), "the name", -11), tag(w(69, "twice"), "twice a week", -13), tag(w(69, "follow us"), "the button", -11), (w(69, "subscribe") + .1, "key_down", -8, "subscribe"),
]
