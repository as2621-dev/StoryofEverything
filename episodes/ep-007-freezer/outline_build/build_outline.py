"""Builds episodes/ep-007-freezer/outline.html (one plain file). Geometry comes from the numbers, the words are in TEXT below."""
import html
import pathlib

OUT = pathlib.Path(r"E:\Youtube\Story of Everything\episodes\ep-007-freezer\outline.html")
RUN = 760  # seconds

# ---------- the shaft, to scale: 0.8 px for every degree Fahrenheit ----------
Y0, K, X, W = 52, 0.8, 150, 86
down = lambda left: 492 - left
y = lambda left: round(Y0 + K * down(left), 1)
FL, PER = 12, 8                      # 12 flights, 8 drawn steps each (each drawn step stands for about 5)
pts, x_, y_ = [], X, Y0
dx, dy = W / PER, 492 * K / FL / PER
dark = y(139)
light_d, dark_d = f"M{X} {Y0}", ""
for f in range(FL):
    s = 1 if f % 2 == 0 else -1
    for _ in range(PER):
        x_ += s * dx
        seg = f"H{x_:.1f}"
        y_ += dy
        seg += f"V{y_:.1f}"
        if y_ < dark:
            light_d += seg
        else:
            if not dark_d:
                dark_d = f"M{x_ - s * dx:.1f} {y_ - dy:.1f}"
            dark_d += seg


def feet(left):
    d = down(left)
    fl, fr = divmod(d / 41, 1)
    if fl >= 12:
        fl, fr = 11, 1
    px = X + (fr if fl % 2 == 0 else 1 - fr) * W
    return round(min(max(px, X + 13), X + W - 18), 1), y(left)


stops = [feet(v) for v in (492, 460, 139, 8, 0)]
IX, IW, IT, IS = 264, 132, 226, 22   # the magnified last ten steps
iy = lambda left: IT + IS * (10 - left)
tick = lambda left, name, num: (f'<path d="M{X - 8} {y(left)}h8" class="ln"/><text x="{X - 13}" y="{y(left) + 5}" text-anchor="end">{name} <tspan class="b">{num}</tspan></text>')
inlabel = lambda left, name, num, i="": f'<text x="{IX + 10}" y="{iy(left) - 6}" class="iw"{i}>{name} <tspan class="b">{num}</tspan></text>'
SHAFT = f'''<svg viewBox="0 0 400 470" role="img" aria-label="A shaft with a staircase, drawn to scale, one step for each degree Fahrenheit. Ice is at the top with 492 steps left, a home freezer at 460, liquid nitrogen at 139, Pluto at 73, a crater on the Moon at 45. A magnified view of the last ten steps shows liquid helium at 8, empty space at 5, the coldest nebula at 2 and the atoms of 2026 almost at the bottom.">
        <circle cx="350" cy="26" r="17" class="sun"/>
        <path d="M0 {Y0}H400" class="ln thick"/>
        <rect x="{X}" y="{Y0}" width="{W}" height="{K * 32:.1f}" class="s2"/><rect x="{X}" y="{y(460)}" width="{W}" height="{K * 321:.1f}" class="s3"/>
        <rect x="{X}" y="{y(139)}" width="{W}" height="{K * 131:.1f}" class="s4"/><rect x="{X}" y="{y(8)}" width="{W}" height="{K * 8:.1f}" class="s5"/>
        <path d="{light_d}" class="st"/><path d="{dark_d}" class="st pale"/>
        <path d="M{X} {Y0}V{y(0)}H{X + W}V{Y0}" class="ln thick"/>
        <path d="M{X + W} {y(10)}L{IX} {IT}V{iy(0)}L{X + W} {y(0)}Z" class="zoom"/>
        <rect x="{IX}" y="{IT}" width="{IW}" height="{IS * 2}" class="s4"/><rect x="{IX}" y="{iy(8)}" width="{IW}" height="{IS * 8}" class="s5"/>
        <path d="{''.join(f'M{IX} {iy(n)}h{IW}' for n in range(1, 10))}" class="st pale"/>
        <text x="{IX}" y="{IT - 9}" class="b">Last ten steps</text>
        {inlabel(8, "Liquid helium", 8, ' id="in3"')}{inlabel(5, "Empty space", 5)}{inlabel(2, "Coldest nebula", 2)}<text x="{IX + 10}" y="{iy(0) - 6}" class="iw" id="in4">Atoms, 2026</text>
        <circle cx="{IX + IW - 14}" cy="{iy(0) - 8}" r="4.5" class="dot"/>
        <text x="{X - 13}" y="{Y0 - 9}" text-anchor="end">Ice <tspan class="b">492</tspan></text>{tick(460, "Your freezer", 460)}{tick(139, "Liquid nitrogen", 139)}{tick(73, "Pluto", 73)}{tick(45, "Moon crater", 45)}
        <g id="kid" transform="translate({stops[0][0]} {stops[0][1]})"><circle cx="11" cy="-10" r="15" class="glow"/><path d="M-3 0v-7M3 0v-7" class="leg"/><path d="M-7-5L-4-18H4L7-5Z" class="coat"/><circle cy="-22" r="5" class="face"/><path d="M-6-22a6 6 0 0 1 12 0z" class="hat"/><path d="M4-14l6 1" class="arm"/><rect x="8" y="-13" width="6" height="8" rx="2" class="lamp"/></g>
      </svg>'''

# ---------- the tricks ----------
dots = lambda pts, c: "".join(f'<circle cx="{a}" cy="{b}" r="5" class="{c}"/>' for a, b in pts)
T1 = ('<svg viewBox="0 0 220 120" role="img" aria-label="Fast bits fly up out of a puddle, slow bits stay in it."><ellipse cx="106" cy="96" rx="84" ry="17" class="water"/>'
      '<path d="M66 78l6-18M104 74l3-30M140 78l9-22M168 82l14-40" class="tail"/>'
      + dots([(74, 53), (108, 37), (152, 49), (185, 34)], "warm") + dots([(48, 95), (74, 101), (100, 94), (126, 102), (152, 95)], "cold") + "</svg>")
T2 = ('<svg viewBox="0 0 220 120" role="img" aria-label="Bits crowded into a small space on the left rush through a narrow opening and spread out on the right.">'
      '<path d="M12 28H82V52H102L122 14H210M12 92H82V68H102L122 106H210M12 28V92" class="wall"/>'
      + dots([(24, 40), (38, 44), (53, 39), (69, 43), (25, 55), (41, 60), (56, 55), (71, 60), (24, 72), (39, 78), (55, 73), (70, 79)], "warm")
      + dots([(132, 38), (168, 28), (200, 50), (146, 64), (182, 76), (134, 90), (206, 96)], "cold") + '<path d="M88 60h18m-6-5l7 5l-7 5" class="arrow"/></svg>')
T3 = ('<svg viewBox="0 0 220 120" class="hx" role="img" aria-label="New warm air flows in through an outer pipe and gets colder along the way. Cold air flows out the other way through the inner pipe.">'
      '<rect x="10" y="18" width="67" height="84" class="h1"/><rect x="77" y="18" width="67" height="84" class="h2"/><rect x="144" y="18" width="66" height="84" class="h3"/>'
      '<rect x="10" y="45" width="67" height="30" class="h2"/><rect x="77" y="45" width="67" height="30" class="h3"/><rect x="144" y="45" width="66" height="30" class="h4"/>'
      '<path d="M10 45H210M10 75H210M10 18H210M10 102H210" class="wall"/><text x="20" y="36">new air in</text><path d="M104 32h40m-7-5l8 5l-8 5" class="arrow"/>'
      '<text x="203" y="65" text-anchor="end">cold air out</text><path d="M112 60H72m7-5l-8 5l8 5" class="arrow"/></svg>')
beam = lambda x1, y1, x2, y2, h: f'<path d="M{x1} {y1}L{x2} {y2}{h}" class="beam"/>'
T4 = ('<svg viewBox="0 0 220 120" role="img" aria-label="Six beams of light point at one atom from all sides.">'
      + beam(18, 60, 86, 60, "m-9-6l10 6l-10 6") + beam(202, 60, 134, 60, "m9-6l-10 6l10 6") + beam(110, 2, 110, 36, "m-6-9l6 10l6-10") + beam(110, 118, 110, 84, "m-6 9l6-10l6 10")
      + beam(44, 104, 91, 74, "m-11 0l12-1l-6 10") + beam(176, 16, 129, 46, "m11 0l-12 1l6-10") + '<circle cx="110" cy="60" r="14" class="cold"/></svg>')
TRICKS = [
    ("Trick one: let it dry", T1, "The fastest bits fly off, the slow ones stay, and slow means cold. You know it from getting out of a pool in the wind.",
     "In your fridge, and in the step that makes the Bose-Einstein condensate."),
    ("Trick two: squeeze and let go", T2, "Squeeze air and it gets warm. Let the warmth go, then let the air out, and it comes out colder than before. You know both halves from a bicycle pump and a tire.",
     "Liquid air, liquid helium, and the record on the space station."),
    ("The helper: a heat exchanger", T3, "A pipe inside a pipe. The cold air going out cools the new air coming in, so every round starts colder than the one before.",
     "It turns trick two from 18 degrees colder into 380."),
    ("Trick three: push back with light", T4, "Light gives an atom a tiny push. With beams from all sides, whichever way the atom goes, it runs into one and slows down.",
     "Only needed for the last eight steps."),
]

# ---------- the chapters ----------
P = lambda *a: a
CH = [
    dict(id="opening", floor=0, big="The question", word=True, cap="How did we get from a block of pond ice to the coldest thing anyone has measured, and what is all that cold good for?",
         h="Opening: the box", a=0, b=70, text=P(
             "On a space station above the Earth there is a cabinet the size of a fridge. In November 2026, scientists told the world what had happened inside. For seven seconds, a tiny cloud of atoms was colder than Pluto and colder than the empty space outside the window. As far as anyone knows, nothing colder has ever been measured. And people made it.",
             "What is cold? Everything is made of tiny bits that never stop moving. In the air around you, they go about 1,000 miles an hour. The slower they move, the colder it is. So cold has a bottom, almost 460 degrees below zero, where they could not go any slower.",
             "Two hundred years ago, the coldest thing you could buy was a block of ice from a pond. From there to the bottom is 492 degrees, so we draw a staircase with 492 steps. Then the five chapter names come up."),
         shot="The station, the cabinet, a glowing dot. Then the staircase, cut open like a dollhouse. A child picks up a lamp and starts down."),
    dict(id="ice", floor=1, big="492", cap="steps left. Ice from a pond, 32 degrees", h="1. The ice", a=70, b=170, text=P(
             "In 1833 a ship leaves Boston for India with 180 tons of pond ice. It will be four months at sea and cross the equator twice, and there is no machine on board.",
             "The plan is to keep the warm out: a wall of planks and tree bark, hay on top, and the blocks packed so tightly that they make one big block. The warm air can only get at the outside. In Calcutta, nearly 100 tons are still ice.",
             "But somebody has to wait for a cold winter, and ice melts at 32 degrees."),
         good="Cold drinks, ice cream, and food that stays fresh in summer.", ask="Can you make cold without a winter?",
         shot="The ship cut open. Hot sun on deck, a white block inside a thick brown wall below."),
    dict(id="fridge", floor=2, big="460", cap="steps left. A freezer at home, 0 degrees", h="2. The fridge", a=170, b=295, text=P(
             "Australia, the 1850s. Ice comes by ship from Boston, more than four months away. The story goes that James Harrison, who printed a newspaper, was cleaning his metal letters with a liquid that dries very fast, and they turned icy cold. That is trick one.",
             "He put it in a loop of pipe. Inside the box, the liquid turns into a gas and takes the warmth along. Outside, a pump squeezes the gas back into a liquid, and the warmth comes out. Your fridge does the same, and that is why its back is warm.",
             "In 1882 a sailing ship takes frozen meat from New Zealand to London, 98 days, right through the tropics. The cold air is supposed to go round the hold, and one day it stops. The captain ties on a rope, climbs in and saws new air holes. He nearly freezes, the crew pull him out, and the meat gets there frozen.",
             "But a fridge needs something that turns back into a liquid when you squeeze it. Air in a warm room doesn’t, however hard you squeeze. Its bits are too fast to stick together."),
         good="Food from the other side of the world, medicine that keeps, and ice rinks in July.", ask="How do you make the air itself cold enough?",
         shot="A kitchen fridge cut open, with the loop. Then the ship, and the captain on his rope."),
    dict(id="air", floor=3, big="139", cap="steps left. Liquid nitrogen, 320 degrees below zero", h="3. The air", a=295, b=415, text=P(
             "Munich, 1895. Carl Linde builds cooling machines for dairies and ice rinks. Now he wants to turn air into a liquid, with trick two. He squeezes the air, waits for the warmth to go, and lets it out. It gets about 18 degrees colder. He needs about twenty times that.",
             "So he adds the heat exchanger, a pipe inside a pipe, and every round starts colder than the one before. A duck’s legs work like that too: the warm blood going down warms the cold blood coming up, so the duck can stand on ice.",
             "On the third day it runs. “Amid rising clouds,” he wrote, “we let the beautiful bluish liquid pour into a large tin bucket.”",
             "But 26 steps further down, nitrogen freezes solid. And two gases have still not turned liquid: hydrogen and helium."),
         good="As liquid air warms up, its gases leave one after another, so you can catch each one. Oxygen for hospitals and rockets, neon for bright signs, and liquid nitrogen, which freezes ice cream into little dots.",
         ask="How do you get to the last gas of all?",
         shot="The pipe in a pipe, with the air going round and getting bluer. Then the bucket in a white cloud."),
    dict(id="helium", floor=4, big="8", cap="steps left. Liquid helium, 452 degrees below zero", h="4. The helium", a=415, b=535, text=P(
             "Leiden, in the Netherlands, the summer of 1908. Heike Kamerlingh Onnes is up before dawn. Helium is still too warm for trick two to work on it. So his plan is a relay race. Liquid air cools hydrogen until trick two can make it liquid. Then liquid hydrogen cools helium until trick two can do it once more.",
             "Evening comes. The helium has gone round twenty times, he is on his last flask of hydrogen, and there is nothing to see in the glass. Then a visitor looks at the thermometer and says it seems to be standing in liquid. Onnes holds up a lamp. There it is, a little teacup full. The same evening, he gets it colder than empty space.",
             "But helium is the last gas to turn liquid. It can take you a few steps further, and after that, whatever touches the atoms warms them up. The first 484 steps took 75 years. The last eight have taken 118 so far."),
         good="Electricity that doesn’t run down. In an ordinary wire something always slows it. In some metals this cold, nothing does. In 1932 a ring with a current going round in it went from Leiden to London in liquid helium, with no battery, and it was still going when it got there. Such a ring is a strong magnet. Today they let doctors look inside you without a cut, and lift a train that has reached 375 miles an hour.",
         ask="How do you cool something without touching it?",
         shot="The lamp, the glass, and the thin line of liquid that suddenly shows. Then the ring, still running, and the train."),
    dict(id="light", floor=5, big="0.00000000002", long=True, cap="steps left. If each step were as high as a stair at home, that is far less than the width of an atom.", h="5. The light", a=535, b=665, text=P(
             "With light. In 1985 a team at Bell Labs in New Jersey points six laser beams at a cloud of atoms. The light is tuned so that an atom only catches the beam it is running into. That is trick three. Carl Wieman, who used it ten years later: “It’s like running in a hail storm so that no matter what direction you run the hail is always hitting you in the face. So you stop.”",
             "But light alone gets stuck, because every push is also a little kick. So trick one comes back. The fastest atoms fly off, like steam from hot chocolate, and the rest get colder. One morning in June 1995, in Colorado, 2,000 atoms stop being a crowd and start to march in step, like one big atom. That is a Bose-Einstein condensate, named after two men who had worked out seventy years earlier that it would happen. The other atoms around it creep along at three feet an hour. A snail is faster.",
             "Then the ground gets in the way. The cloud drops, and a twentieth of a second later there is nothing left to watch. So they take it to a place where nothing drops, a space station, and trick two comes back. They hold the cloud tight with light, let go, and for seven seconds it spreads out and gets colder still. That is the box from the opening.",
             "Nobody can ever reach the bottom. But nobody has found a limit to how close you can get."),
         good="The right time: clocks that toss up a ball of cold atoms, like a fountain, help keep the time your phone shows. A sensor that found a tunnel under the ground, because atoms fall a tiny bit differently above a hole. And the condensate does something stranger. In one, light was slowed from 186,000 miles a second to 38 miles an hour.",
         ask="What could we do with even more cold?",
         shot="An atom as a paper ball in a storm of light, slower and slower. Then a crowd of 2,000 that turns into one shape."),
    dict(id="end", floor=6, big="Even colder", word=True, cap="What would we get if we could go as cold as we like?", h="End: a few dark steps", a=665, b=760, text=P(
             "The slower an atom is, the longer you can watch it fall, and then even a tiny pull shows.",
             "<b>Being built.</b> Near Chicago there is an old shaft, 330 feet deep, a little deeper than our staircase would be. Scientists are going to let clouds of atoms fall down it, colder than outer space. They are looking for dark matter, which nobody has ever seen. And NASA is building a sensor that will feel water under the ground from orbit.",
             "<b>Hoped for.</b> A wire that loses no electricity, even in a warm room. Power from the desert could reach a city across the country. How to make one is too hard for the biggest computers to work out. So scientists let very cold atoms act out what the electricity does, like a play in slow motion, and watch. In 2025 a team got their atoms five times colder than before. To make something that works warm, they first have to go colder.",
             "<b>And as cold as we like?</b> Nobody knows. But nobody knew on the floors above, either. The people who shipped ice were not thinking of rockets. The people who made liquid air were not thinking of hospital scanners."),
         shot="The whole staircase lit up, with a few dark steps below the lamp. Then a kitchen on a hot day. The child opens the freezer and takes out an ice cream."),
]

clock = lambda s: f"{s // 60}:{s % 60:02d}"
rows = []
for c in CH:
    cls = "fig word" if c.get("word") else "fig long" if c.get("long") else "fig"
    side = ""
    if "good" in c:
        side += f'<div class="good"><b>What it gave us</b><p>{c["good"]}</p></div>'
    if "ask" in c:
        side += f'<div><b>It leaves you asking</b><p>{c["ask"]}</p></div>'
    side += f'<div><b>On screen</b><p>{c["shot"]}</p></div>'
    name = {"opening": "the opening", "end": "the end"}.get(c["id"], "the " + c["id"])
    rows.append(f'''<section class="floor f{c["floor"]}" id="{c["id"]}"><div class="in ch">
    <div class="{cls}"><b>{c["big"]}</b><span>{c["cap"]}</span></div>
    <div class="txt"><h3>{c["h"]}</h3><p class="time">{clock(c["a"])} to {clock(c["b"])}</p><div class="track" style="--a:{c["a"]};--b:{c["b"]}"><i></i></div>
      {"".join(f"<p>{t}</p>" for t in c["text"])}
    </div>
    <div class="side">{side}</div>
    <label class="own" for="n-{c["id"]}">Your note on {name}<textarea id="n-{c["id"]}" data-id="{c["id"]}" rows="2"></textarea><span class="said" role="status"></span></label>
  </div></section>''')

FLOORS = [
    dict(n="Ice", left="492 steps left", how="Cut it from a pond in winter, then keep the warm out.", good="Cold drinks, ice cream, fresh food in summer.", stop="It needs a cold winter, and it melts."),
    dict(n="Fridge", left="460 steps left", how="Trick one, let it dry, in a loop of pipe.", good="Food from the other side of the world, medicine that keeps.", stop="It needs a gas that turns liquid when you squeeze it. Air in a warm room doesn’t."),
    dict(n="Air", left="139 steps left", how="Trick two, squeeze and let go, with a heat exchanger.", good="Oxygen for hospitals and rockets, neon signs, liquid nitrogen.", stop="Nitrogen freezes solid 26 steps further down."),
    dict(n="Helium", left="8 steps left", how="Trick two again, as a relay: each cold liquid cools the next gas.", good="Hospital scanners and floating trains.", stop="Helium is the last gas. After it, whatever touches the atoms warms them up."),
    dict(n="Light", left="0.00000000002 steps left", how="Trick three, push back with light. Then tricks one and two once more.", good="The time on your phone, and finding tunnels under the ground.", stop="Nobody can reach the bottom, only get closer."),
]

SRC = [
    ("The opening", [("https://www.science.org/doi/10.1126/science.aea5324", "Science: the record, 5 November 2026"), ("https://www.sciencenews.org/article/lowest-temperature-china-space-station", "Science News: the record, explained"),
                     ("https://www.discovermagazine.com/china-s-space-station-cools-atoms-to-a-record-low-9-7-trillionths-of-a-degree-above-absolute-zero-49926", "Discover: how big the cabinet is"),
                     ("https://www.nasa.gov/missions/station/iss-research/cold-atom-laboratory/the-coolest-experiment-in-the-universe/", "NASA: hummingbirds and snails"),
                     ("https://www.nist.gov/blogs/taking-measure/how-low-can-temperature-go-lord-kelvin-and-science-absolute-zero", "NIST: why cold has a bottom"),
                     ("https://www.almaobservatory.org/en/press-releases/alma-reveals-ghostly-shape-of-coldest-place-in-the-universe/", "ALMA: the coldest nebula")]),
    ("The ice", [("https://todayinsci.com/T/Tudor_Frederic/IceTradeAmericaToIndia.htm", "The report from Calcutta, 1833"), ("https://www.wired.com/2010/09/0913calcutta-ice-ship/", "Wired: how much ice was left"),
                 ("https://www.americanheritage.com/cold-mine?page=show", "American Heritage: ice cream and iceboxes")]),
    ("The fridge", [("https://epress.lib.uts.edu.au/journals/index.php/sydney_journal/article/download/2368/2585", "Sydney Journal: ice from Boston"),
                    ("https://blogs.slv.vic.gov.au/our-stories/victorian-patents-a-window-on-the-past/", "State Library Victoria: Harrison’s machine"),
                    ("https://hec.lrfoundation.org.uk/whats-on/blogs/first-and-famous-dunedin", "Lloyd’s Register Foundation: the captain and the rope"),
                    ("https://www.nzherald.co.nz/the-country/news/pastures-past-new-zealands-first-frozen-meat-shipment-in-1882/MGWJDDCAFNGTXJHC7S36BDFICQ", "NZ Herald: 98 days to London")]),
    ("The air", [("https://www.vhkk.org/page/firmenschr/pdf/Unterlagen/Linde-Chronik.pdf", "Linde’s own chronicle, in German"),
                 ("https://assets.linde.com/-/media/global/engineering/engineering/home/products-and-services/process-plants/air-separation-plants/air-separation-plants-history-and-technological-progress-2019.pdf", "Linde: how the 1895 machine worked"),
                 ("https://www.audubon.org/magazine/how-birds-keep-their-feet-freezing-frigid-temperatures", "Audubon: ducks on ice"),
                 ("https://www.sciencehistory.org/education/scientific-biographies/carl-von-linde/", "Science History Institute: oxygen"),
                 ("https://www.sciencehistory.org/stories/magazine/a-blaze-of-crimson-light-the-story-of-neon/", "Science History Institute: neon signs"),
                 ("https://www.smithsonianmag.com/legacy_blog/is-dippin-dots-still-the-ice-cream-of-the-future/", "Smithsonian: ice cream in dots")]),
    ("The helium", [("https://physicstoday.aip.org/features/little-cup-of-helium-big-science", "Physics Today: that day in Leiden"),
                    ("https://inference-review.com/article/high-temperature-superconductivity", "Inference: the ring that went to London"),
                    ("https://www.siemens-healthineers.com/perspectives/mso-helium-and-mri-technology", "Siemens: helium in scanners"),
                    ("https://www.energy.gov/articles/how-maglev-works", "US Energy Department: floating trains"),
                    ("https://www.guinnessworldrecords.com/world-records/fastest-maglev-train", "Guinness: 375 miles an hour")]),
    ("The light", [("https://www.nobelprize.org/prizes/physics/1997/press-release/", "Nobel Prize 1997: cooling with light"),
                   ("https://www.nist.gov/news-events/news/1995/07/physicists-create-new-state-matter-record-low-temperature", "NIST, July 1995: the hail storm"),
                   ("https://www.nobelprize.org/prizes/physics/2001/press-release/", "Nobel Prize 2001: Bose and Einstein"),
                   ("https://www.nist.gov/atomic-clocks/bringing-atomic-clock-back-life", "NIST: the clocks behind phone time"),
                   ("https://www.birmingham.ac.uk/news-archive/2022/sensor-breakthrough-paves-way-for-groundbreaking-map-of-world-under-earth-surface", "Birmingham: the tunnel"),
                   ("https://news.harvard.edu/gazette/story/1999/02/physicists-slow-speed-of-light/", "Harvard: light at 38 miles an hour")]),
    ("Even colder", [("https://news.fnal.gov/?p=336830", "Fermilab: the shaft near Chicago"),
                     ("https://science.nasa.gov/earth-and-climate/nasa-aims-to-fly-first-quantum-sensor-for-gravity-measurements/", "NASA: feeling water from orbit"),
                     ("https://www.simonsfoundation.org/2025/06/17/physicists-cool-quantum-simulator-to-record-breaking-low-temperatures/", "Simons Foundation: the copy made of cold atoms")]),
]
assert all(u.startswith("https://") for _, l in SRC for u, _ in l)
src = "".join(f'<div><h3>{t}</h3><ul>{"".join(f"<li><a href={chr(34)}{html.escape(u)}{chr(34)}>{n}</a></li>" for u, n in l)}</ul></div>' for t, l in SRC)
tricks = "".join(f'<figure>{s}<figcaption><h3>{t}</h3><p>{p}</p><p class="back"><b>Where it’s used:</b> {b}</p></figcaption></figure>' for t, s, p, b in TRICKS)
import json
template = (pathlib.Path(__file__).parent / "outline_template.html").read_text("utf-8")
page = (template.replace("{{SHAFT}}", SHAFT).replace("{{TRICKS}}", tricks).replace("{{CHAPTERS}}", "\n  ".join(rows)).replace("{{SOURCES}}", src)
        .replace("{{RUN}}", str(RUN)).replace("{{FLOORS}}", json.dumps(FLOORS, ensure_ascii=False)).replace("{{STOPS}}", json.dumps(stops))
        .replace("{{BUTTONS}}", "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{f["n"]}</button>' for i, f in enumerate(FLOORS)))
        .replace("{{LEFT}}", FLOORS[0]["left"]).replace("{{HOW}}", FLOORS[0]["how"]).replace("{{GOOD}}", FLOORS[0]["good"]).replace("{{STOP}}", FLOORS[0]["stop"]))
assert "{{" not in page, page[page.index("{{"):][:60]
OUT.write_text(page, encoding="utf-8", newline="\n")
print(OUT, len(page), "characters;", "chapters:", len(CH), "; stops:", stops)
