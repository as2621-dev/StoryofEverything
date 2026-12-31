"""Used once: turns the page of The Helicopter (outline 2) into outline_template.html for The Map."""
import pathlib

HERE = pathlib.Path(__file__).parent
s = (HERE.parent.parent / "ep-008-helicopter/outline_build/v2/outline_template.html").read_text("utf-8")


def cut(a, b, new):
    global s
    i = s.index(a)
    s = s[:i] + new + s[s.index(b, i):]


def swap(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)


swap("Story of Everything, Episode 8: The Helicopter outline", "Story of Everything, Episode 10: The Map outline")
swap("outline-v2", "outline-v1")
cut('<meta name="claude:search"', '<meta name="viewport"', '<meta name="claude:search" content="Outline for a five-chapter explainer video on maps: from a Babylonian clay map of about 600 BC to the Gaia map of two billion stars of December 2026. Opening in four pictures, five chapters side by side (shadow, orange, triangle, echo, blink), the structure, each chapter with a note box, four spare chapters, decisions and sources. Also known as a video treatment, beat sheet or script plan.">\n')
cut("/* The page climbs", "*{box-sizing", '''/* The page goes where the film goes: clay, hot sand, orange peel, green hills, deep sea, night, then the largest map. */
:root{--bg:#fffaf3;--ink:#2b170b;--soft:#6a4f3d;--link:#8a3c12;--tint:#f6e6d3;--paper:#fffdf8;
  --f0:#e6bd97;--f1:#ffdc85;--f2:#ffd3a0;--f3:#c5e0a5;--f4:#114766;--f5:#0e1430;--f6:#2c1533;--pale:#fff6e8}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#1a110b;--ink:#f8ecdf;--soft:#c9b19d;--link:#f2ab7c;--tint:#2a1b11;--paper:#23170f;
  --f0:#4d2f1a;--f1:#4a3509;--f2:#54300d;--f3:#29401a;--f4:#0d3850;--f5:#0b1028;--f6:#25112b;color-scheme:dark}}
:root[data-theme=dark]{--bg:#1a110b;--ink:#f8ecdf;--soft:#c9b19d;--link:#f2ab7c;--tint:#2a1b11;--paper:#23170f;
  --f0:#4d2f1a;--f1:#4a3509;--f2:#54300d;--f3:#29401a;--f4:#0d3850;--f5:#0b1028;--f6:#25112b;color-scheme:dark}
''')
swap("background:#d8371f;color:#fff;font:800", "background:#3d1e0a;color:#fff3d9;font:800")
swap(".hero{background:var(--sky)}", ".hero{background:var(--f0)}")
swap(".need{background:var(--sky)}", ".need{background:var(--f1)}")
swap(".f4,.f5{--fi:var(--pale)}", ".f4,.f5,.f6{--fi:var(--pale)}")
swap(".f5 .n{", ".f4 .n,.f5 .n{")
swap(";margin-top:calc((4 - var(--i))*24px)", "")
swap("</style>", ".leap svg,.frame figure svg,.spares svg{border-radius:12px}\n.spares{display:grid;gap:26px 22px;margin:22px 0;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}.spares h3{font-size:20px;margin-top:12px}.spares p{font-size:16px;line-height:1.5;margin:0 0 8px}.spares .when{font-size:15px;margin:3px 0 6px}\n</style>")
cut('<p class="ep">', '<div class="leap">', '''<p class="ep">Story of Everything · Episode 10 · The Map, outline 1</p>
  <h1>How do we get from this piece of clay to a map of two billion stars?</h1>
  <p class="lede">With five tricks for places that nobody could go to or measure by hand. The film takes about 13 minutes and is made so that children can follow it. No script is written yet.</p>
  ''')
cut("<figure>{{PAGE}}", "  </div>\n</div></header>", "<figure>{{CLAY}}<figcaption>Babylonia, about 2,600 years ago. The questions on it are ours.</figcaption></figure>\n    <figure>{{STARS}}<figcaption>The newest map of the stars, 2 December 2026</figcaption></figure>\n")
swap("<p>Leonardo tries out his idea. A hand twists the wire of a small paper screw and lets go, and we are on Mars.</p>", "<p>Somebody presses the whole world into clay. Then the clay turns into stars.</p>")
cut("<h2>The trajectory", '<ol class="steps">', '''<h2>The five chapters, side by side</h2>
  <p>Every chapter answers one question with one trick, and you can try the trick at home. Then it runs into the next question.</p>
  ''')
cut('<section class="band tint" id="structure">', "  {{CHAPTERS}}", '''<section class="band tint" id="structure"><div class="in">
  <div class="frame">
    <div>
      <h2>The structure: the clay map</h2>
      <p>On the real clay map, the triangles outside the ring are the lands far away. In our film, five of them are the five things nobody knows yet. After every chapter the clay comes back, one triangle fills with color, and the next one lights up.</p>
      <div class="way">
        <h3>Every chapter goes the same way, for example the echo</h3>
        <dl>
          <dt>A triangle lights up</dt><dd>What is under the sea?</dd>
          <dt>Somebody can’t go there</dt><dd>Marie Tharp is not allowed to work on the ship.</dd>
          <dt>A trick you can try at home</dt><dd>Shout at a wall and wait for the echo.</dd>
          <dt>What it gave us</dt><dd>We know that the continents move.</dd>
          <dt>Back to the clay</dt><dd>The triangle fills with mountains under the sea.</dd>
        </dl>
      </div>
      <p class="wide"><b>The film closes with the same ring.</b> The largest map there is, more than 47 million dots, nearly every one a galaxy, lands exactly on the ring of clay. The clay has its own city near the middle, and the largest map has us.</p>
    </div>
    <div><figure>{{CLAY_END}}<figcaption>The clay map at the end of the film.</figcaption></figure>{{NOTE_STRUCTURE}}</div>
  </div>
</div></section>

<section class="band need" id="need"><div class="in"><div class="card">
  <h2>What I need from you</h2>
  <ol>
    <li>Is this the way you want it to go? Say go in the chat, and I write the script. Or write what to change. There is a box under every chapter.</li>
    <li>The title. I would take <b>Nobody Has Ever Seen Our Galaxy. So Who Drew the Map?</b> You said yes to “Every World Map Is Wrong”, but Vox has a very big film with almost that title. A computer compared six titles with others on YouTube, and these two came out far ahead of the rest. It’s only a guess, not a test with real viewers. Which one do you want?</li>
  </ol>
</div></div></section>

''')
swap("</main>", '''  <section class="band" id="spares"><div class="in">
  <h2>Other chapters you could swap in</h2>
  <p>I would keep the five above. If one of them bores you, take one of these.</p>
  <div class="spares">{{SPARES}}</div>
  {{NOTE_SPARES}}
  </div></section>
</main>''')
cut("<h2>What I decided, and why</h2>", "</div></section>", '''<h2>What I decided, and why</h2>
  <div class="cols two">
    <div><h3>Not the film that Vox has made</h3><p>Vox explains why a flat map of the world must be wrong, and it has been watched almost 24 million times. In ours that is one chapter of five. Our film is about something else: how you make a map of a place that nobody can get to.</p></div>
    <div><h3>No satellites that find your phone</h3><p>They would tell our GPS film, The Dot, once more. The bottom of the sea takes their place. It brings us Marie Tharp, and it looks different from everything else in the film.</p></div>
    <div><h3>The clay is the opening, not a chapter</h3><p>It works like Leonardo’s page in The Helicopter, and it made room for the shadow.</p></div>
    <div><h3>What we know about the clay map</h3><p>We don’t know much about who wrote it, and the tablet says that it was copied from an older one. So the film says “somebody”. It once had seven or eight triangles, and the texts for five of them survive. That’s where our five come from. The film doesn’t call it the oldest map, because there are older maps of towns and fields.</p></div>
    <div><h3>The story of the shadow</h3><p>His own book is lost, and another Greek told it later. Nobody knows exactly how long his unit of length was, and Syene is not exactly where the sun stands straight above you. So the film says “about right” and doesn’t say how close he was.</p></div>
    <div><h3>Marie was not the first to find the mountains</h3><p>People knew since the 1800s that something rises in the middle of the Atlantic. What she found is the valley in it, and the film says it like that. What Bruce says to her comes from Marie. She wrote it down many years later.</p></div>
    <div><h3>Bessel had two rivals</h3><p>Two others measured the distance of a star at almost the same time. So the film doesn’t say that he was the first.</p></div>
    <div><h3>What makes it right for children</h3><p>Mercator was locked up for seven months because of what he believed. It has nothing to do with his map, so we leave it out. The wars are only the reason why the king is in the field and why he runs out of money. The maps have no modern borders. And nobody looks into the sun: the shadow is enough.</p></div>
    <div><h3>Two billion or 2.8 billion?</h3><p>You will see both numbers in the news. The German space center says about two billion stars, and other reports count 2.8 billion stars and other things. The film takes the smaller number. The largest map also has some quasars in it, very bright centers of galaxies far away. That’s why the film says “nearly every one”.</p></div>
    <div><h3>The largest map is not a full circle</h3><p>The telescope hasn’t mapped the whole sky, so the map looks like two wide fans. We are at the point where they meet. The last picture shows it like that, with a ring around it. The clay map on Mars is an idea of ours.</p></div>
  </div>
''')
(HERE / "outline_template.html").write_text(s, "utf-8", newline="\n")
