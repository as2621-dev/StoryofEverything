"""The scenes and the sounds of ep-009 cut v1, part by part: where each one starts, by the words that are said. See lib9.py. The scene files: cN/<id>.js"""
from lib9 import LENG, N, w, we
P = {}
at = lambda ch, id: next(h["start"] for h in P[ch] if h["id"] == id)
INTRO = we(2, "other planets") + .12   # the channel intro, 4.4 s
P["c0"] = [
    N("find", 0),                                       # Kenya, 300,000 years ago: somebody picks up a black stone
    N("shine", w(0, "it is shiny") - .35),              # the stone in the hand; around it only pale stones
    N("far55", w(0, "some of these") - .4),             # back along the thread to the volcano: 55 miles
    N("how0", w(0, "how did this") - .5, src="how"),
    N("dollar", w(1, "and today") - .5),                # Moon dust, one dollar, an empty jar
    N("between", w(2, "how did trade") - .5),           # the thread from the stone to the Moon
    N("planets", w(2, "and what will") - .4),           # a swap on Mars
    N("intro", INTRO, wipe=.5, own=True),               # the channel intro
    N("five", INTRO + 4.4, wipe=0),                     # the cloth, five small things
    N("roadmap", w(4, "the story") - .4),
]
P["c1"] = [
    N("card1", 0),
    N("walkfar", w(6, "did somebody") - .6),            # for days: three suns
    N("meet", w(6, "or did they") - .3),
    N("nobody", w(6, "nobody knows") - .35),
    N("family", w(7, "in your family") - .5),
    N("fire", w(7, "in a small group") - .4),
    N("river", w(8, "maybe it went") - .5),
    N("ground", w(8, "so they lay") - .35),
    N("fish", w(9, "but swapping") - .5),
    N("row", w(9, "so now you") - .35),
    N("smell", w(9, "and you have to hurry") - .35),
    N("present", w(10, "there is another") - .5),
    N("shelter", w(10, "in the mountains") - .4),
    N("beads", w(10, "the oldest are") - .35),
    N("map200", w(10, "and some come") - .3),
    N("friends", w(11, "they were probably") - .5),
    N("hungry", w(11, "and when i have") - .35),
    N("promise1", w(11, "the bead is a promise") - .4),
    N("reach", w(12, "but a present") - .5),            # the cloth: two short threads
    N("never", w(12, "how do you send") - .4),          # the line of friends ends at the water
]
P["c2"] = [
    N("card2", 0),
    N("ur", w(14, "the city of ur") - .6),
    N("stair", w(14, "open graves") - .4),
    N("chest", w(14, "in some of them") - .35),
    N("how2", w(14, "how did this") - .5, src="how"),
    N("indus", w(15, "it comes from") - .5),            # the cloth: 1,400 miles
    N("street", w(15, "they have brick") - .35),
    N("workshop", w(15, "and whole workshops") - .3),
    N("drill", w(16, "an archaeologist") - .5),
    N("nickel", w(16, "after an hour") - .35),
    N("days", w(16, "a long bead") - .35),
    N("why", w(17, "why would") - .5),
    N("villager", w(17, "in a village") - .35),
    N("customers", w(17, "here some people") - .35),
    N("twoways", w(18, "there are two ways") - .5),     # the cloth: over the mountains, along the coast
    N("blue", w(18, "in the same graves") - .35),
    N("poem", w(18, "an old poem") - .4),
    N("seven", w(18, "they come from a city") - .35),
    N("donkeys", w(18, "so he loads") - .4),
    N("reed", w(19, "the other way") - .5),
    N("dock", w(19, "a king boasts") - .4),
    N("talk", w(20, "but how do you trade") - .5),
    N("weigh", w(20, "and how do you know") - .4),
    N("complain", w(20, "and if somebody") - .4),
    N("tablet", w(20, "the oldest complaint") - .35),
    N("coast", w(21, "but along the coast") - .5),      # the cloth: month after month; the straight way
]
P["c3"] = [
    N("card3", 0),
    N("temple", w(23, "egypt") - .6),
    N("jar", w(23, "in the yard") - .35),
    N("south", w(23, "it comes from the south") - .35), # the cloth: 3,000 miles
    N("how3", w(23, "how did this") - .5, src="how"),
    N("castaway", w(24, "an old greek book") - .5),
    N("greek", w(24, "nobody understands") - .35),
    N("way", w(24, "and then he says") - .4),
    N("sand", w(25, "what you need") - .5),
    N("wind", w(25, "asia is like") - .35),
    N("port", w(26, "about a hundred") - .5),
    N("bill", w(26, "an old bill") - .4),
    N("soldiers", w(26, "it is worth") - .35),
    N("korran", w(27, "people from india") - .5),
    N("eight", w(27, "he does it") - .4),
    N("market", w(28, "the pepper travels") - .5),
    N("fort", w(28, "and even to a cold") - .35),
    N("clove", w(28, "later cloves") - .4),
    N("outrigger", w(28, "and sailors from") - .4),
    N("hello", w(28, "to this day") - .35),
    N("camels", w(29, "maybe you have heard") - .5),
    N("net", w(29, "but there was never") - .35),       # the cloth: one line, then a net
    N("middle", w(30, "and in roman times") - .5),      # the cloth: India in the middle, the coins
    N("edge", w(31, "but the net ends") - .5),
]
P["c4"] = [
    N("card4", 0),
    N("goa", w(33, "goa in india") - .6),
    N("granny", w(33, "but her grandmother") - .35),
    N("tenk", w(33, "chilies come from") - .35),        # the cloth: 10,000 miles
    N("how4", w(33, "how did this") - .5, src="how"),
    N("cheap", w(34, "on a ship") - .5),
    N("wagon", w(34, "for the same money") - .35),
    N("blocks", w(35, "and with a big ship") - .5),
    N("eightfold", w(35, "so a ship like that") - .35),
    N("trucks", w(35, "one of today's") - .35),
    N("java", w(36, "back then") - .5),
    N("captain", w(36, "next to it he writes") - .35),
    N("load", w(36, "java's trading") - .35),
    N("space", w(36, "and what do you put") - .35),
    N("atlantic", w(37, "around the same time") - .5),  # the cloth: America
    N("dusk", w(38, "but ships like these") - .5),
    N("boy", w(39, "in the 1730s") - .5),
    N("army", w(39, "then an army") - .35),
    N("rum", w(39, "a man on a ship") - .4),
    N("venture", w(39, "he calls him") - .35),
    N("lights", w(40, "more than twelve") - .5),
    N("winter", w(41, "he has to work") - .5),
    N("fishing", w(41, "at night he goes") - .35),
    N("potatoes", w(41, "he grows potatoes") - .35),
    N("coins", w(41, "and he saves") - .35),
    N("free", w(41, "until he can buy") - .35),
    N("family2", w(41, "then he buys his") - .35),
    N("book", w(42, "later he tells") - .5),
]
P["c5"] = [
    N("card5", 0),
    N("osaka", w(44, "osaka in japan") - .6),
    N("empty", w(44, "but nobody has") - .35),
    N("nothere", w(44, "how can you sell") - .35),
    N("promise", w(45, "you sell a promise") - .5),
    N("same", w(45, "it works because") - .4),
    N("bread", w(45, "and nobody can tell") - .4),
    N("silent", w(46, "today hardly") - .5),
    N("again", w(46, "it buys a promise") - .35),
    N("heaps", w(46, "so in one year") - .4),
    N("plate", w(47, "but you can't eat") - .5),
    N("ocean", w(47, "the real things") - .35),         # the cloth: the net of today
    N("giant", w(48, "one of the biggest") - .5),
    N("ninety", w(48, "in a line") - .35),
    N("shoes", w(48, "which one has") - .35),
    N("cranes", w(48, "only a computer") - .3),
    N("joystick", w(48, "people only watch") - .35),
    N("order", w(49, "it works so well") - .5),
    N("black", w(50, "on june 27") - .5),
    N("stuck", w(51, "the ships are fine") - .5),
    N("turnback", w(51, "thousands of trucks") - .35),
    N("copies", w(52, "to start again") - .5),
    N("lastone", w(52, "it is on a computer") - .4),
    N("slow", w(53, "the internet there") - .5),
    N("disk", w(53, "so somebody takes") - .35),
    N("waits", w(53, "a giant company") - .35),
    N("steer", w(54, "and tomorrow") - .5),
    N("shore", w(54, "it stops in osaka") - .35),
    N("wrench", w(55, "but does everything") - .5),
    N("print", w(55, "so people on earth") - .35),
    N("how5", w(55, "how did this") - .5, src="how"),
]
P["c6"] = [
    N("moonfar", 0),
    N("buysell", w(56, "nasa doesn't really") - .35),
    N("lander", w(57, "in march 2025") - .5),
    N("waiting", w(57, "nasa is still") - .35),
    N("precious", w(57, "only small and precious") - .35),
    N("mars", w(58, "and mars") - .5),
    N("orbits", w(58, "and earth and mars are") - .3),
    N("wait", w(58, "so people will wait") - .35),
    N("plan", w(58, "but a plan gets") - .35),
    N("neighbors", w(58, "and what they can't") - .35),
    N("stars", w(59, "the stars are") - .5),
    N("songs", w(59, "so maybe out there") - .35),
    N("record", w(60, "we have already") - .5),
    N("found", w(61, "maybe one day") - .5),
    N("end", w(62, "this is") - 1.7, wipe=0),
]
from sfx9 import make
SFX = make(P, INTRO)   # the sounds: sfx9.py
