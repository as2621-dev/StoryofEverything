"""The scenes of cut v2, part by part: where each one starts, by the words that are said. See lib6.py."""
import pathlib
import lib6
from lib6 import N, w0 as w, we0 as we  # the scenes start where they did in cut v2
P, SFX = {}, {}
P["c0"] = [
    N("arrive", 0),                                   # the train, the phone, the dot, sixteen feet
    N("far", w(1, "That dot") - .3),                  # 12,500 miles; the eyes; they only send
    N("years", w(3, "So how does") - .35),            # three hundred years; four ways to tell the time
    N("roadmap", w(4, "The story") - .4),
]
P["c1"] = [
    N("card1", 0),
    N("pole", w(6, "Three hundred") - .7),            # a night at sea; the sky turns round one star
    N("northpole", w(6, "It stands") - .35),          # above the North Pole; at the Pole, at the equator, in between
    N("samesky", w(7, "How far east") - .4),          # the Earth turns under one star: two ships, one sky
    N("marks", w(8, "So sailors") - .4, src="cabin"),   # cut v3: a sailor at the map in the ship's cabin
    N("sail", w(8, "say you") - .35),                 # cut v3: seen at sea: out of the port, west, a day and a night, the log line, twenty-four hours of five miles
    N("leave", w(8, "so you draw") - .45, src="marks"),   # one day at sea is one line and one mark; from the mark, the way to the port
    N("drift", w(9, "But the sea") - .4, wipe=0, src="marks"),   # the sea pushes; the mistakes add up
    N("fleet", w(10, "In October") - .5),             # 1707: a fleet on its way home
    N("gale", w(10, "for days") - .35),               # cut v3: clouds close over the sun and over the stars
    N("believe", w(10, "the officers") - .5),         # cut v3: where they thought they were, and where they were
    N("wreck", w(11, "Because of") - .5),
    N("prize", w(12, "Seven years") - .5, src="britain"),   # cut v3: 1707 to 1714; Britain, its name and its flag
    N("promise", w(12, "promised") + .02, src="prize"),   # up to twenty thousand pounds; the bench of a carpenter
]
P["c2"] = [
    N("card2", 0),
    N("harrison", w(14, "His name") - .7),            # the workshop, the man and his first sea clock
    N("noon", w(15, "So how can") - .4),              # the sun reaches home first; the clock goes along
    N("three", w(16, "Now look") - .35),              # three hours, an eighth of the way round
    N("minute", w(17, "But it has") - .3),            # one minute, seventeen miles
    N("roll", w(17, "and the best") - .3),            # the pendulum and the springs
    N("watch", w(18, "Harrison kept") - .5),          # 1759: the fourth sea clock
    N("barbados", w(18, "In 1764") - .35),            # 47 days, 39 seconds, ten miles
    N("cloudy", w(19, "But the watch") - .5),
]
P["c3"] = [
    N("card3", 0),
    N("eiffel", w(21, "In 1910") - .7),               # the right time under any cloud; the place is still a question
    N("howfar", w(22, "A radio signal") - .4),
    N("thunder", w(22, "It works") - .2),             # the lightning, five seconds, the thunder, a mile
    N("radiofast", w(23, "A radio signal") - .4),     # a thousand feet in a millionth of a second
    N("loran", w(24, "In the Second") - .4),          # two stations, one gap, one curved line; then the second line
    N("weather", w(25, "It worked") - .5),            # rain, day, night; a few miles
    N("cover", w(25, "By the end") - .3),             # seventy stations; then the side with only water
    N("tilt", w(26, "Where do") - .35),               # up to the sky
]
P["c4"] = [
    N("card4", 0),
    N("sputnik", w(28, "In October") - .7),           # the first satellite, and its beep
    N("lunch", w(28, "The next Monday") - .4),        # everybody talks; the radio stands on its shelf
    N("wire", w(29, "So two") - .5),                  # two physicists, a radio, two feet of wire
    N("pass", w(30, "While") - .4),                   # a little higher, a little lower
    N("engine", w(30, "You hear") - .4),              # the fire engine
    N("closer", w(30, "The closer") - .4),            # near and far
    N("path", w(30, "From that") - .4),               # the whole path from one drop
    N("door", w(31, "The next March") - .5),
    N("flip", w(31, "They knew") - .4),               # the other way round
    N("sub", w(32, "They could") - .4),
    N("transit", w(32, "By 1964") - .4),              # only listen; six hundred feet
    N("wait", w(33, "But you could") - .5),           # an hour; a ship can wait, a plane cannot
    N("many", w(33, "What would") - .35),             # at any moment, anywhere
]
P["c5"] = [
    N("card5", 0),
    N("thirty", w(35, "In 1973") - .7),               # thirty satellites, at least four above you
    N("clocks", w(36, "Each satellite") - .4),        # a very good clock; slightly slow before launch
    N("slips", w(36, "And each") - .3),               # where it is, what time it is
    N("late", w(37, "The signal") - .35),             # a fifteenth of a second; late like thunder; how far
    N("circles", w(38, "On the map") - .4),           # three circles, one point; the cheap clock; the phone moves its clock
    N("four", w(41, "The map is") - .45),             # four things, four satellites
    N("nobody", w(42, "Nobody") - .4),
    N("blur", w(43, "Until the") - .5),               # a football field, sixty feet, sixteen feet
    N("why", w(44, "So why") - .45),
]
P["c6"] = [
    N("call", 0),                                     # nine one one: the ambulance comes to the dot
    N("landing", w(45, "In bad weather") - .4),       # down through the clouds to 200 feet
    N("time", w(46, "The satellites") - .5),          # they also give out the time
    N("house", w(47, "What do") - .5),                # 16 feet: which house
    N("blind", w(47, "At three") - .4),               # 3 feet: the door
    N("newsats", w(48, "And now") - .5),              # inches? October 2026: Xona's six low satellites
    N("strong", w(48, "The company") - .4),           # what the company says; no phone uses them yet
    N("lane", w(49, "With a dot") - .4),              # a dot that small: the lane
    N("tractor", w(50, "Some machines") - .4),        # a station on the ground; an inch or two
    N("plow", w(50, "In Alaska") - .4),
    N("fault", w(51, "You can even") - .4),           # California moves
    N("gate", w(52, "The new") - .4),                 # the new satellites could bring it to your phone
    N("doors", w(52, "or an ambulance") - .3),
    N("leave", w(53, "And the") - .5),
    N("lander", w(53, "In March") - .4),
    N("end", w(55, "Three hundred") - .6),            # the sailor, the star, the Moon, the dot; the dot opens into the channel's logo
]


w, we = lib6.w, lib6.we  # from here on: the words where the voice really starts them
# ---------------------------------------------------------------- the sounds: (time, name, dB, note[, length]). Times come from the words, as the scenes' do.
# One sound means one thing: the blue dot always lands with the same pop, a label with a soft click, a number that matters with a stamp.
at = lambda ch, id: next(h["start"] for h in P[ch] if h["id"] == id)
tag = lambda t, note, g=-12: (t, "ui_click_soft", g, note)
dot = lambda t, note, g=-9: (t, "ui_pop", g, note)
num = lambda t, note, g=-8: (t, "stamp", g, note)
turn = lambda t, note, g=-10: (t, "paper_slide", g, note)
card = lambda p, name: [turn(.32, "chapter card", -8), tag(w(p, "chapter"), "chapter"), num(w(p, name), name, -10)]
run = lambda t, n, step, name, g, note: [(t + i * step, name, g - (i % 3), note) for i in range(n)]

SFX["c0"] = [
    (.05, "rumble", -13, "the train rolls in", 2.4), (1.75, "hiss", -15, "the doors"), tag(2.15, "she steps out", -15),
    (w(0, "take out your phone") - .05, "ui_whoosh_short", -12, "the phone comes up"), dot(w(0, "blue dot"), "the blue dot lands"),
    (w(0, "under open sky") - .15, "ui_whoosh", -13, "the map comes closer"), tag(w(0, "sixteen feet") - .1, "the measuring line"), num(w(0, "sixteen feet") + .15, "16 feet"),
    (w(0, "the length of a car"), "thud", -12, "one car long"),
    (at("c0", "far"), "ui_whoosh_cinematic", -12, "out to the satellites"), *run(w(1, "gps satellites") - .3, 7, .09, "glass_clink", -19, "a satellite"),
    (w(1, "twelve and") - .1, "ui_whoosh_short", -14, "the ruler goes up"), num(w(1, "thousand"), "12,500 miles"), tag(w(1, "the other side"), "the other side of the world"),
    tag(w(1, "looking down"), "the eyes open", -11), tag(w(1, "looking down") + .12, "the eyes open", -14), (w(2, "they are not"), "thud", -13, "the eyes shut"),
    (w(2, "your phone is there") - .1, "ui_whoosh_short", -14, "the phone"), dot(w(2, "your phone is there") + .25, "its dot", -12),
    (w(2, "only send") - .1, "radio_ping", -12, "they send"), tag(w(2, "only send") + .1, "only send"), (w(2, "only send") + .95, "radio_ping", -15, "they send"),
    tag(w(2, "only listens") + .05, "only listens"), (w(2, "only listens") + .5, "radio_ping", -17, "it listens"),
    turn(at("c0", "years") + .05, "the map"), dot(w(3, "how does your phone"), "the dot", -12), (w(3, "about three hundred") - .1, "ui_whoosh", -12, "back three hundred years"),
    num(w(3, "years"), "300 years", -9), dot(w(3, "that dot"), "that dot"),
    *[(w(3, "almost every step") - .02 + i * (we(3, "telling the time better") - .95 - w(3, "almost every step") + .05) / 3, "ui_pop", -14 - i * .5, k) for i, k in enumerate(["the hourglass", "the tall clock", "the watch", "the clock in space"])],
    (w(3, "step"), "clock_tick", -11, "they tick", 2.4),
    *run(at("c0", "roadmap") + .12, 5, .09, "paper_slide", -14, "five covers"), tag(w(4, "five"), "Five chapters"),
    (w(4, "the star") + .05, "glass_clink", -13, "chapter one, the star"), (w(4, "the clock"), "clock_tick", -8, "chapter two, the clock", 1.1), (w(4, "the radio") + .1, "radio_ping", -11, "chapter three, the radio"),
    (w(4, "the satellite") + .1, "sputnik_beep", -15, "chapter four, the satellite"), dot(w(4, "the dot") + .1, "chapter five, the dot", -8),
]
SFX["c1"] = [
    *card(5, "the star"),
    (at("c1", "pole") + .05, "waves", -12, "the sea at night", 11.0), (at("c1", "pole") + 2.2, "ship_creak", -14, "the ship", 2.1), (at("c1", "pole") + 6.4, "ship_creak", -16, "the ship", 2.1),
    (w(6, "one star") - .1, "glass_clink", -14, "one star stays"), tag(w(6, "pole star"), "the Pole Star"),
    (at("c1", "northpole") + .05, "ui_whoosh", -12, "up to the north pole"), (w(6, "directly above"), "ui_whoosh_short", -14, "straight up"), tag(w(6, "north pole"), "North Pole"),
    tag(w(6, "at the pole"), "a sailor at the pole", -13), tag(w(6, "at the equator"), "a sailor at the equator", -13), (w(6, "it sits"), "glass_clink", -17, "the star on the horizon"),
    (w(6, "in between"), "ui_whoosh_short", -14, "in between"), tag(w(6, "the higher"), "higher", -14), tag(w(6, "the further"), "further north", -12),
    (at("c1", "samesky") + .05, "ui_whoosh", -13, "the turning Earth"), tag(w(7, "how far east") + .15, "east", -13), tag(w(7, "or west") + .1, "west", -13), (w(7, "a ship near europe") - .25, "ui_whoosh_short", -14, "a ship"), tag(w(7, "near europe") + .3, "near Europe"), (w(7, "a bright star"), "glass_clink", -13, "one star"),
    (w(7, "the earth keeps") + .3, "ui_whoosh_cinematic", -13, "the Earth turns"), (w(7, "the earth keeps") + .3, "clock_tick", -9, "four hours", 4.0), num(w(7, "four hours"), "4 hours later", -11), tag(w(7, "near america") + .1, "near America"), (w(7, "right above it", 2), "glass_clink", -13, "the same star"),
    (w(7, "three thousand") - .1, "ui_whoosh_short", -14, "between them"), num(w(7, "three thousand") + .15, "3,000 miles", -9), turn(w(7, "they have both") - .7, "two skies"), (w(7, "exactly") - .1, "paper_rustle", -11, "one sky is lifted", 1.4), (w(7, "the same sky") + .35, "glass_clink", -12, "it fits"), *run(w(7, "which side"), 2, .25, "thud", -13, "which side?"),
    turn(at("c1", "marks") + .05, "the map"), tag(w(8, "leave port"), "Lisbon"), turn(w(8, "west") - .55, "the crew's sum", -12), tag(w(8, "west"), "west", -10), tag(w(8, "for a day"), "a day", -10), tag(w(8, "five miles"), "five miles an hour", -10), num(w(8, "a hundred and twenty"), "120 miles"),
    (w(8, "draw a line") + .35, "quill", -7, "the line", 2.4), tag(w(8, "a hundred and twenty", 2), "120 miles", -13), (w(8, "a mark") - .05, "quill", -8, "the mark", .6), (w(8, "that mark is"), "waves", -16, "the ship is there", 1.8),
    (w(8, "now draw") - .1, "ui_whoosh", -13, "the whole ocean"), (w(8, "from there"), "quill", -10, "the line to the port", 1.6), tag(w(8, "the port you want") + .1, "Barbados"), (w(8, "which way to steer") - .1, "ui_whoosh_short", -13, "the compass"),
    (w(8, "the next day") - .25, "ui_whoosh", -13, "back to the ship"), *run(w(8, "do it all"), 3, .28, "ui_click_soft", -11, "the sum again"), num(w(8, "starting from") - .1, "120 miles again", -11), (w(8, "starting from"), "quill", -9, "the next line", 1.1), (w(8, "the mark"), "quill", -9, "the next mark", .6),
    (at("c1", "drift") + .1, "waves", -9, "the sea moves", 19.5), (w(9, "sideways") - .3, "ui_whoosh_short", -13, "it pushes"), (w(9, "each mark"), "quill", -10, "a mark", .6), (w(9, "a little wrong"), "thud", -12, "a little wrong"), (w(9, "the next one") + .2, "quill", -10, "and the next", 1.1),
    (w(9, "mistakes") - .3, "clock_tick", -9, "day after day", 3.0), (w(9, "a long way") - .1, "ui_whoosh", -12, "the gap"), tag(w(9, "the ship could") + .45, "the ship is here", -11), tag(w(9, "where the map") + .3, "the map says here", -11),
    (at("c1", "fleet") + .05, "ui_whoosh", -12, "to 1707"), (at("c1", "fleet") + .3, "waves", -14, "the open sea", 20.0), (w(10, "a british fleet"), "ship_creak", -13, "the fleet", 2.1), tag(w(10, "the mediterranean"), "from the Mediterranean", -13),
    (w(10, "bad weather") - .3, "storm", -12, "bad weather", 4.2), (w(10, "the sun"), "ui_whoosh_short", -15, "the sun goes"), (w(10, "the stars"), "ui_whoosh_short", -15, "the stars go"),
    tag(w(10, "off brittany"), "where they thought they were", -11), (w(11, "they were wrong"), "thud", -8, "wrong"), num(w(11, "a hundred miles") + .1, "100 miles"), dot(w(11, "the isles") + .1, "where they were"), tag(w(11, "the isles") + .2, "the Isles of Scilly", -11), tag(w(11, "of england"), "England", -15),
    (at("c1", "wreck") - .1, "storm", -5, "the storm at night", 6.4), (w(11, "hit the") - .05, "rumble", -5, "the rocks", 2.6), (w(11, "hit the"), "thud", -3, "she strikes"), (w(11, "the rocks") + .1, "splash", -8, "the sea comes in"),
    (w(11, "the rocks") + .5, "ship_creak", -8, "the hull", 2.0), (w(11, "more than"), "ui_impact_bass_1", -11, "more than 1,300 men"),
    turn(at("c1", "prize") + .1, "the harbor wall", -12), (w(12, "promised") - .35, "paper_slide", -8, "the notice"), (w(12, "a fortune"), "coins", -11, "a fortune"), (w(12, "to anyone"), "crowd_cheer", -24, "people read it", 3.2), tag(w(12, "east"), "east", -12), tag(w(12, "or west") + .1, "west", -12), num(w(12, "twenty thousand"), "20,000 pounds", -7),
    turn(w(12, "the man who") - .1, "the workshop", -9), (w(12, "a carpenter") - .05, "thud", -13, "the bench"),
]
SFX["c2"] = [
    *card(13, "the clock"),
    turn(at("c2", "harrison") + .05, "the workshop"), num(w(14, "john harrison"), "John Harrison", -10), tag(w(14, "to make clocks"), "clocks", -13), turn(w(14, "his first") - .1, "his first sea clock", -8), (w(14, "his first") + .2, "clock_tick", -7, "it runs", 2.6),
    (at("c2", "noon") + .05, "ui_whoosh", -12, "the turning earth"), (w(15, "a clock"), "clock_tick", -9, "a clock", 1.6), (w(15, "the sun"), "glass_clink", -16, "the sun"), tag(w(15, "the east first"), "the east first", -13), (w(15, "the further west"), "ui_whoosh_short", -14, "further west"), tag(w(15, "later noon"), "later noon", -12),
    turn(w(15, "take a clock") - .1, "take a clock along", -11), (w(15, "keeps the time") - .1, "clock_tick", -9, "home time", 1.8), (w(15, "at sea") - .1, "waves", -14, "out at sea", 3.6), (w(15, "its highest"), "glass_clink", -13, "the sun at its highest"), num(w(15, "noon where you are"), "noon where you are", -11),
    turn(at("c2", "three") + .05, "the clock's face"), (w(16, "three in the") - .2, "clock_tick", -9, "three at home", 1.9), tag(w(16, "three in the"), "3 o'clock at home"), num(w(16, "three hours behind"), "3 hours", -11), tag(w(16, "twenty"), "24 hours", -12), num(w(16, "an eighth"), "an eighth of a day", -10),
    (w(16, "so you are") - .1, "ui_whoosh", -13, "round the world"), dot(w(16, "the way around"), "where you are"),
    (at("c2", "minute") + .1, "clock_tick", -6, "the seconds", 3.4), tag(w(17, "one minute"), "1 minute", -11), (w(17, "wrong"), "thud", -13, "wrong"), (w(17, "put you") - .1, "ui_whoosh_short", -13, "off you go"), num(w(17, "seventeen miles"), "17 miles"),
    (at("c2", "roll") + .05, "waves", -11, "the sea rolls", 9.2), (at("c2", "roll") + .5, "ship_creak", -9, "the ship rolls", 2.1), tag(w(17, "a pendulum"), "a pendulum", -12), (w(17, "a pendulum"), "clock_tick", -9, "it loses the beat", 1.4), (w(17, "that rolls") - .2, "ship_creak", -9, "the ship rolls", 1.4),
    turn(w(17, "harrison's") - .1, "Harrison's clock", -11), (w(17, "springs") - .1, "ui_pop", -14, "springs"), (w(17, "springs") + .1, "clock_tick", -7, "it keeps the beat", 2.0),
    turn(at("c2", "watch") + .05, "the workshop"), tag(w(18, "fourth"), "the fourth", -13), num(w(18, "1759"), "1759", -10), (w(18, "1759") + .3, "clock_tick", -4, "the watch, five beats a second", 2.7), (w(18, "a big pocket"), "glass_clink", -14, "the glass"),
    (at("c2", "barbados") + .05, "ui_whoosh", -12, "across the Atlantic"), (at("c2", "barbados") + .4, "waves", -14, "the voyage", 5.4), tag(w(18, "barbados"), "Barbados"), tag(w(18, "forty"), "47 days", -12), num(w(18, "thirty"), "39 seconds", -9),
    num(w(18, "about ten miles"), "10 miles"), tag(w(18, "the prize"), "what the prize asked for", -12), tag(w(18, "a hundred miles") + .15, "100 miles", -12), (w(18, "had become") - .1, "ui_whoosh_short", -11, "the circle shrinks"), dot(w(18, "become ten") + .3, "ten"),
    (at("c2", "cloudy") + .05, "ui_whoosh", -13, "back on deck"), (at("c2", "cloudy") + .3, "waves", -14, "a grey sea", 8.0), tag(w(19, "the sun"), "the sun", -14), tag(w(19, "or a star"), "or a star", -14), (w(19, "what do you do") - .4, "storm", -14, "cloud", 3.6),
]
SFX["c3"] = [
    *card(20, "the radio"),
    (at("c3", "eiffel") + .05, "ui_whoosh", -12, "Paris"), tag(w(21, "the eiffel tower"), "the Eiffel Tower", -13), (w(21, "send out") - .1, "telegraph_run", -10, "the time, by radio", 2.0), (w(21, "send out") + .3, "radio_ping", -13, "the waves go out"),
    (w(21, "any clock"), "clock_tick", -9, "a clock slips", 2.2), turn(w(21, "now a ship") - .1, "the ship", -12), (w(21, "now a ship"), "waves", -14, "far out at sea", 5.2), (w(21, "hear the right"), "telegraph_run", -13, "she hears it", 1.6), (w(21, "set its clock") + .1, "key_down", -9, "the clock is set"), (w(21, "set its clock") + .5, "clock_tick", -10, "right again", 1.4),
    (w(21, "its place") - .1, "ui_whoosh_short", -14, "but where?"), tag(w(21, "the sun or"), "the sun", -14), (w(21, "a star"), "glass_clink", -15, "a star"),
    turn(at("c3", "howfar") + .05, "the sea from above"), (w(22, "a radio signal"), "radio_ping", -13, "a signal"), tag(w(22, "how far"), "how far?", -11),
    (at("c3", "thunder") + .05, "storm", -13, "rain", 8.4), (w(22, "the lightning"), "spark", -8, "the lightning"), *run(w(22, "count the"), 5, .42, "ui_click_soft", -10, "one second"),
    (w(22, "the thunder"), "rumble", -3, "the thunder", 4.0), num(w(22, "five seconds") + .1, "5 seconds", -10), num(w(22, "a mile"), "1 mile"),
    (at("c3", "radiofast") + .05, "ui_whoosh_short", -12, "to the radio"), (w(23, "much faster") - .1, "ui_whoosh", -9, "much faster"), num(w(23, "a thousand"), "1,000 feet"), tag(w(23, "a millionth"), "a millionth of a second", -11), tag(w(23, "measure"), "measure", -13), tag(w(23, "late"), "how late", -13),
    (w(23, "how far") - .1, "ui_whoosh_short", -13, "how far"), num(w(23, "has come"), "the distance", -11),
    turn(at("c3", "loran") + .05, "the coast"), tag(w(24, "mit"), "MIT"), tag(w(24, "boston") - .1, "Boston", -13), num(w(24, "loran"), "LORAN", -9), *run(w(24, "two stations"), 2, .22, "thud", -13, "a station"),
    (w(24, "sent out"), "radio_ping", -11, "both send"), (w(24, "sent out") + .2, "radio_ping", -13, "both send"), tag(w(24, "one arrived"), "the first signal", -11), tag(w(24, "the other"), "the second signal", -11), (w(24, "one curved") - .1, "quill", -10, "a line on the map", 1.5),
    (w(24, "that gap"), "ui_whoosh_short", -15, "the gap"), tag(w(24, "somewhere"), "the ship, somewhere on it", -13), *run(w(24, "second pair") - .1, 2, .2, "thud", -13, "a station"), (w(24, "gave a"), "radio_ping", -13, "the second pair"), (w(24, "second line") - .1, "quill", -10, "the second line", 1.5),
    dot(w(24, "crossed"), "where the lines cross", -8),
    (at("c3", "weather") + .05, "storm", -7, "any weather", 5.4), tag(w(25, "by day"), "by day", -13), (w(25, "by night") - .1, "ui_whoosh_short", -14, "by night"), num(w(25, "a few miles"), "a few miles", -9),
    (at("c3", "cover") + .05, "ui_whoosh", -12, "the world"), *run(w(25, "about seventy") - .05, 10, .11, "ui_pop", -18, "a station"), tag(w(25, "about seventy") + .1, "70 stations", -11), (w(25, "covered"), "radio_ping", -14, "covered"), num(w(25, "a third"), "a third of the earth", -9), tag(w(25, "at night"), "at night", -14),
    (w(26, "on land"), "thud", -13, "a station stands on land"), (w(26, "most of") - .2, "waves", -13, "most of it is water", 2.4),
    (at("c3", "tilt") + .05, "ui_whoosh_short", -13, "where, then?"), (w(26, "do you put"), "thud", -13, "a station"), (w(26, "so that") - .1, "ui_whoosh_cinematic", -11, "up"), (w(26, "hear it"), "radio_ping", -13, "the whole world"),
]
SFX["c4"] = [
    *card(27, "the satellite"),
    (at("c4", "sputnik") + .1, "rumble", -8, "the rocket", 4.6), (w(28, "put the first") - .2, "ui_whoosh_cinematic", -9, "into space"), num(w(28, "sputnik"), "Sputnik", -10), (w(28, "beeped"), "sputnik_beep", -8, "it beeped"),
    turn(at("c4", "lunch") + .05, "the lunch table"), (w(28, "a laboratory"), "mug", -13, "a cup goes down"), tag(w(28, "maryland"), "Maryland", -14), (w(28, "over lunch"), "glass_clink", -15, "over lunch"), tag(w(28, "nobody there"), "nobody had tried", -13),
    turn(at("c4", "wire") + .05, "the radio room"), tag(w(29, "william"), "William Guier"), tag(w(29, "george"), "George Weiffenbach"), (w(29, "a good radio"), "thud", -11, "the radio"), (w(29, "two feet") - .1, "ui_whoosh_short", -13, "two feet of wire"), (w(29, "wire"), "spark", -17, "the wire goes in"), (w(29, "beep"), "sputnik_beep", -8, "they catch it"),
    turn(at("c4", "pass") + .05, "it comes over", -12), (w(30, "when it") - 3.15, "sputnik_pass", -5, "the beep falls as it passes", 6.0), tag(w(30, "higher"), "higher", -14), tag(w(30, "lower"), "lower", -14),
    (w(30, "past you") - 2.2, "engine_pass", -4, "a fire engine passes", 3.4),
    turn(at("c4", "closer") + .05, "near and far", -12), (w(30, "the closer") - .1, "ui_whoosh_short", -14, "far away"), (w(30, "suddenly") - .2, "ui_whoosh", -13, "close by"), tag(w(30, "sound drops"), "it drops at once", -11),
    (at("c4", "path") + .05, "quill", -11, "the curve", 1.6), tag(w(30, "that drop"), "that drop", -12), (w(30, "whole path") - .1, "ui_whoosh", -12, "the whole path"), (w(30, "the earth"), "glass_clink", -15, "round the earth"),
    turn(at("c4", "door") + .05, "the corridor"), (w(31, "called them") - .2, "march", -12, "they come in", 1.5), (w(31, "close the door") + .35, "thud", -3, "the door shuts"),
    turn(at("c4", "flip") + .05, "the drawing", -12), dot(w(31, "where they were"), "where they were"), (w(31, "the satellite"), "glass_clink", -13, "the satellite"), (w(31, "the other way") + .1, "ui_whoosh", -8, "the drawing turns round"), (w(31, "the satellite is"), "glass_clink", -13, "the satellite is known"), dot(w(31, "where you are"), "where you are"),
    (at("c4", "sub") + .05, "deep_sea", -8, "under the sea", 7.8), tag(w(32, "missile submarines"), "a missile submarine", -12), tag(w(32, "where they were"), "where am I?", -13), (w(32, "without giving"), "radio_ping", -19, "without a sound"),
    (at("c4", "transit") + .05, "ui_whoosh", -12, "up to orbit"), *run(w(32, "its own satellites"), 4, .14, "glass_clink", -15, "a navy satellite"), num(w(32, "transit"), "Transit", -9), (w(32, "to listen") - .1, "radio_ping", -12, "she listens"), dot(w(32, "it knew") + .1, "her place"), num(w(32, "six hundred"), "600 feet"),
    turn(at("c4", "wait") + .05, "waiting"), (w(33, "wait an hour") - .1, "clock_tick", -8, "an hour or more", 2.4), (w(33, "come over"), "radio_ping", -14, "it comes over"), (w(33, "a ship can") - .1, "waves", -14, "a ship can wait", 2.4), (w(33, "a plane") - .1, "ui_whoosh", -9, "a plane"), (w(33, "cannot"), "thud", -10, "cannot"),
    (at("c4", "many") + .05, "ui_whoosh", -13, "the whole earth"), dot(w(33, "where you are"), "a dot"), *run(w(33, "any moment"), 5, .09, "ui_pop", -14, "a dot"), *run(w(33, "anywhere"), 7, .08, "ui_pop", -15, "a dot"),
]
SFX["c5"] = [
    *card(34, "the dot"),
    (at("c5", "thirty") + .05, "ui_whoosh_cinematic", -11, "back to space"), num(w(35, "gps"), "GPS", -9), *run(w(35, "gps") + .1, 5, .08, "ui_pop", -15, "a question becomes a dot"), (w(35, "today") - .3, "ui_whoosh_short", -14, "today"), *run(w(35, "today") + .4, 10, .085, "glass_clink", -19, "a satellite"), num(w(35, "about thirty"), "about 30", -9),
    *run(w(35, "at least four"), 4, .1, "radio_ping", -15, "four of them"), tag(w(35, "at least four") + .05, "4"), dot(w(35, "above you"), "above you", -11), *run(w(35, "almost anywhere"), 4, .1, "ui_pop", -16, "anywhere"),
    turn(at("c5", "clocks") + .05, "the clock inside"), (w(36, "good clock") - .3, "clock_tick", -6, "a very good clock", 3.2), tag(w(36, "slightly faster"), "faster up there", -11), (w(36, "are set") - .1, "key_down", -9, "set back"), tag(w(36, "slightly slow"), "slow, before launch", -12), (w(36, "before launch"), "ui_whoosh", -12, "launch"),
    (at("c5", "slips") + .05, "ui_whoosh_short", -13, "the satellite"), (w(36, "each satellite sends") + .3, "radio_ping", -13, "it sends"), *run(w(36, "two things") - .5, 6, .42, "paper_rustle", -17, "a slip"), tag(w(36, "where it is"), "where it is", -10), tag(w(36, "what time"), "what time it is", -10), (w(36, "what time") + .1, "clock_tick", -10, "what time it is", 1.3),
    (at("c5", "late") + .05, "ui_whoosh", -13, "the slip falls"), num(w(37, "a fifteenth"), "1/15 of a second", -9), tag(w(37, "blink"), "a blink", -9), tag(w(37, "blink") + .14, "a blink", -12), turn(w(37, "the time in") - .1, "the slip is read", -13), (w(37, "always a") - .1, "clock_tick", -9, "a little late", 1.7),
    (w(37, "thunder"), "rumble", -7, "like the thunder", 3.0), tag(w(37, "how late"), "how late", -11), (w(37, "how far") - .1, "ui_whoosh_short", -13, "how far"), num(w(37, "away"), "how far away", -11),
    turn(at("c5", "circles") + .05, "the map"), (w(38, "one satellite"), "radio_ping", -13, "one satellite"), (w(38, "a circle") - .15, "ui_whoosh_short", -12, "a circle"), (w(38, "a second one"), "radio_ping", -13, "a second one"), (w(38, "a second one") + .3, "ui_whoosh_short", -13, "a circle"), *run(w(38, "two places"), 2, .16, "ui_click_soft", -10, "a crossing"),
    (w(38, "a third one"), "radio_ping", -13, "a third one"), (w(38, "a third one") + .3, "ui_whoosh_short", -13, "a circle"), dot(w(38, "leaves one") + .2, "one place"),
    turn(w(39, "knows the exact") - .5, "the phone's clock", -12), (w(39, "the clock in"), "clock_tick", -9, "a cheap clock", 2.4), tag(w(39, "a cheap"), "cheap", -13), tag(w(39, "a thousandth"), "1/1000 of a second", -11), (w(39, "every distance") - .1, "ui_whoosh", -11, "every circle grows"), num(w(39, "a hundred"), "186 miles", -8), (w(39, "miss each"), "thud", -11, "they miss"),
    tag(w(40, "forward"), "forward", -11), tag(w(40, "back"), "back", -11), (w(40, "grow"), "ui_whoosh_short", -13, "grow"), (w(40, "shrink"), "ui_whoosh_short", -13, "shrink"), (w(40, "meet") - .1, "ui_whoosh_short", -12, "together"), dot(w(40, "one point"), "one point", -7), tag(w(40, "is you"), "you", -11),
    turn(at("c5", "four") + .05, "the flat map", -11), (w(41, "is not"), "ui_whoosh", -11, "the ground rises"), tag(w(41, "how far north"), "north", -11), tag(w(41, "how far east"), "east", -11), tag(w(41, "how high"), "high", -11), tag(w(41, "the exact time"), "time", -11), (w(41, "the exact time"), "clock_tick", -10, "time", 1.2), *run(w(41, "four satellites") - .1, 4, .11, "radio_ping", -15, "four satellites"), num(w(41, "four satellites"), "4 satellites"),
    turn(at("c5", "nobody") + .05, "the phone", -12), tag(w(42, "your phone"), "your phone", -13), dot(w(42, "the dot"), "the dot"), (w(42, "by listening"), "radio_ping", -13, "by listening"),
    (at("c5", "blur") + .05, "ui_whoosh", -13, "the year 2000"), (w(43, "worse on"), "ui_whoosh", -10, "made worse on purpose"), (w(43, "just after") - .1, "clock_tick", -7, "to midnight", 2.9), num(w(43, "midnight"), "midnight", -11), (w(43, "it stopped"), "key_up", -7, "switched off"),
    tag(w(43, "a football"), "a football field", -11), (w(43, "to about sixty") - .05, "ui_whoosh_short", -8, "the dot shrinks"), num(w(43, "sixty feet"), "60 feet", -9), tag(w(43, "today"), "today", -14), (w(43, "it is usually"), "ui_whoosh_short", -14, "smaller again"), num(w(43, "sixteen"), "16 feet"),
    (at("c5", "why") + .05, "ui_whoosh", -13, "the city"), *run(w(44, "matter") - .35, 7, .22, "ui_pop", -15, "something that needs it"), dot(w(44, "where you are"), "where you are"),
]
SFX["c6"] = [
    turn(.1, "the phone", -12), *run(w(45, "nine one"), 3, .24, "key_down", -9, "a key"), (w(45, "passes") - .1, "ui_whoosh", -11, "the dot goes over"), (w(45, "on"), "engine_pass", -11, "the ambulance sets off", 2.2), dot(w(45, "find you"), "found"),
    (at("c6", "landing") + .05, "ui_whoosh_cinematic", -11, "in the clouds"), (at("c6", "landing") + .3, "rumble", -14, "the engines", 7.8), (w(45, "some help"), "radio_ping", -14, "a little help"), tag(w(45, "a plane"), "a plane", -14), (w(45, "follow"), "ui_whoosh_short", -14, "down the line"), num(w(45, "two hundred"), "200 feet"),
    turn(at("c6", "time") + .05, "the same time"), (w(46, "the time"), "clock_tick", -9, "the time", 1.8), tag(w(46, "phone networks"), "phone networks"), (w(46, "banks"), "coins", -13, "banks"), (w(46, "power grids"), "spark", -15, "power grids"), (w(46, "by it"), "clock_tick", -5, "all on one time", 1.3),
    (at("c6", "house") + .05, "ui_whoosh", -12, "the street"), dot(w(47, "the dot gets") - .1, "the dot", -11), (w(47, "smaller") - .1, "ui_whoosh_short", -11, "smaller"), num(w(47, "sixteen feet"), "16 feet", -10), *run(w(47, "which house"), 2, .3, "ui_click_soft", -11, "this one, or that one"),
    turn(at("c6", "blind") + .05, "the path"), num(w(47, "three feet"), "3 feet", -9), (w(47, "right to") - .5, "march", -13, "steps", 1.2), dot(w(47, "the door"), "the door"),
    (at("c6", "newsats") + .05, "ui_whoosh_short", -13, "the phone"), tag(at("c6", "newsats") + .5, "16 feet", -13), (w(48, "shrink to") - .1, "ui_whoosh_short", -11, "the dot shrinks"), tag(w(48, "inches"), "inches?", -11), (w(48, "october") - .7, "ui_whoosh", -11, "out to space"), dot(w(48, "a california") - .05, "California", -14), tag(w(48, "xona"), "Xona", -10),
    (w(48, "sent up") - .1, "ui_whoosh_cinematic", -12, "they go up"), *run(w(48, "sent up") + .15, 6, .12, "glass_clink", -14, "a new satellite"), tag(w(48, "six navigation"), "6 new satellites", -11), (w(48, "much lower"), "ui_whoosh_short", -13, "much lower"), tag(w(48, "gps"), "GPS", -11),
    turn(at("c6", "strong") + .05, "the room", -11), (w(48, "their signal") - .1, "radio_ping", -16, "the old signal"), (w(48, "a hundred") - .3, "radio_ping", -8, "the new signal"), num(w(48, "a hundred") + .1, "100 times stronger"), (w(48, "works") - .05, "ui_whoosh_short", -13, "through the roof"), tag(w(48, "indoors"), "the lamp", -11), (w(48, "shrink the dot") - .1, "ui_whoosh_short", -11, "the dot shrinks"), num(w(48, "an inch"), "an inch or two", -9),
    (w(48, "no phone") - .1, "ui_whoosh_short", -12, "back to today"), tag(w(48, "no phone") + .45, "today: 16 feet", -10),
    (at("c6", "lane") + .05, "ui_whoosh", -10, "a car on the road"), num(w(49, "that small"), "an inch or two"), dot(w(49, "where it is"), "the car's own dot", -10), tag(w(49, "in its lane"), "in its lane", -12),
    turn(at("c6", "tractor") + .05, "the field"), dot(w(50, "already have one"), "a smaller dot", -11), (w(50, "a station"), "thud", -11, "the station"), (w(50, "tells them") - .1, "radio_ping", -13, "it tells them"), tag(w(50, "how far off"), "how far off", -13), (w(50, "tractors steer") - .4, "rumble", -13, "the tractor", 3.2), num(w(50, "an inch"), "an inch or two"),
    (at("c6", "plow") + .05, "storm", -9, "snow", 8.0), tag(w(50, "alaska"), "Alaska", -12), (w(50, "a snowplow") - .4, "rumble", -11, "the snowplow", 4.6), (w(50, "a screen") - .1, "ui_whoosh_short", -13, "the screen"), dot(w(50, "a screen") + .2, "on the screen", -11), tag(w(50, "the lane"), "the lane", -11),
    turn(at("c6", "fault") + .05, "the ground"), (w(51, "move"), "rumble", -8, "the ground moves", 2.2), (w(51, "move") + .1, "ice_crack", -11, "the crack"), (w(51, "california") - .5, "ui_whoosh_cinematic", -11, "California from above"), tag(w(51, "california") + .35, "California"), (w(51, "slide past") - .1, "rumble", -9, "they slide", 2.4),
    num(w(51, "two inches"), "2 inches a year"), *run(w(51, "gps stations"), 8, .1, "ui_pop", -16, "a station's dot"), *run(w(51, "help to"), 2, .12, "ui_whoosh_short", -14, "a phone"), (w(51, "warn people") - .45, "rumble", -6, "an earthquake", 2.8), *run(w(51, "warn people") + .1, 4, .24, "key_down", -8, "the warning"),
    (at("c6", "gate") + .05, "ui_whoosh_short", -13, "the airport"), (w(52, "a dot like") - .1, "ui_whoosh_short", -12, "the dot shrinks"), tag(w(52, "your phone"), "your phone", -14), (w(52, "lead you"), "march", -14, "steps", 1.2), dot(w(52, "gate"), "the gate"),
    (at("c6", "doors") + .05, "ui_whoosh_short", -13, "the corridor"), (w(52, "an ambulance") - .2, "march", -11, "the crew", 1.6), dot(w(52, "door"), "the right door"),
    (at("c6", "leave") + .4, "ui_whoosh_cinematic", -8, "the dot leaves the earth"),
    (at("c6", "lander") + .1, "rumble", -14, "the moon", 3.4), tag(w(53, "a lander"), "the lander", -14), (w(53, "listened"), "radio_ping", -12, "it listens"), (w(53, "same satellites") - .3, "ui_whoosh_short", -15, "the same satellites"), num(w(53, "two hundred") + .25, "225,000 miles"), *run(w(53, "picked up") + .1, 4, .27, "radio_ping", -12, "one, two, three, four"),
    (w(54, "found its") - .1, "ui_whoosh_short", -12, "the circle"), dot(w(54, "place"), "the dot on the moon", -7),
    (at("c6", "end") + .05, "waves", -13, "a sailor at sea", 5.2), (at("c6", "end") + .9, "ship_creak", -16, "the ship", 2.0), (w(55, "one star") - .1, "glass_clink", -12, "one star"), (we(55, "one star") + .1, "ui_whoosh_cinematic", -12, "up from the sea"), dot(w(55, "a dot"), "the dot on the moon", -7),
    (we(55, "the moon") + 1.35, "ui_whoosh_cinematic", -14, "the dot comes to us"), (we(55, "the moon") + 1.5, "waves", -17, "the paper sea", 17.0), dot(w(56, "story of") - .35, "it opens", -9), turn(w(56, "story of") - .3, "the logo", -10), (w(56, "story of") + .2, "glass_clink", -15, "the needle settles"), tag(w(56, "interesting"), "the name", -11), tag(w(56, "stories like") + .15, "twice a week", -13), tag(w(56, "follow us"), "the button", -11), (w(56, "subscribe"), "key_down", -8, "subscribe"),
]

# the same sounds at the times they have in the finished mix of cut v2: the sound scripts take them out there
_g = dict(globals(), w=lib6.w0, we=lib6.we0, SFX={}); exec(pathlib.Path(__file__).read_text(encoding="utf-8").split("# ---------------------------------------------------------------- the sounds:")[1].split("\n", 1)[1].split("\n# the same sounds at the times")[0], _g); SFX_OLD = _g["SFX"]
