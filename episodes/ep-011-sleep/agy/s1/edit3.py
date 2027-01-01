"""Small repairs on draft_3.md before the critics read it."""
import pathlib
f = pathlib.Path("draft_3.md")
t = f.read_text("utf-8")
E = [
    ("In Greece, about 350 BC, sick people went to sleep in a temple.", "In Greece, about 350 BC, sick people spent the night in a temple."),
    ("So he built a better one, a drum with paper around it, eight feet long, like a big sofa.", "So he built a better one, a drum as long as a big sofa, with paper all around it."),
    ("If the body just follows the day around it, it would get used to the new one.", "If the body just followed the day around it, it would get used to the new one."),
    ("One of Kleitman's students, Eugene Aserinsky, had found a very old machine in a basement. It could draw brain waves, and he wanted to try it out on his son Armond, who was eight.",
     "Eugene Aserinsky, one of Kleitman's students, wanted to know what our eyes do while we sleep. In a basement, he found a very old machine that could draw it. He tried it out on his son Armond, who was eight."),
    ("On Mars, even the night is different, because a day there is about forty minutes longer than ours.", "But wherever we go, we have to take our sleep along, even to Mars. A day there is about forty minutes longer than ours."),
    ("If people could sleep through it, the way bears sleep through the winter, the spaceship could be a third lighter, say engineers in Europe.",
     "If people could sleep through it, the way bears sleep through the winter, they would need less room and less food. The spaceship could be a third lighter, say engineers in Europe."),
]
for a, b in E:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
f.write_text(t, "utf-8", newline="\n")
print("done", len(E))
