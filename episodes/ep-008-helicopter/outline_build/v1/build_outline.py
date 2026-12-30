"""Builds episodes/ep-008-helicopter/outline.html (one plain file). Heights come from the numbers, the words are in CH, STEPS and THREE below."""
import html
import json
import pathlib
from math import cos, pi, sin

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outline.html"
RUN = 750  # seconds

# ---------- Everest and the ruler, to scale: 10 px for every 1,000 feet ----------
GROUND, TOP, RULER = 470, 29032, 42600
y = lambda feet: round(GROUND - feet / 100, 1)
ticks = "".join(f"M52 {y(f)}h{9 if f % 5000 == 0 else 5}" for f in range(0, 42001, 1000))
nums = "".join(f'<text x="46" y="{y(f) + 5}" text-anchor="end">{f:,}</text>' for f in range(10000, 40001, 10000))
heli = ('<path d="M-4-17L-34-21V-18L-4-11Z" class="body"/><path d="M-8-20C-4-26 10-26 16-18C20-12 18-6 12-6H-4C-10-6-11-13-8-20Z" class="body"/><path d="M4-22C10-22 15-18 16-13H4Z" class="glass"/>'
        '<circle cx="-35" cy="-20" r="6.5" class="disc"/><path d="M-35-27V-13M-32-31H36" class="thin"/><ellipse cx="2" cy="-31" rx="34" ry="2.8" class="disc"/><path d="M2-24V-31M-5-6L-7 0M10-6L12 0M-13 0H18" class="metal"/>')
CRAFTS = [
    # the child with the toy
    '<path d="M-15 0v-8M-9 0v-8M-8-20L4-25" class="metal"/><path d="M-19-7L-16-24H-8L-5-7Z" class="coat"/><circle cx="-12" cy="-29" r="5.5" class="skin"/><path d="M-18-30a6 6 0 0 1 12 0z" class="dark"/>'
    '<path d="M6-20V-45" class="wood"/><path d="M6-45C-2-51-18-51-24-47C-18-42-4-42 6-45C14-51 30-51 36-47C30-42 16-42 6-45Z" class="blade"/><path d="M-22-54q28-8 56 0" class="thin"/>',
    # France, 1907: a frame, a rotor at each end, a man in the middle
    '<path d="M-28-6H28M-28-12H28M-28-6V0M28-6V0M-28-12L-14-6L0-12L14-6L28-12M-22-12V-28M22-12V-28" class="wood" style="stroke-width:2"/>'
    '<ellipse cx="-22" cy="-22" rx="14" ry="2.4" class="cream"/><ellipse cx="-22" cy="-29" rx="14" ry="2.4" class="cream"/><ellipse cx="22" cy="-22" rx="14" ry="2.4" class="cream"/><ellipse cx="22" cy="-29" rx="14" ry="2.4" class="cream"/>'
    '<path d="M-5-9L-4-20H4L5-9Z" class="coat"/><circle cy="-24" r="4.6" class="skin"/><path d="M-5-25a5 5 0 0 1 10 0z" class="dark"/>',
    f'<g style="--c:#2f6ea3">{heli}</g>',
    # the same with an open tail and the small jet engine behind the mast
    '<g style="--c:#ffb52e"><path d="M-6-18L-34-21M-6-9L-34-18M-6-18L-13-11L-20-19L-27-15L-34-21" class="metal" style="stroke-width:1.5"/><path d="M-8-20C-4-26 10-26 16-18C20-12 18-6 12-6H-4C-10-6-11-13-8-20Z" class="body"/><path d="M2-23C10-23 15-18 16-13H2Z" class="glass"/>'
    '<rect x="-17" y="-28" width="15" height="7" rx="3" class="dark"/><path d="M-17-27L-22-28.500V-20.500L-17-22Z" class="flame"/>'
    '<circle cx="-35" cy="-20" r="6.500" class="disc"/><path d="M-35-27V-13M-32-32H36" class="thin"/><ellipse cx="2" cy="-32" rx="34" ry="2.8" class="disc"/><path d="M2-24V-32M-5-6L-7 0M10-6L12 0M-13 0H18" class="metal"/></g>',
    # the drone with its load
    '<path d="M-9-16L-25-20M9-16L25-20M-6-18L-13-24M6-18L13-24M0-11V-8" class="metal"/><ellipse cx="-13" cy="-26" rx="9" ry="1.8" class="disc"/><ellipse cx="13" cy="-26" rx="9" ry="1.8" class="disc"/>'
    '<ellipse cx="-25" cy="-22" rx="12" ry="2.4" class="disc"/><ellipse cx="25" cy="-22" rx="12" ry="2.4" class="disc"/><rect x="-10" y="-19" width="20" height="8" rx="3" class="body"/><rect x="-7" y="-9" width="14" height="9" class="box"/>',
]
CLIMB = f'''<svg viewBox="-8 0 408 480" role="img" aria-label="Mount Everest beside a ruler, drawn to scale. The top is at 29,032 feet, with the helicopter of 2005 on it. The highest helicopter rescue was at 25,590 feet, the normal limit for that helicopter is 23,000 feet, and airliners fly at about 35,000. The chosen machine goes up the ruler to the height it reached.">
        <path d="M66 470V412L92 374L108 388L132 346L152 370L172 342L204 402V470ZM296 470L316 354L340 330L356 348L378 316L400 338V470Z" class="far"/>
        <path d="M116 306a13 13 0 0 1 21-10a18 18 0 0 1 33 1a11 11 0 0 1 11 9ZM322 304a11 11 0 0 1 18-9a16 16 0 0 1 29 1a10 10 0 0 1 10 8Z" class="cloud"/>
        <path d="M118 470L140 440L152 418L166 402L176 372L190 352L198 322L211 300L217 268L229 240L235 208L245 {y(TOP)}L254 200L262 214L271 226L280 240L289 268L305 292L314 318L332 338L344 372L362 396L376 430L400 452V470Z" class="rock"/>
        <path d="M245 {y(TOP)}L254 200L262 214L271 226L280 240L289 268L305 292L314 318L332 338L344 372L362 396L376 430L400 452V470H268L276 420L262 380L268 330L252 290L257 246L246 214Z" class="shade"/>
        <path d="M245 {y(TOP)}L235 208L229 240L217 268L211 300L221 288L228 307L238 279L244 297L252 290L257 246L246 214ZM190 352L198 322L207 341L198 366ZM176 372L186 396L172 418L166 402Z" class="snow"/>
        <path d="M245 {y(TOP)}L246 214L257 246L252 290L262 270L268 287L276 262L283 276L289 268L280 240L271 226L262 214L254 200ZM305 292L314 318L304 336L298 312ZM344 372L352 384L340 404L334 384Z" class="snow2"/>
        <path d="M-8 470H80C130 470 150 452 214 456S330 446 400 452V480H-8Z" class="grass"/>
        <rect x="52" y="{y(RULER)}" width="14" height="{RULER / 100:.0f}" class="ruler"/><rect id="fill" x="52" y="{y(RULER)}" width="14" height="{RULER / 100:.0f}" class="fill"/>
        <path d="{ticks}M52 {y(RULER)}H66V470H52Z" class="tick" fill="none"/>{nums}
        <path d="M68 {y(TOP)}H222" class="top"/><text x="207" y="157" text-anchor="end">The top</text><text x="207" y="173" text-anchor="end" class="b">29,032 ft</text>
        <text x="246" y="147" text-anchor="middle" class="b">2005</text><g transform="translate(245 {y(TOP)}) scale(.75)">{heli}</g>
        <path d="M264 {y(25590)}H277M282 {y(23000)}H293" class="lead"/><text x="281" y="209">Highest rescue</text><text x="281" y="225" class="b">25,590 ft</text><text x="297" y="246">Normal limit</text><text x="297" y="262" class="b">23,000 ft</text>
        <path d="M301 115L294 104H302L311 115ZM296 120C296 116 300 115 306 115H338C345 115 349 118 349 120C349 123 345 125 338 125H304C299 125 296 124 296 120ZM317 121L306 135H313L330 121Z" class="plane"/><text x="296" y="80">Airliners, about</text><text x="296" y="96" class="b">35,000 ft</text>
        <g id="craft" transform="translate(113 {y(21220)})">{"".join(f'<g{" class=on" if i == 2 else ""}>{c}</g>' for i, c in enumerate(CRAFTS))}</g>
      </svg>'''.replace("class=on", 'class="on"')

STEPS = [
    dict(n="Toy", feet=0, left="About as high as a house", how="The blades push the air down, and the air pushes them up.", good="The spinning wing, and two boys who later built the first airplane.", stop="It can’t lift a person."),
    dict(n="Hop", feet=2, left="2 feet", how="An engine turns big blades.", good="For the first time, an engine lifts a person straight up.", stop="It is too heavy, nobody can steer it, and it wants to spin."),
    dict(n="Small rotor", feet=21220, left="21,220 feet, almost 8,000 below the top", how="A small rotor on the tail pushes sideways and stops the spin.", good="Getting people out of places nobody else can reach.", stop="The engine is heavy, and in thin air it gets weak."),
    dict(n="Jet engine", feet=40820, left="40,820 feet, as high as airliners fly", how="A small jet engine turns the blades. It is light and strong.", good="Rescue in the mountains, and water on forest fires.", stop="It costs a fortune, and up there the pilot risks his life."),
    dict(n="Drone", feet=30289, left="30,300 feet, starting from the top", how="Its electric motors need no air, and nobody is on board.", good="Lost people are found, and Everest gets cleaner.", stop="The battery is heavy and soon empty."),
]
for s in STEPS:
    s.update(x=113, y=y(s["feet"]) - (3 if s["n"] == "Hop" else 0), part=round(max(s["feet"], 60) / RULER, 4))  # the hop floats 3 px so that you can see it

# ---------- three things that need air: at home and on top, with a third of the dots ----------
def pair(label, home, top, dots_home, dots_top, wake=False):
    assert len(dots_home) == 3 * len(dots_top)
    dot = lambda p: (f'<path d="M{p[0]:.0f} {p[1] - 16:.0f}v9" class="wake"/>' if wake else "") + f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="4.5" class="air"/>'
    return (f'<svg viewBox="0 0 240 150" role="img" aria-label="{label}"><rect width="120" height="150" class="lo"/><rect x="120" width="120" height="150" class="hi"/><text x="10" y="20">at home</text><text x="130" y="20">at the top</text>'
            + home + top + "".join(map(dot, dots_home)) + "".join(map(dot, dots_top)) + "</svg>")


ring = lambda cx, n, rx, ry, turn=0.0: [(cx + rx * cos(2 * pi * k / n + turn), 90 + ry * sin(2 * pi * k / n + turn)) for k in range(n)]
rotor = lambda cx: f'<g transform="translate({cx} 74) scale(1.05)" style="--c:#2f6ea3"><path d="M-14-12C-10-18 8-18 13-11C16-6 14-1 8-1H-8C-15-1-17-6-14-12Z" class="body"/><path d="M0-16V-23" class="metal"/><ellipse cy="-24" rx="44" ry="3.6" class="disc"/></g>'
flame = lambda cx, k: f'<g transform="translate({cx} {90 + 30 * k}) scale({k})"><path d="M0 0C-26 0-30-26-14-42C-13-30-4-32-6-60C18-46 32-20 22-7C17-1 8 0 0 0Z" class="flame"/><path d="M0 0C-12 0-14-12-6-20C-4-14 2-16 2-28C14-18 14-2 0 0Z" class="flame2"/></g>'
face = lambda cx: f'<path d="M{cx - 23} 92C{cx - 27} 62 {cx + 27} 62 {cx + 23} 92Z" class="hair"/><circle cx="{cx}" cy="94" r="21" class="skin"/><path d="M{cx - 21} 90C{cx - 16} 72 {cx + 16} 72 {cx + 21} 90C{cx + 8} 82 {cx - 8} 82 {cx - 21} 90Z" class="hair"/><circle cx="{cx - 8}" cy="93" r="2.4" class="dark"/><circle cx="{cx + 8}" cy="93" r="2.4" class="dark"/>'
THREE = [
    ("The blades", pair("A helicopter at home pushes twelve dots of air down. At the top it has only four to push.", rotor(60), rotor(180),
                        [(x, yy) for yy in (98, 118, 138) for x in (21, 47, 73, 99)], [(150, 104), (196, 116), (166, 134), (212, 138)], wake=True),
     "They push the air down, and up there they have less of it to push.", "Blades that spin faster, as on Mars. Bigger and slower ones, as on the helicopter with pedals. Or thicker air, as on Titan."),
    ("The engine", pair("A big flame among twelve dots of air, and a small one among four.", flame(60, .95), flame(180, .5), ring(60, 12, 46, 44, .26), ring(180, 4, 40, 36, .6)),
     "It burns fuel, and fire needs air. In thin air it gets weak.", "First a light jet engine that is strong enough anyway. Then electric motors, which need no air."),
    ("You", pair("A child smiles among twelve dots of air. At the top, with four dots, the child wears a mask.", face(60) + '<path d="M54 103q6 5 12 0" class="mouth"/>',
                 face(180) + '<path d="M167 99C172 95 188 95 193 99C193 110 188 115 180 115S167 110 167 99Z" class="mask"/><path d="M193 104C206 108 204 124 218 150" class="metal" style="stroke:#10243a"/>', ring(60, 12, 46, 42, .26), [(146, 62), (214, 60), (140, 118), (216, 100)]),
     "Without a mask you couldn’t think straight any more after about two minutes.", "A mask, weeks of getting used to it, or a drone with nobody on board."),
]

# ---------- the chapters ----------
P = lambda *a: a
CH = [
    dict(id="opening", floor=0, big="29,032", cap="feet. The top of Everest", h="Opening: the top", a=0, b=70, text=P(
            "14 May 2005. A helicopter comes down on the very top of Mount Everest. It is 31 degrees below zero, much colder than your freezer. The pilot, Didier Delsalle, wears an oxygen mask, and his windows are open, because his breath would freeze on the glass. The wind is strong enough to throw him off the mountain, so he can’t just park. He pushes the helicopter against the snow and holds it there. After 3 minutes and 50 seconds he leaves. “It was very easy to take off,” he says later.",
            "Back on the ground, his computer shows no recording of the flight. So the next day he goes up and does it again.",
            "Climbers need weeks to get up there. So why can’t we just take a helicopter?",
            "An airplane has to rush forward, because its wings only carry it when air rushes over them. A helicopter moves only the wings. They go round and round, so it can stand still in the air. To find the answer, we go up in five steps: the toy, the hop, the small rotor, the jet engine, the drone."),
         shot="The helicopter on the white tip, blades turning. Then a ruler beside the mountain, with five empty places on it."),
    dict(id="toy", floor=1, big="As high as a house", word=True, cap="China, about 1,700 years ago", h="1. The toy", a=70, b=160, text=P(
            "A child spins a stick with blades on top between the hands and lets go. Up it goes. A Chinese book from about 1,700 years ago seems to describe a toy like this.",
            "Stand under a ceiling fan and you feel the air come down. The blades push the air down, and the air pushes the blades up. The fan is heavy and turns slowly, so it stays where it is. The toy is light and turns fast, so it flies.",
            "Centuries later the toy turns up in Europe, and then in America. In 1878 a father in Iowa brings one home, with a rubber band to spin it. His two boys play with it until it breaks, and then they build their own. The boys are Wilbur and Orville Wright. Later they say that this is where their interest in flying began.",
            "And in Kyiv a mother tells her son Igor about Leonardo da Vinci, who drew a flying screw 400 years before and never built it. By the time Igor Sikorsky is 12, he has made a small helicopter that flies with a rubber band. He is the one we follow. We meet him again at 20, at 50 and at 83.",
            "But a toy can’t lift a person."),
         good="The spinning wing. It still lifts every helicopter and every drone. And it got two boys started who later built the first airplane.", ask="What if you build a big one, with an engine?",
         shot="The toy flies from hand to hand, from China to Iowa to Kyiv. Igor catches it."),
    dict(id="hop", floor=2, big="2", cap="feet. France, 1907", h="2. The hop", a=160, b=245, text=P(
            "France, 1907. An engine roars, and a machine lifts itself and a man two feet off the ground. Nobody can steer it, so four men hold it steady.",
            "Kyiv, 1909. Igor is 20, and he has built a real helicopter. The engine runs, the blades turn, and it stays on the ground. It can lift 357 pounds, and it weighs 457. That is 100 pounds too much, as much as a very big dog. The next year he builds another one. It can lift itself, but not Igor. So he gives up, builds airplanes and gets famous for them. Then revolution and war drive him from his home, and in 1919 he starts again in New York.",
            "There is one more problem, and you can see it on a swivel chair. Somebody lifts their feet and swings their arms to the left, and the chair turns to the right. A helicopter does the same: the blades go one way, and the body wants to go the other way. So it is too heavy, nobody can steer it, and it wants to spin."),
         good="For the first time, an engine lifts a person straight up.", ask="How do you stop the spin?",
         shot="The man goes up the ruler and stops at two feet. Then Igor on his chair, turning slowly."),
    dict(id="rotor", floor=3, big="21,220", cap="feet, in 1949. Almost 8,000 below the top", h="3. The small rotor on the tail", a=245, b=385, text=P(
            "Connecticut, 14 September 1939. Others have stopped the spin with two big rotors that turn opposite ways. Igor does it with one big rotor over his head and a small one on the tail that pushes sideways. He is 50 now. This is his third helicopter, and it is tied to the ground with cables, just in case. He gives it power, and it lifts off.",
            "It takes him two more years until he can steer it well. The spinning blades lean a little, and the helicopter goes that way: forward, backward or sideways. Most helicopters still work like this.",
            "November 1945. A storm is breaking a barge apart on a reef, a mile from the beach. Two men are on it, and no boat can get to them. The police call Igor’s factory, which is close by. His pilot, Jimmy Viner, flies out, but there is no place to land. So he flies back and takes a helicopter with something new on it: a winch with a line. He holds it still in the storm, and the first man comes up. With the second man the winch jams, and he hangs 30 feet below the helicopter. Viner flies him to the beach like that. Both men are safe. Nobody had ever been rescued on a line like this before.",
            "In 1949 one of Igor’s helicopters climbs to 21,220 feet. The higher you go, the thinner the air is. An engine burns fuel, and fire needs air, so up there the engine gets weak. The top of Everest is still almost 8,000 feet higher."),
         good="A way to get people out of places nobody else can reach: ships in a storm, roofs in a flood, roads after a crash.", ask="Which engine is still strong enough up there?",
         shot="The storm, the barge, the man on the line. Then the ruler, and the gap that is left to the top."),
    dict(id="jet", floor=4, big="40,820", cap="feet, in 1972. Far above the top", h="4. The jet engine", a=385, b=530, text=P(
            "July 1956, Mont Blanc, the highest mountain in the Alps. Bad weather has trapped five climbers in a hut at 14,300 feet. Guides are climbing up to them, but one of the five can’t go any further. Jean Boulet takes off in a new French helicopter with a small jet engine. The jet doesn’t push it forward, it turns the blades. Thin air makes this engine weaker too, but it is so light and strong that enough is left. The wind throws him back. He tries again and lands beside the hut, and a few minutes later the climber is safe in the valley.",
            "1972. Jean Boulet again. He has taken everything out of his helicopter that he doesn’t need, and he climbs to 40,820 feet, as high as the airplanes that take you on vacation. It is still the official record. Then his engine goes out in the cold. You would think it drops like a stone. But a pilot can set the blades almost flat, and then the air that rushes up from below keeps them turning, like a maple seed. That slows the fall. His window is full of ice, so he uses the bright spot of the Sun to tell which way is up. He lands safely. In Connecticut, Igor Sikorsky is 83 that summer. He has lived to see a helicopter fly far above the highest mountain on Earth.",
            "Then why can’t we just take one? At the top of Everest there is only a third of our air, and three things need air: the blades, the engine and you. The blades have less of it to push. The engine gets weak. And without a mask you couldn’t think straight any more after about two minutes. Climbers take weeks, so that their bodies get used to it.",
            "Then there is the wind. On one side of the top it lifts a helicopter up. On the other side it pushes it down, harder than full power can push up.",
            "So the helicopter of 2005 is only allowed up to 23,000 feet. Rescue pilots have gone a little higher to get an injured climber, but never to the top. The pilot of 2005 was testing how much more it can do. He took out the seats, went on a diet and wore a mask. A helicopter also costs a fortune, and up there the pilot risks his life."),
         good="Rescue in the mountains, water on forest fires, and help for villages without a road.", ask="What if the engine needed no air, and nobody had to be in it?",
         shot="The hut in the storm, and the helicopter that comes back a second time. Then the ruler, and for the first time in the film a machine is above the mountain. When the engine goes out, the sound goes too, and only the wind is left. Then three things light up one after another: blades, engine, you."),
    dict(id="drone", floor=5, big="30,300", cap="feet, in 2022, starting from the top", h="5. The drone", a=530, b=645, text=P(
            "Everest, spring 2026. Drones fly over one of the most dangerous parts of the way up, a field of ice blocks that moves. They take oxygen up and trash down. Before that, guides carried all of it through the ice on their backs, six or seven hours for one trip. The drone needs about ten minutes. Lakpa Ringi Sherpa is 22 and works there as a guide. Other years he carried loads through the ice eight to ten times. This spring it was four. “Every time we carried loads through the icefall, we prayed,” he says. “Now the drone does most of that work.”",
            "A drone has four small rotors or more. The ones next to each other turn opposite ways, so it doesn’t spin and needs no tail. A small computer makes each one faster or slower, many times a second, and that keeps it level. Its electric motors need no air, and nobody is on board who has to breathe. Of the three things that need air, only the blades are left. In 2022 a film crew carried a small drone to the top of Everest and let it go, and it flew 1,200 feet higher.",
            "And a helicopter without a pilot flew on Mars. The air there is about a hundred times thinner than ours, so its blades have to spin very fast, 40 times every second. It weighs four pounds. It was built for 5 flights and made 72, and it looked for a safe way for the robot car that had brought it there.",
            "What holds them all back is the battery. It is heavy and soon empty."),
         good="Lost people are found: in July 2026 a drone in Florida found a man lost in the woods at night, by the warmth of his body, and he waved at it. Hospital samples fly over the traffic to the lab. And Everest gets cleaner: in one spring, drones brought down as much trash as two cars weigh.", ask="What if flying took much less power?",
         shot="Drones over the blue ice. Then the same picture in red: the little helicopter on Mars."),
    dict(id="end", floor=6, big="What comes next", word=True, cap="Back to Everest, then out to a moon of Saturn", h="End: a child on Titan", a=645, b=750, text=P(
            "Put on swim fins, and with slow kicks you move a lot of water. You get further with the same legs. Big, slow blades do that with air. In 2013 a team from Canada tries out a helicopter with pedals. One of its engineers, who is also a very fast cyclist, sits under four giant rotors that together reach across half a football field. He pedals, and he goes up, 11 feet high, for a little over a minute, with nothing but his legs. The prize for it was named after Igor Sikorsky, and nobody had won it for 33 years.",
            "What if helicopters got that good at it? Then a battery would go a long way. Electric flying taxis are already being tested. One day one like that may take you to the top of Everest. Its motors won’t need air, and its blades will be big enough. Only you will still need a mask.",
            "The easiest place to fly that we know of is Titan, a moon of Saturn. The air there is four times thicker than ours, and if you weigh 70 pounds here, you would weigh 10 there. Some people have worked out that with big wings on your arms you could fly there yourself. In 2034 Dragonfly is to land there, a helicopter as big as a small car.",
            "The last picture: a child in a space suit on Titan spins the stick with the blades from the first chapter between the hands and lets go. It goes up, and up, and up."),
         shot="The pedal helicopter, slow and huge. The white tip from the opening again, with a big quiet helicopter and a child with a mask at its window. Then the orange sky of Titan and the toy. Last, the logo card."),
]
assert CH[0]["a"] == 0 and CH[-1]["b"] == RUN and all(p["b"] == q["a"] for p, q in zip(CH, CH[1:]))

clock = lambda s: f"{s // 60}:{s % 60:02d}"
NAMES = {"opening": "the opening", "rotor": "the small rotor", "jet": "the jet engine", "end": "the end"}
rows = []
for c in CH:
    side = f'<div class="good"><b>What it gave us</b><p>{c["good"]}</p></div>' if "good" in c else ""
    side += f'<div><b>It leaves you asking</b><p>{c["ask"]}</p></div>' if "ask" in c else ""
    side += f'<div><b>On screen</b><p>{c["shot"]}</p></div>'
    rows.append(f'''<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch">
    <div class="fig{" word" if c.get("word") else ""}"><b>{c["big"]}</b><span>{c["cap"]}</span></div>
    <div class="txt"><h3>{c["h"]}</h3><p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>
      {"".join(f"<p>{t}</p>" for t in c["text"])}
    </div>
    <div class="side">{side}</div>
    <label class="own" for="n-{c["id"]}">Your note on {NAMES.get(c["id"], "the " + c["id"])}<textarea id="n-{c["id"]}" data-id="{c["id"]}" rows="2"></textarea><span class="said" role="status"></span></label>
  </div></section>''')

W = "https://en.wikipedia.org/wiki/"
SRC = json.loads((HERE / "sources.json").read_text("utf-8"))
assert all(l["url"].startswith("https://") for g in SRC for l in g["links"])
src = "".join(f'<div><h3>{g["part"]}</h3><ul>{"".join(f"<li><a href={chr(34)}{html.escape(l["url"])}{chr(34)}>{html.escape(l["name"])}</a></li>" for l in g["links"])}</ul></div>' for g in SRC)
three = "".join(f'<figure>{s}<figcaption><h3>{t}</h3><p>{p}</p><p><b>What helps:</b> {b}</p></figcaption></figure>' for t, s, p, b in THREE)
found = sum(len(l["find"]) for g in SRC for l in g["links"])
CHECKED = f"A script looked for {found} facts and quotes on these pages and found every one, on 28 December 2026. How a fan, a maple seed and a drone work is common knowledge, and the comparisons with a dog, two cars and half a football field are my own sums."
START = 2
s0 = STEPS[START]
template = (HERE / "outline_template.html").read_text("utf-8")
page = template
for k, v in {"CLIMB": CLIMB, "THREE": three, "CHAPTERS": "\n  ".join(rows), "SOURCES": src, "CHECKED": CHECKED, "RUN": str(RUN), "STEPS": json.dumps(STEPS, ensure_ascii=False), "START": str(START),
             "BUTTONS": "".join(f'<button type="button" aria-pressed="{"true" if i == START else "false"}">{s["n"]}</button>' for i, s in enumerate(STEPS)),
             "LEFT": s0["left"], "HOW": s0["how"], "GOOD": s0["good"], "STOP": s0["stop"]}.items():
    page = page.replace("{{" + k + "}}", v)
page = page.replace('id="fill"', f'id="fill" transform="translate(0 {GROUND * (1 - s0["part"]):.1f}) scale(1 {s0["part"]})"')
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
words = [sum(len(html.unescape(t).split()) for t in c["text"]) for c in CH]
print(OUT, len(page), "characters;", "chapters:", len(CH), "; words:", words, sum(words), "; a minute:", [round(w / (c["b"] - c["a"]) * 60) for w, c in zip(words, CH)], "; facts:", found)
