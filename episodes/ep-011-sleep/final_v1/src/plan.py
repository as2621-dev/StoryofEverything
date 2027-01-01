"""The scenes and the sounds of ep-011 The Sleep, cut v1, part by part: where each one starts, by the words that are said. See lib.py."""
from lib import LENG, N, w, we
P, SFX = {}, {}
at = lambda ch, id: next(h["start"] for h in P[ch] if h["id"] == id)
INTRO = we(2, "night after night") + .12   # the channel intro, 4.4 s
P["c0"] = [
    N("scribe", 0),                                   # Egypt: a scribe reads his book of dreams; the good dream rises out of it: a window
    N("red", w(0, "but other") - .35),                # the book itself: black signs, then red ones
    N("cure", w(0, "for those") - .35),               # bread and herbs, beer, and the face
    N("nap", w(1, "america") - .5),                   # a laboratory in America: a young man in his video game, a voice from outside
    N("answer", w(1, "he answered") - .35),           # his eyes: left and right, one; left and right, two
    N("asleep", w(1, "and he was") - .4),             # and he sleeps on
    N("fromto", w(2, "how did we") - .4),             # from the bread to the bubble: more than 3,000 years
    N("onewindow", w(2, "and can that") - .4),        # a town at night, one window still lit
    N("intro", INTRO, wipe=.5, own=True),             # the channel intro
    N("nora", INTRO + 4.4, wipe=0),                   # Nora does not want to turn off the light
    N("stars", w(4, "tonight") - .4),                 # five questions, five stars over the roofs
    N("roadmap", w(5, "so the story") - .4),          # five chapters
]
P["c1"] = [
    N("card1", 0),
    N("temple", w(7, "who sends") - .45),             # Greece, 350 BC: sick people walk up to a temple at dusk
    N("hall", w(7, "they brought") - .35),            # the long hall: they lie down, the lamps go out, a dog, an empty place full of light
    N("euphanes", w(8, "one of them") - .4),          # the boy and the god in his dream
    N("morning", w(8, "in the morning") - .35),       # he walks out into the sun
    N("stone", w(9, "that is what") - .4),            # a stone tells it, and a hand still reads it
    N("temples", w(9, "but people") - .35),           # more than 300 temples
    N("aristotle", w(10, "one man") - .45),           # Aristotle and the dog that barks in its sleep
    N("thunder", w(11, "he noticed") - .4),           # a tiny sound grows into thunder
    N("dinner", w(12, "and where") - .4),             # something warm rises from dinner into the head
    N("wrong", w(13, "he was wrong") - .4),           # not dinner; but inside us
    N("lamps", w(13, "so how do you") - .35),         # oil lamp, candle, gas lamp, bulb: more than 2,000 years
    N("bed10", w(14, "ten o'clock") - .6),
]
P["c2"] = [
    N("card2", 0),
    N("lampheads", w(16, "does the") - .45),          # a lamp in every head; they click out
    N("stonehouse", w(17, "in the 1930s") - .45),     # near New York: the stone house at night
    N("wires", w(17, "a teenager") - .3),             # cut open: Henry in bed, the wires through the wall, his father behind it
    N("germany", w(18, "a doctor") - .4),             # Germany: a flat pad on a forehead, a spark, a pen that draws
    N("nobelief", w(18, "but most") - .35),           # and nobody believes it
    N("couch", w(19, "henry's father") - .4),         # a drum as long as a couch
    N("pens", w(20, "as long as") - .4),              # awake: small quick waves; asleep: the pens do not stop
    N("waves", w(21, "the waves") - .35),             # big and slow, like waves far out at sea
    N("sailboat", w(22, "once") - .4),                # the trick
    N("climb", w(22, "henry flew") - .3),
    N("fine", w(22, "the boat was") - .35),
    N("listen", w(22, "so even in") - .35),           # a part of us is listening
    N("twocards", w(23, "no the brain") - .4),        # the lamp stays on. The sun, or something inside?
    N("bed11", w(24, "eleven") - .6),
]
P["c3"] = [
    N("card3", 0),
    N("sunhouse", w(26, "who tells") - .45),          # the sun over a house; then down to where it never shines
    N("kentucky", w(27, "kentucky") - .5),            # two men go into a cave
    N("deep", w(27, "they lived") - .35),             # as deep as a ten-story building is tall; coats in June
    N("day28", w(28, "no sun") - .4),                 # an alarm clock, a day with 28 hours
    N("twomen", w(29, "the student's") - .4),         # one body follows, the other does not
    N("out32", w(30, "after thirty") - .4),           # 32 days; out into the sun; a clock inside us
    N("spot", w(31, "today") - .4),                   # a tiny spot behind the eyes, a few minutes late, set right by the morning
    N("station", w(31, "on the space") - .35),        # the sun comes up 16 times a day
    N("screen", w(31, "and a bright") - .35),         # a bright screen tells the clock that it is still day
    N("bed1", w(32, "one o'clock") - .6),
]
P["c4"] = [
    N("card4", 0),
    N("chicago", w(34, "when do we") - .45),          # Chicago, December 1951
    N("machine", w(34, "in a basement") - .35),       # the very old machine
    N("dad", w(35, "the boy liked") - .4),            # time with his dad
    N("jump", w(35, "he got wires") - .35),           # he looks left, right, up and down, and the pens jump along
    N("pretzels", w(35, "then the light") - .35),     # coffee and pretzels
    N("swing", w(36, "hours later") - .4),            # the pens begin to swing
    N("look", w(36, "he must be") - .3),              # he goes in to look: fast asleep
    N("broken", w(36, "was the old") - .35),
    N("really", w(37, "it was not") - .4),            # the eyes really move
    N("longago", w(37, "for thousands") - .35),       # a child by the fire, the dog that runs
    N("many", w(38, "eugene tried") - .4),            # many people, several times a night, and a dream each time
    N("tomato", w(39, "later") - .4),                 # left and right: a tomato fight
    N("basket", w(39, "another sleeper's") - .35),    # up and down: a hoop
    N("still", w(40, "you can throw") - .4),          # the arm lies still
    N("outside", w(41, "so now") - .4),               # most likely dreaming; all you can do is wake them up
    N("bed3", w(42, "three o'clock") - .6),           # Nora's dream
    N("again", w(42, "she wakes up") - .3),           # toy whale, lamp; the next night the shadow is back
]
P["c5"] = [
    N("card5", 0),
    N("windows25", w(44, "can we") - .45),            # one grown-up in twenty-five, and some children
    N("habit", w(45, "a bad dream") - .4),            # a path that gets deeper; a new one beside it
    N("newmexico", w(45, "in 1987") - .35),
    N("monster", w(46, "in bright") - .4),            # small as an ant, and blown away
    N("picture", w(46, "then close") - .35),          # a few minutes every day; nine months later
    N("table", w(47, "the next day") - .4),           # Nora draws the shadow, and it is the whale
    N("hang", w(47, "hangs it") - .3),
    N("dark", w(48, "but at night") - .4),            # she cannot look at it at night; but a part of us listens
    N("icecream", w(49, "when you hear") - .4),
    N("geneva", w(49, "doctors in") - .35),           # one chord on a piano
    N("thirtysix", w(49, "thirty six") - .35),        # half of them hear it
    N("headband", w(50, "at night") - .4),            # the headband reads, waits, and plays the chord
    N("twoweeks", w(51, "two weeks") - .4),
    N("help", w(52, "and what if") - .4),             # can you call for help?
    N("rest", w(53, "your arms") - .4),               # arms and legs rest, the eyes do not
    N("nov26", w(54, "in november") - .4),            # November 2026: a woman knows that she is dreaming
    N("signal", w(54, "she had learned") - .35),      # left, right, left, right
    N("callhelp", w(54, "but the scientists") - .3),
    N("sec34", w(55, "thirty four") - .4),
    N("window", w(56, "as far as") - .4),             # the old book, the window; and now, somebody did
    N("parents", w(57, "you do not") - .45),
    N("bed3b", w(58, "and then") - .6),               # the shadow comes over the roofs again
    N("whale", w(59, "this time") - .35),             # it is her whale
]
P["c6"] = [
    N("bed7", 0),                                     # the sun sets Nora's clock
    N("grow", w(61, "one question") - .45),           # why do we sleep at all?
    N("noagree", w(61, "but scientists") - .35),
    N("mars", w(62, "whatever") - .4),                # a day that is forty minutes longer
    N("desk", w(62, "so in 2012") - .35),
    N("breakfast", w(63, "his wife") - .4),           # breakfast at three in the afternoon
    N("bowling", w(63, "and they went") - .35),       # bowling at four in the morning
    N("sister", w(64, "the oldest") - .4),            # a clock that does not want to follow
    N("maybe", w(65, "and maybe") - .45),             # choose your dream
    N("marsnight", w(66, "mars some") - .5),          # a whale swims by
    N("end", w(67, "this is") - .9),                  # the channel
]
from sounds import sounds   # noqa: E402  (needs P)
SFX.update(sounds(P))
