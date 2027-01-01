"""The scenes of ep-008 cut v1, part by part: where each one starts, by the words that are said. See lib8.py."""
from lib8 import LENG, N, w, we
P = {}
INTRO = we(3, "mount everest") + .12
P["c0"] = [
    N("ruler", 0),                                    # Milan: the ruler in the air
    N("screw", w(0, "what if") - .4),                 # a tilted strip that goes round and round
    N("pen", w(1, "he drew it") - .7),                # the page
    N("small", w(1, "make a small") - .45),           # the small one out of paper; the hand lets go
    N("mars1", w(2, "mars") - .02, wipe=0),           # hard cut: the blades on Mars, in the same place
    N("years", w(3, "that took") - .4),
    N("walkup", w(3, "and if") - .45),                # Everest, on foot
    N("intro", INTRO, wipe=.5, own=True),
    N("questions", INTRO + 4.4, wipe=0),
    N("roadmap", w(5, "so the story") - .4),
]

P["c1"] = [
    N("card1", 0),
    N("page0", w(7, "can it fly") - .45),             # question 1; never built
    N("shelf", w(7, "his notebooks") - .5),           # four hundred years in a library
    N("iowa", w(8, "iowa") - .45),                    # the father, the two boys, the ceiling
    N("parts", w(9, "it was made") - .5),
    N("china", w(9, "the oldest") - .45),
    N("bat", w(9, "the boys called") - .45),          # Wilbur and Orville
    N("flyer", w(9, "and later") - .3),
    N("fan", w(10, "the bat works") - .45),
    N("heavy", w(10, "a fan") - .4),
    N("bigger", w(11, "a few years") - .45),
    N("kites", w(12, "they had") - .5),
    N("page1", w(12, "a toy could") - .5),
]

P["c2"] = [
    N("card2", 0),
    N("ask2", w(14, "can it carry") - .45),           # question 2
    N("kyiv", w(14, "in kyiv") - .45),
    N("igor12", w(14, "by 1901") - .45),
    N("france", w(15, "in 1907") - .5),
    N("igor1909", w(16, "two years") - .5),
    N("dog", w(16, "it was a hundred") - .4),
    N("igor1910", w(16, "the next year") - .5),
    N("blocks", w(17, "why is") - .5),
    N("eightfour", w(18, "it is the same") - .5),
    N("noengine", w(19, "so igor") - .5),
    N("plane13", w(19, "he built") - .4),
    N("ship", w(19, "and moved") - .3),
    N("thirty", w(19, "it took") - .4),
    N("vs300", w(20, "connecticut") - .5),
    N("chair", w(21, "sit on") - .5),
    N("tail", w(21, "in a helicopter") - .45),
    N("tied", w(22, "to be safe") - .5),              # tied, and it lifts off
    N("spring", w(23, "the next spring") - .5),
    N("thin", w(24, "later") - .5),                   # the jet engine; the air gets thinner
    N("record", w(24, "in 1972") - .5),
    N("igor83", w(24, "igor was") - .4),
    N("page2", w(25, "but igor's") - .5),
    N("hover", w(25, "it can stand") - .4),
    N("page2b", w(25, "what is") - .4),
]

P["c3"] = [
    N("card3", 0),
    N("ask3", w(27, "can it help") - .45),            # question 3
    N("barge", w(27, "let's go") - .45),              # November 1945: the flat boat breaks on the rocks
    N("mile", w(27, "the beach") - .45),
    N("factory", w(28, "igor's factory") - .5),       # the phone rings; the helicopter takes off
    N("noland", w(28, "but there was") - .45),
    N("line1", w(29, "then he came") - .5),           # the line; the first man
    N("beach1", w(29, "he was set") - .35),
    N("stuck", w(30, "he came up") - .5),             # the second man, thirty feet below
    N("safe", w(30, "so the pilot") - .45),
    N("both", w(30, "both men") - .4),
    N("whyplane", w(31, "why can't") - .5),
    N("kite", w(31, "think of") - .45),
    N("plane", w(31, "an airplane has") - .45),
    N("blades", w(31, "in a helicopter") - .45),
    N("today", w(32, "today") - .5),
    N("horns", w(32, "in the south") - .45),
    N("safer", w(32, "so some") - .45),
    N("weighs", w(32, "but a rhino") - .45),
    N("noroad", w(32, "and where") - .45),
    N("comes", w(33, "so it flies") - .5),
    N("sleep", w(33, "animal doctors") - .45),
    N("hang", w(33, "then it hangs") - .45),
    N("test", w(33, "the doctors were") - .5),
    N("truck", w(33, "about ten") - .45),
    N("home", w(33, "on its way") - .3),
    N("storm4", w(34, "but somebody") - .5),
    N("page3", w(34, "what about") - .4),
]

P["c4"] = [
    N("card4", 0),
    N("ask4", w(36, "can it fly") - .45),             # question 4
    N("icefall", w(36, "mount everest") - .45),       # spring 2026: the river of ice over base camp
    N("icemove", w(36, "it moves") - .35),
    N("guides", w(36, "for years") - .45),            # loads on their backs, over a ladder; 6 to 7 hours
    N("lakpa", w(37, "lakpa") - .45),
    N("wish", w(37, "can't a") - .4),
    N("top2005", w(38, "in 2005") - .5),              # one landed there: 3 min 50 s
    N("alone", w(38, "the pilot") - .45),
    N("third", w(39, "on the top") - .5),             # a third of the air
    N("threeair", w(39, "and three") - .45),          # the blades, the engine, you
    N("toolittle", w(39, "that is too") - .45),
    N("stillwalk", w(39, "so you") - .45),
    N("nobody", w(40, "but take") - .5),              # take away two: a drone
    N("hums", w(41, "now something") - .5),
    N("enough", w(41, "the ice") - .45),
    N("across", w(41, "in about") - .45),
    N("trashdown", w(41, "on the way") - .45),
    N("pounds", w(41, "in one spring") - .45),
    N("notail", w(42, "it needs") - .5),
    N("tips", w(42, "but it wants") - .45),
    N("broom", w(42, "like a broom") - .4),
    N("computer", w(42, "so a small") - .45),
    N("ctrl", w(43, "and if") - .5),
    N("space", w(43, "but what") - .45),
    N("page4", w(43, "and almost") - .5),
]

P["c5"] = [
    N("card5", 0),
    N("ask5", w(45, "can it fly") - .45),             # question 5
    N("air100", w(45, "on mars") - .45),              # a hundredth of our air
    N("twice", w(45, "here you") - .45),              # hold on to nothing, twice
    N("motor", w(45, "an electric") - .45),
    N("chamber", w(46, "california") - .5),           # 2014: a room with the air of Mars
    N("joy", w(46, "one of them") - .45),
    N("same", w(46, "if it could") - .45),
    N("lift1", w(47, "it lifted") - .5),              # and crashed
    N("steer", w(47, "so it could") - .45),
    N("mimi", w(48, "mimi") - .5),
    N("burma", w(48, "she grew") - .45),
    N("america", w(48, "when she was") - .4),
    N("notpossible", w(48, "a lot of") - .45),
    N("hand", w(49, "in the chamber") - .5),
    N("nohand", w(49, "on mars") - .4),
    N("fifteen", w(49, "a radio") - .45),             # the signal takes minutes
    N("toolate", w(49, "move the") - .45),
    N("balance", w(50, "so the") - .5),
    N("blink", w(50, "in one") - .45),                # 500 times a second
    N("phonechip", w(50, "it did that") - .45),
    N("ground21", w(51, "april") - .5),
    N("speech", w(51, "on earth") - .5),
    N("fast", w(52, "the blades") - .5),
    N("up39", w(52, "it lifted") - .5),
    N("waiting", w(52, "but on earth") - .5),
    N("firstpic", w(53, "then the") - .4),
    N("inair", w(53, "the helicopter was") - .45),
    N("tore", w(53, "mimi aung") - .45),
    N("flights", w(53, "the helicopter was", 2) - .45),
    N("closely", w(54, "look at it") - .5),
    N("batagain", w(54, "like the bat") - .4),
    N("cloth", w(54, "and under its") - .5),
    N("wing1903", w(54, "it comes from") - .5),
    N("page5", we(54, "1903") + .15),
]

P["c6"] = [
    N("open6", 0),                                    # one thing on the page is still open
    N("atlas6", w(55, "in canada") - .5),             # 2013: four giant rotors, half a football field
    N("pedal6", w(55, "he pedaled") - .45),
    N("slowbig", w(55, "big blades") - .5),
    N("roof6", w(56, "what if") - .5),                # hoped for
    N("taxis6", w(56, "the first") - .5),             # being tested
    N("notyet6", w(56, "but none") - .45),
    N("top6", w(56, "and maybe") - .5),               # maybe one day
    N("mask6", w(56, "bring") - .4),
    N("planets6", w(57, "the easiest") - .5),
    N("thick6", w(57, "the air") - .45),              # four times thicker
    N("weigh6", w(57, "and if") - .45),               # 70 pounds, 10 pounds
    N("dfly6", w(57, "in 2034") - .5),                # planned
    N("didhe6", w(58, "nobody") - .5),
    N("child6", w(58, "but maybe") - .45),
    N("glove6", w(58, "makes one") + .35),
    N("up6", we(58, "lets go") + .35),
    N("end6", w(60, "this is") - .75),
]
