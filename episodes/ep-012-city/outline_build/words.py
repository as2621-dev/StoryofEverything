"""All the words of outline 3: what the film says, the pictures beside it, what the girl sees from the highest place, the owner's changes, questions, spare chapters, decisions."""
P = lambda *a: a

# The highest place of each time: picture, place, when, what she sees, people here, people on the whole Earth in millions (= grains of wheat; two numbers = books disagree)
VIEWS = [
    dict(id="camp", at="By the fire", when="23,000 years ago", stand="She doesn’t even stand up.", here="14", earth=3),
    dict(id="village", at="The hill above the village", when="12,000 years ago", stand="She sees everybody.", here="about 200", earth=4),
    dict(id="uruk", at="The temple in Uruk", when="5,000 years ago", stand="People are too small to tell who is who.", here="about 40,000", earth=(14, 45)),
    dict(id="mohenjo-view", at="The high part of Mohenjo-daro", when="4,500 years ago", stand="She sees streets and roofs, all the way to the river.", here="about 40,000", earth=(20, 57)),
    dict(id="vijaya-view", at="A hill in Vijayanagara", when="500 years ago", stand="For the first time she can’t see everybody.", here="250,000 to 500,000", earth=500),
    dict(id="ny-view", at="The tallest building in New York", when="1908", stand="People look like bread crumbs.", here="more than 4 million", earth=1700),
    dict(id="tokyo", at="A tower in Tokyo", when="Today", stand="The city has no end.", here="33 million", earth=8200),
]

CH = [
    dict(id="opening", h="Opening", when="A lake, 23,000 years ago. Then Tokyo, today",
         pics=[("camp", "A camp by a lake. She can see everybody without standing up.", 0), ("tokyo", "Tokyo, today. The city has no end.", 1)],
         text=P(
            "An evening by a lake, 23,000 years ago. A girl sits by the fire. To see everybody she lives with, she doesn’t even have to stand up: her grandmother, her father, her cousins. Only her mother is in the hut, because a baby is coming. Fourteen people. On the whole Earth there isn’t one city.",
            "The same girl, but today, in Tokyo. To see everybody who lives here, she takes an elevator, almost 1,500 feet up. It isn’t enough. The houses go on as far as she can see. 33 million people live here.",
            "How did we get from her fire to this city?",
            "It took five simple things: a baby, a seed, a list, a brick and a loaf of bread. And in every age the girl climbs to the highest place, because she wants to see everybody.")),
    dict(id="baby", h="The baby", q="Why do we live together at all?", when="The same camp, 23,000 years ago",
         pics=[("baby", "The next morning. Now they are fifteen.", 0)],
         text=P(
            "The women have gone into the hut. The girl waits outside and puts one more branch on the fire. Then she hears it, very small: a cry. Now they are fifteen.",
            "The camp is real. Six huts of branches stood here by the Sea of Galilee, in today’s Israel. Later the lake covered them with mud, and that’s why something is still left.",
            "Almost everywhere in the world, somebody is there to help when a baby is born. And the help goes on. A baby horse can run with the herd after a few hours. A child needs about a year just to walk. Try to cook dinner with a baby on your arm. Now do it every day, for years.",
            "So the women stay close together and take turns. The BaYaka in the forests of Congo still hunt and gather. There, up to 15 people a day look after one small child. Among the Hadza in Tanzania, grandmothers dig up roots for the whole family. Maybe that’s why people live together: nobody can raise a child alone.",
            "But a group can’t get too big. In most places the food around a camp is soon gone, and then everybody has to walk on. Sometimes, when there is plenty to eat, more than a hundred people come together. They make friends and marry, and that’s how many small camps become one tribe.",
            "And how many people are there on the whole Earth? Nobody counted them, but maybe three million. Let’s take one grain of wheat for every million people. That’s three grains. The girl can hold all of us in her hand.",
            "For almost all of our time on Earth, everybody lives like this. What could make them stop walking?")),
    dict(id="seed", h="The seed", q="Why did we stop walking?", when="The same lake, 12,000 years ago",
         pics=[("village", "From the hill she sees the whole village.", 0)],
         text=P(
            "The same lake, 11,000 years later. By a stream stands a village of round stone houses, with maybe 200 people. Here they find enough to eat: gazelles, fish and wild grain. They grind the grain on a flat stone that weighs 200 pounds. You don’t carry a thing like that around. These people want to stay.",
            "One of the wild grasses here is wheat. The girl runs her hand along it, and the grains fall off. That’s how the plant spreads its seeds. But on a few plants the grains stay on, and those are the ones people carry home. Later they plant some of them, year after year. After a very long time, almost all their wheat holds on tight. It can’t spread its seeds any more. Now it needs us.",
            "You would think life gets easier now. But people have to clear away stones for the wheat, pull out weeds and carry water. Did we tame the wheat, or did the wheat tame us?",
            "Then why doesn’t everybody go back? Because of the babies. A mother who walks all day carries her child until it is about four. Two are too heavy. So hunters and gatherers have a child about every three or four years. In a village it is about every two. More children need more bread, so people make bigger fields. Soon there are far too many of them to live from wild plants.",
            "The girl climbs the hill above the village. Up here she can still see everybody, 200 people. And on the whole Earth? Four grains. But the villages grow, and one day nobody knows everybody any more. How do you share your food with people you don’t know?")),
    dict(id="list", h="The list", q="How can 40,000 strangers live together?", when="Uruk, Iraq, 5,000 years ago",
         pics=[("uruk", "Uruk, from the stairs of the temple. Next to her a man writes a list on clay.", 0)],
         text=P(
            "Uruk, in the south of today’s Iraq, 5,000 years ago. Boats glide through canals. About 40,000 people live here. Almost everybody you meet is a stranger.",
            "The girl’s father makes bowls all day. He has never planted anything. So she takes a bowl and goes to the big storehouse to get some barley. But who has already had some? And how much is for her? Nobody can remember that for so many people.",
            "What do you do when you go shopping and it’s too much to remember? You write a list. The man at the storehouse uses what lies by the river: clay. He presses signs into it, one for barley, others for how much. Then it dries, and it won’t forget. That’s how writing begins here: with lists. And the girl gets her barley.",
            "On one of these old lists is a name: Kushim. That was somebody who looked after the barley, enough to fill 800 bathtubs. It may be the oldest name that we can still read. And it isn’t the name of a king.",
            "Another list has more than a hundred jobs, with a leader of the city, a leader of the plow and even a leader of the lambs. One person bakes, one builds and one makes the bowls, and they all need each other. That’s how 40,000 strangers can live together. But now a few give the orders, and many carry the baskets.",
            "The temple stands higher than everything else. The girl climbs its stairs, as far as they let her. From here people are so small that she can’t tell who is who. And on the whole Earth? A pinch of grain. But all 40,000 people down there drink, wash and go to the toilet. If it all stays in the streets, they get sick. Where can it go?")),
    dict(id="brick", h="The brick", q="How do you build a clean city, and then a thousand towns?", when="Mohenjo-daro and Harappa, 4,500 years ago",
         pics=[("mohenjo-street", "A street in Mohenjo-daro. The water from the houses runs away under the lids.", 0), ("mohenjo-view", "The city from its high part, with the big bath.", 4)],
         text=P(
            "This is a bathroom, and it is 4,500 years old. The girl pours a jar of water over her hands. It runs over the brick floor and out through the wall, into a covered channel in the street. Her little clay ox slips in, too, and it’s gone. Almost every house here has a bathroom like this, and many have a toilet.",
            "This is Mohenjo-daro, by the river Indus, in today’s Pakistan. There are around 700 wells. Clean water comes up close to the house, and dirty water runs away outside.",
            "And it isn’t just one city. In Harappa, more than 300 miles away, the bricks have the same shape, twice as long as they are wide. You know that from building blocks: if all the pieces fit, many people can build together, even if they never meet. They build more than a thousand towns and villages, many of them in today’s India.",
            "Nobody has found a palace here, or the grave of a king. And nobody can read their writing. But in the drains the diggers found something that everybody understands: toys made of clay. So even then, children took their toys into the bathroom.",
            "The girl climbs up to the high part of the city. She sees straight streets and brick houses, all the way to the river. And on the whole Earth? Still only a pinch. But then it rains less and less, and the fields give less food. That’s probably why the people move away, to smaller villages. Bricks can keep a city clean, but they can’t feed it. Where does all the bread come from?")),
    dict(id="bread", h="The bread", q="How do you feed millions of people?", when="Vijayanagara, India, 500 years ago, to New York, 1908",
         pics=[("vijaya-market", "The market in Vijayanagara. A traffic jam of oxen.", 0), ("vijaya-view", "A visitor from Portugal wants to see the whole city. But it goes on behind the hills.", 1),
               ("ny-street", "New York, 1908. She carries the bread home.", 4), ("ny-view", "From the tallest building in the world.", 6)],
         text=P(
            "India, 500 years ago. A traffic jam! The street is so full of oxen that the girl can’t get through. They carry food into Vijayanagara, probably the biggest city in India. More than 250,000 people live here, some say twice as many. The market has oranges and limes, pearls and rubies, and roses everywhere. A visitor once wrote that people here need roses as much as food.",
            "Another visitor, from Portugal, climbs a hill to see the whole city, and the girl goes with him. But it goes on behind the next hills. For the first time she can’t see everybody. And on the whole Earth? About 500 grains, a spoonful.",
            "How do you feed so many? If you carry grain a long way, you eat some of it yourself, and so does your ox. The farther you walk, the less is left. So it helps that there are fields right inside the city walls, with canals that bring them water. But all the grain is cut by hand, and that is slow.",
            "Try it with a football field. With a sickle, a curved knife, you don’t even finish half of it in a whole day. So most people have to work in the fields. Even around 1800, more than nine out of ten people on Earth still live in the country.",
            "Virginia, 1831. A machine rattles through a field of grain, pulled by horses. In one afternoon it cuts as much as twelve people with sickles in a whole day. Cyrus McCormick builds it, together with Jo Anderson, who has to work for his family as a slave. Later McCormick gets rich, and for a long time only he gets the credit.",
            "Now fewer people are needed in the fields, and many go to the city to look for work. New York, 1908. The girl carries a loaf of bread home. Carts with apples and fish stand in the street, laundry hangs between the houses, and a train rattles by over her head. The neighbors come from Italy, Russia, Ireland and China. The flour comes by train, from a thousand miles away.",
            "In a hundred years New York has grown from about 100,000 people to more than four million. The girl takes the elevator up the tallest building in the world. From here, people look like bread crumbs. And on the whole Earth? 1,700 grains, a handful.")),
    dict(id="end", h="The end", when="Today, and then Mars",
         pics=[("heap", "Every grain is a million people.", 0), ("mars", "Mars, some day. She can see everybody again.", 3)],
         text=P(
            "Today one machine cuts enough wheat for 70 loaves of bread in nine seconds. And almost half of all people on Earth live in a city. New York, London, Mumbai, Tokyo: millions and millions of people, side by side.",
            "So that’s how we got here: with a baby, a seed, a list, a brick and a loaf of bread.",
            "And on the whole Earth? More than 8,000 grains. They don’t fit in the girl’s hand any more. You can bake a small loaf of bread from them.",
            "In Mumbai a mother cooks lunch for her son in his office. A man on a bicycle picks up the box, and it goes on the train, from hand to hand, right across the city. At noon it stands on the right desk, and the food is still warm. The girl by the fire got her food from people she knew. Here strangers bring it.",
            "And it goes on. Since this film began, more than 3,000 babies have been born. If people ever live on Mars, it will start small again.",
            "A cold evening on Mars, some day. A girl sits by a lamp. She doesn’t have to climb anywhere. She can see everybody. Fourteen. Then, behind a door, she hears it, very small: a cry. Fifteen.")),
]

HEAD = "How did we get from 14 people around a fire to cities with millions?"
LEDE = "This is the film with your changes: the words we will say, and the first pictures next to them. It takes about 13 and a half minutes."
# what the owner asked for -> what is here now: (picture or nothing, heading, text)
NEW = [
    ("mohenjo-street", "Harappa and Mohenjo-daro instead of Turkey", "They are chapter 4 now, The brick. We see a bathroom, water that runs away under the street, and bricks that fit together like building blocks."),
    ("vijaya-market", "An old Indian city instead of Rome", "It’s Vijayanagara, 500 years ago: a traffic jam of oxen, roses and rubies in the market, and houses that go on behind the next hills. Vijayawada is a city of today, so I think you meant this one. Its ruins are called Hampi."),
    ("ny-street", "New York in the 1900s", "It’s New York in 1908, with pushcarts, laundry over the street and the tallest building in the world. London is gone."),
    (None, "The same girl in every age", "She stays, always with the red band in her hair and in the clothes of her time. Page 3 shows all eight of her."),
    (None, "No more counting at night", "Now she climbs to the highest place of her time and wants to see everybody. And one grain of wheat stands for every million people on Earth. Page 2 shows how that works."),
    (None, "Pictures with the words", "Here are 12 stills, each next to the words we say. They show the look. They are not the final pictures of the film."),
]
GROW = [
    "In every age the girl climbs to the highest place, because she wants to see everybody. By the fire she doesn’t even have to stand up. Later she needs a hill, then the stairs of a temple, then a tower. In India she can’t see everybody for the first time. In Tokyo the city has no end.",
    "And at the end of each chapter we ask: how many people are there on the whole Earth? One grain of wheat stands for a million people. By the fire that’s three grains, and they lie in her hand. Today it’s more than 8,000. That’s enough for a small loaf of bread.",
]
HEAPS = [("23,000 years ago", "3 grains"), ("12,000 years ago", "4 grains"), ("5,000 years ago", "a pinch"), ("4,500 years ago", "still a pinch"), ("500 years ago", "a spoonful"), ("1908", "a handful"), ("Today", "a small loaf of bread")]
AGES = ["By the lake, 23,000 years ago", "The village, 12,000 years ago", "Uruk, 5,000 years ago", "Mohenjo-daro, 4,500 years ago", "Vijayanagara, 500 years ago", "New York, 1908", "Tokyo, today", "Mars, some day"]
ASK = [
    "<b>Is this the film?</b> Say go in the chat, or tell me what to change. After your go I check every word one last time, before anything is recorded.",
    "<b>Vijayanagara or Pataliputra?</b> Pataliputra is even older. Today it’s Patna. About 2,300 years ago it was maybe the biggest city on Earth. But we know very little about its streets and markets, so I took Vijayanagara.",
]
TITLE = "The title so far: “We Lived in the Wild for 300,000 Years. Then We Built Cities. Why?”"
SPARES = [
    ("Pataliputra", "India, 2,300 years ago", "A Greek visitor writes about a wooden wall with 570 towers and 64 gates. Today the city of Patna stands on top of it, so there is hardly anything left to see. It could take the place of Vijayanagara."),
    ("The elevator", "New York, 1854", "Elisha Otis stands on a platform high above the crowd and has the rope cut. The platform stops. Now people dare to build higher houses. It could come before New York in 1908."),
    ("The town that exploded", "Shenzhen, China, 1980 to today", "In 1980 it’s a town of 30,000 people, with villages around it. Forty years later more than 17 million people live there. It could come before the end."),
]
DECIDED = [
    ("The order", "The film goes forward in time. Uruk is about 600 years older than Mohenjo-daro, so the list comes first and the brick after it."),
    ("Where Harappa lies", "Harappa and Mohenjo-daro lie in today’s Pakistan, and the film says so for Mohenjo-daro. But more than a thousand towns and villages belonged to them, and many of them are in today’s India, for example Dholavira, Lothal and Rakhigarhi."),
    ("How big Vijayanagara was", "Nobody knows exactly. Books say 250,000 to 500,000 people. Some say that only Beijing was bigger, others just count it among the ten biggest cities. So the film says “probably the biggest city in India”. In 1565 the city was destroyed in a war. The film leaves that out."),
    ("The two visitors", "Domingo Paes from Portugal was there around 1520. The sentence about the roses is about 80 years older. Abdur Razzak from Persia wrote it."),
    ("Numbers from long ago", "They are estimates. For the time by the fire, most researchers say two to eight million people on Earth, some say fewer than one million. For the time of Uruk they say 14 to 45 million. That’s why the film says “maybe” and “a pinch”."),
    ("What is made up", "The girl and her family, the scene at the storehouse and the clay ox in the drain. But diggers really did find clay toys in the drains."),
    ("Children are watching", "The birth is only heard. Everybody wears clothes. That Jo Anderson was a slave is said in one plain sentence."),
    ("The pictures", "They show the look, and in the film they will be drawn again. One mistake is still in them: in the village you see clay pots, and people there had none yet."),
    ("What is still open", "A strict test reader gave an earlier version of these words 26 of 40 points. I rewrote the weak parts. The new words haven’t been scored yet, because too little of this week’s quota is left. A script needs 34, so that comes before any voice."),
    ("The book you named", "The question “Did we tame the wheat, or did the wheat tame us?” is an idea from <i>Sapiens</i> by Yuval Noah Harari. The rest comes from the pages listed below."),
]

if __name__ == "__main__":
    n = {c["id"]: sum(len(p.split()) for p in c["text"]) for c in CH}
    s = sum(n.values())
    print(n, s, f"{s / 140:.2f} minutes")
