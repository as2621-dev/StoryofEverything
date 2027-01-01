"""draft_4.md -> draft_5.md: shorter, and the wording the sources allow."""
import pathlib
t = pathlib.Path("draft_4.md").read_text("utf-8")
E = [
    # 1a: the hall stood beside the temple
    ("sick people spent the night in a temple. They brought a gift, and in the evening they lay down in a long hall.",
     "sick people spent the night at a temple. They brought a gift, and in the evening they lay down in a long hall."),
    # 2a tighter
    ("His father, Alfred Loomis, was so rich that he had his own laboratory, in a stone house like a castle. And he wanted to see what a brain does all night.",
     "His father, Alfred Loomis, wanted to see what a brain does all night. He was so rich that he had his own laboratory, in a stone house like a castle."),
    ("But most doctors did not believe it. Loomis thought that their machines were just not good enough. So he built a better one, a drum as long as a big sofa, with paper all around it.\n\nThe drum turned, and the pens drew. If Henry's brain switched off, they would have nothing to draw.",
     "But most doctors did not believe it.\n\nLoomis thought that their machines were just not good enough. So he built a better one, a drum as long as a big sofa, with paper all around it. If Henry's brain switched off, the pens would have nothing to draw."),
    # 2b
    ("One night, his father played a trick on him.", "Once, his father played a trick on him."),
    ("The brain does not switch off, then. At night, it works in a different way. But what tells it when it is time, the sun outside or something inside us?",
     "So the brain does not switch off. But what tells it when it is time to sleep, the sun outside or something inside us?"),
    # 5a: the sentence about what doctors asked before goes
    ("For a long time, doctors asked what was worrying these people. But a bad dream that keeps coming back can also be like a habit. The brain has practiced it, so it can practice something better, too.\n\nIn 1987, two doctors in New Mexico told people how. In bright daylight, change your bad dream any way you wish.",
     "A bad dream that keeps coming back can be like a habit. The brain has practiced it, so it can practice something better, too. In 1987, two doctors in New Mexico told people how.\n\nIn bright daylight, change your bad dream any way you wish."),
    ("Children who tried this in a study had fewer nightmares,", "Children who tried this in a small study had fewer nightmares,"),
    # 5c: the eyes explained once
    ("The young man with the video game knew that he was dreaming, because he had practiced. His arms and legs were shut off, but his eyes were not. So he answered with his eyes.",
     "Your arms and legs are shut off. But your eyes are not. That is how the young man with the video game could answer."),
    # 6c + 6d
    ("The trip to Mars takes half a year or more. If people could sleep through it, the way bears sleep through the winter, they would need less room and less food. But nobody can do that yet.",
     "The trip to Mars takes half a year or more. Maybe one day, people will sleep through it, the way bears sleep through the winter. Nobody can do that yet."),
    ("And maybe one day, you will choose your dream before you turn off the light.", "And maybe one day, you will choose your dream before you turn off the light."),
]
for a, b in E:
    assert t.count(a) == 1, a[:80]
    t = t.replace(a, b)
pathlib.Path("draft_5.md").write_text(t, "utf-8", newline="\n")
