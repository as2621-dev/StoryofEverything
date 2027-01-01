"""All the words of outline 2: the opening in four pictures, the five steps, the chapters, the spare chapters."""
P = lambda *a: a

FRAMES = [
    ("23,000 years ago. A girl counts the people in her camp on her fingers. Fourteen.", "Night. A girl sits by a fire and counts on her fingers. Behind her are huts of branches and a few people."),
    ("A spark flies up from the fire into the dark.", "The fire is far below now. A spark rises into the night sky."),
    ("The spark becomes a light in a window, then millions. Tokyo, tonight.", "A city at night with hundreds of lit windows. One window is brighter than all the others."),
    ("Five things made a city out of a camp.", "Five round pictures: a baby, an ear of wheat, a house with a ladder on the roof, a clay tablet and a loaf of bread."),
]

STEPS = [
    dict(id="baby", h="The baby", q="Why do we live together at all?", when="By a lake, 23,000 years ago", far="She counts for <b>15 seconds</b>",
         text="Because nobody can raise a child alone. The women stay close together, help when a baby comes, and take turns. But when the food around the camp is gone, everybody has to walk on.",
         alt="Early morning by a lake. In front of a hut of branches a woman holds a newborn baby. Other women, a grandmother with roots and children stand around her."),
    dict(id="seed", h="The seed", q="Why did we stop walking?", when="The same lake, 12,000 years ago", far="She counts for <b>3 minutes</b>",
         text="People find a place with enough food and stay. Then they start to sow wheat. It is more work than hunting. But mothers who stay have more children, and soon there is no way back.",
         alt="A hand runs along a golden ear of wheat, and grains fall off. Behind it are round stone houses on a hill."),
    dict(id="roof", h="The roof", q="How do you live with so many neighbors?", when="Turkey, 9,000 years ago", far="She counts for <b>up to 2 hours</b>",
         text="Wall to wall, without a single street. You walk over the roofs and climb down a ladder. The daughters seem to stay with their mothers. But every family does everything by itself, and in the end people leave.",
         alt="White houses stand wall to wall without streets. A girl runs over the roofs. Smoke and ladders come out of holes in the roofs."),
    dict(id="clay", h="The clay", q="How can 40,000 strangers live together?", when="Uruk, Iraq, 5,000 years ago", far="She counts for <b>11 hours</b>",
         text="They share the work, and they write down who gets what. That is how writing begins there: with lists on clay. But bread for a really big city has to come from far away.",
         alt="A hand presses signs into a clay tablet. Behind it are palm trees, a canal with a boat and a big mud-brick building."),
    dict(id="bread", h="The bread", q="How do you feed a million people?", when="Rome, 2,000 years ago, to London, 1900", far="She counts for <b>11 days</b>, then <b>75</b>",
         text="With ships, because a ship doesn’t eat. But there are wars, and fewer ships come. Rome gets empty, and cows stand in its middle. Then machines and trains come, and cities can grow again.",
         alt="Red evening light. A big ship with a square sail unloads sacks of grain in front of tall brick houses."),
]

CH = [
    dict(id="opening", floor=0, h="Opening", text=P(
            "A night by a lake, 23,000 years ago. A girl sits by the fire and counts the people in her camp. Her father, her grandmother, her cousins. And her mother, who is in the hut, because a baby is coming. Fourteen. On the whole Earth there isn’t one city.",
            "A spark flies up from the fire. High in the air it turns into a light in a window. Next to it is another one, then a hundred, then millions, one light for every person. This is Tokyo, tonight. 33 million people live here. The girl counted her camp in fourteen seconds. To count all of these people, one every second, day and night, she would need more than a year.",
            "How did we get from her fire to this city?",
            "It took five simple things: a baby, a seed, a roof, a piece of clay and a loaf of bread.")),
    dict(id="baby", floor=1, text=P(
            "The women have gone into the hut. The girl waits outside and puts one more branch on the fire. Then she hears it, very small: a cry. Now they are fifteen.",
            "The camp is real. Six huts of branches stood here by the Sea of Galilee, in the north of today’s Israel. Later the lake rose and covered them, and that’s why something is still left.",
            "Almost everywhere in the world, somebody is there to help when a baby is born. And the baby goes on needing help. A baby horse can run with the herd a few hours after it is born. A child needs about a year just to walk, and many more before it can find its own food. Try to cook dinner with a baby on your arm. Now do it every day, for years.",
            "So the women stay close together and take turns. The BaYaka in the forests of Congo still hunt and gather. There, up to 15 people a day look after one small child, and older children help, too. The Hadza in Tanzania have grandmothers who dig up roots for the whole family. Maybe that’s why people live together in the first place: nobody can raise a child alone.",
            "But a group can’t get too big. In most places the food around a camp is soon gone, and everybody has to pack up and walk on. The Hadza do that every month or two. Only now and then, when there is enough for everybody, do more than a hundred people come together. They make friends and marry, and that’s how many small camps become one tribe. Then they split up again, because a hundred people eat a place empty much faster than fifteen.",
            "For almost all of our time on Earth, everybody lives like this. What could make them stop walking?"),
         good="Nobody has to raise a child alone. And children learn from many people, not only from their parents.",
         back="Fifteen seconds, fifteen small lights. Everything around them is dark.",
         shot="We wait outside the hut with the girl. We don’t see the birth, we only hear the cry. Then the sun comes up over the lake."),
    dict(id="seed", floor=2, text=P(
            "The same lake, 11,000 years later. By a stream stands a village of round stone houses, with maybe 200 people. Here they find enough to eat without walking on: gazelles, fish and wild grain. They grind the grain on a flat stone that weighs 200 pounds. You don’t carry a thing like that around. These people want to stay.",
            "One of the wild grasses here is wheat. A girl runs her hand along it, and the grains fall off. You can try that with grass in the summer. It’s how the plant sows itself. But on a few plants the grains stay on, and those are the ones people carry home. Later they sow some of them, too, year after year. After a very long time, almost all their wheat holds on tight. It can’t sow itself any more. Now it needs us.",
            "You would think life gets easier now. But we clear away stones for the wheat, pull out weeds and carry water. Did we tame the wheat, or did the wheat tame us? In the Philippines, researchers looked at a people where some farm and some still hunt and gather. The farmers work about 30 hours a week away from home, the others about 20.",
            "Then why doesn’t everybody go back? Because of the babies. A mother who walks all day carries her child until it is about four. Two are too heavy. So hunters and gatherers have a child about every three or four years. In a village it is about every two. More children need more bread, so people make bigger fields. Soon there are far too many of them to live from wild plants.",
            "To count her village, the girl needs about three minutes. But the villages grow and grow. Where do you put so many people?"),
         good="Bread, a house that stays, and room for more children.",
         back="Three minutes, 200 lights. And the next night they are still in the same place.",
         shot="A hand runs along the wheat, and the grains fly off. On the next plant they stay on. Then one plant becomes a whole field. When we ask who tamed whom, the name of the book, <i>Sapiens</i>, stands in the corner."),
    dict(id="roof", floor=3, text=P(
            "A girl wants to visit her friend. She climbs up a ladder and out through the hole in the ceiling, where the smoke goes out, too. She runs over the neighbors’ roofs and climbs down another ladder. There are no streets here. The houses stand wall to wall, like the cells in a honeycomb. The roofs are the street.",
            "This is Çatalhöyük, in today’s Turkey, about 9,000 years ago. Maybe 700 people live here, maybe 8,000. The experts don’t agree. Nobody has found a palace, and most houses are about the same size. And old DNA gives us a hint about the families: it looks as if the daughters stay in their mother’s house, and the men move in.",
            "Imagine a school without hallways. To get to your class, you climb in through the ceiling. And it works, for more than a thousand years. The families paint pictures on their walls, and your best friend lives only a few roofs away.",
            "But the trash lies right beside the houses, and so do the pens for the animals. It must smell terrible. The girl has to fetch firewood, and the way gets longer and longer. And still every family does everything by itself. It bakes its own bread and keeps its own grain, and as far as we know, nobody has the job of cleaning up.",
            "At night the girl lies on the roof and counts. If there are really 8,000, she needs more than two hours. In the end people leave the old town and live in smaller places again. If every family does everything by itself, how can a town ever get bigger?"),
         good="Friends next door, pictures on the walls, and a town that lasts for more than a thousand years.",
         back="Up to two hours, if she doesn’t fall asleep. The lights touch each other, because there is no street between them.",
         shot="The whole town from above, white in the sun. The girl runs, and smoke comes up between her feet."),
    dict(id="clay", floor=4, text=P(
            "Uruk, in the south of today’s Iraq, a little more than 5,000 years ago. Boats glide through canals. About 40,000 people live here. Almost everybody you meet is a stranger.",
            "The potters live in a part of the city of their own. One of them makes bowls all day. He has never planted anything, and now his daughter is hungry. There is barley in the big storehouse. But how much has come in? Who has already had some? And how much is for her?",
            "What do you do when you go shopping and it’s too much to remember? You write a list. In Uruk they use what lies by the river: clay. They press signs into a small, flat piece, one for barley, others for how much. Then it dries, and it won’t forget. That’s how writing begins here: with lists.",
            "On one of these old lists is a name: Kushim. That was somebody who looked after the barley, enough to fill 800 bathtubs. It may be the oldest name that we can still read. And it isn’t the name of a king.",
            "Another one is a list of more than a hundred jobs. There is a leader of the city, a leader of the plow and even a leader of the lambs. There are priests, metalworkers and potters. One person bakes, one builds and one makes the bowls, and they all need each other. That’s how 40,000 strangers can live together. But they are not equal any more. A few give the orders, and many carry the baskets.",
            "To count them all, the girl needs eleven hours. But the city can only grow as long as there is enough bread. Grain from far away has to be carried, and whoever carries it eats from the sack. So does a donkey. The farther they walk, the less is left."),
         good="Writing, and jobs. One person can make bowls all day, because somebody else bakes the bread.",
         back="Eleven hours. Now the lights stand in long lines, along the canals.",
         shot="A hand presses signs into wet clay, so close that you see the lines of the skin. The clay dries, and the hand is gone. The signs stay."),
    dict(id="bread", floor=5, text=P(
            "Rome, almost 2,000 years ago. About a million people live here, and they want bread every day. The fields around the city are not enough. So ships bring the grain, from Egypt and North Africa. A ship doesn’t eat. The wind pushes it. To send grain across the whole sea costs less than to pull it 75 miles on a cart. Ship after ship comes in, and it looks as if Rome will always be this big. To count everybody, the girl needs eleven days.",
            "Then enemies take North Africa, and fewer ships come. There is war in Italy, too, and more and more people leave. At one point only about 30,000 are left. Now one night of counting is enough. Where the temples and the big market stood, cows eat grass.",
            "So how can a city get that big and stay that big? A few farmers would have to make bread for a lot of people. But imagine you have to cut a football field of grain by hand. With a sickle, a curved knife, you don’t even finish half of it in a whole day. That’s why, even around 1800, more than nine out of ten people on Earth live in the country, and most of them work in the fields.",
            "Virginia, 1831. A machine rattles through a field of grain, pulled by horses. In one afternoon it cuts as much as twelve people with sickles cut in a whole day. Jo Anderson, who is forced to work as a slave, helps Cyrus McCormick build it. In the end McCormick gets rich, and for a long time only he gets the credit.",
            "Now fewer people are needed in the fields, and many go to the city to look for work. Trains bring them their food, even fresh milk. In a hundred years London grows from one million people to six and a half million. To count them, the girl would need 75 days."),
         good="Food for people who have never seen a field. So they can be doctors, singers or bus drivers.",
         back="Rome shines, eleven days of lights. Then one after the other goes out, and it stays dark for a long time. Then London lights up, bigger than anything before.",
         shot="The busy harbor in red evening light. Then the same city, quiet and green. Nobody speaks for two seconds, and a cow chews. Then the machine comes."),
    dict(id="end", floor=6, text=P(
            "Today one machine cuts enough wheat for 70 loaves of bread in nine seconds. And tonight, almost half of all people on Earth live in a city, and many others in a town. London, New York, Mumbai, Tokyo: millions and millions of people, side by side.",
            "So that’s how we got here. Babies kept us together, and wheat made us stay in one place. We built roof next to roof. With lists on clay, strangers could share the work. And ships, machines and trains brought enough bread for all of them.",
            "In Mumbai a mother cooks lunch for her son in his office. A man on a bicycle picks up the box. It goes on the train, from hand to hand, right across the city. At noon it stands on the right desk, and the food is still warm. The girl by the fire got her food from people she knew. Here a stranger brings it.",
            "And next? If people ever live on Mars, it will start small again. First maybe four people, later maybe fourteen.",
            "A cold night on Mars, some day. A girl sits by a lamp and counts the people around her. Fourteen. Then, behind a door, she hears it, very small: a cry. Fifteen."),
         back="More than a year for Tokyo. Then the picture goes dark, and there are fifteen small lights again.",
         shot="Beside each city stands how many people live there: London 10 million, New York 14, Mumbai 20, Tokyo 33. The biggest of all is Jakarta, with 42. Then the five things light up again, one after the other. On Mars people unload a roof, seeds, bread and a long list, and each thing lights up, as in the opening. One place stays dark, and nobody says so. Then a girl, a lamp, and people in a circle around it. It is quiet. We hear the cry, and the last place lights up. We rise into the dark until fifteen small lights are left. Last, the logo card."),
]

SPARES = [
    dict(id="stones", h="The giant stones", when="Göbekli Tepe, Turkey, about 11,500 years ago", text="Hunters put up stone pillars three times as tall as a person, before there were real farms. For a long time people thought that nobody lived there. Now houses have been found beside the pillars, too.",
         swap="Could take the place of The roof. It is a big mystery, but nobody knows for sure what the place was for.", alt="People pull a giant T-shaped stone upright with ropes. Other stones already stand in a circle."),
    dict(id="coin", h="The coin", when="Lydia, in today’s Turkey, about 2,600 years ago", text="A small lump of gold and silver with a lion on it. Even the smallest one was worth too much for a loaf of bread. But with coins you can trade with somebody you will never see again.",
         swap="Could take the place of The clay. But the film about trade (episode 9) is the better home for it.", alt="A big coin with a lion’s head. Behind it are market stalls."),
    dict(id="up", h="The elevator", when="New York, 1854", text="Elisha Otis stands high up on a platform and has the rope cut. It drops a few inches and stops. Now people trust elevators, and cities can grow into the sky.",
         swap="Could take the place of The roof, as the last chapter. Then we see New York grow, but the first towns are missing.", alt="A man with a top hat stands on a platform high up. The rope above him has been cut, but he does not fall."),
    dict(id="giant", h="The town that exploded", when="Shenzhen, China, 1980 to 2020", text="In 1980 this is a small town of about 30,000 people, with many villages around it. Forty years later more than 17 million live there. A child who was born there could watch the whole story of this film in one life.",
         swap="Could take the place of London. It shows how fast it goes today, but it happens in factories, not with bread.", alt="On the left a few small houses by the water, on the right the same place full of towers."),
]

TITLE = "<b>The title.</b> “We Lived in the Wild for 300,000 Years. Then We Built Cities. Why?” It asks your question, and it is the strongest of 23 that I tried. In our test, where an AI picks between two titles, it won 56 of 100 times. The old one, about what is under a city, won 95 times, but it doesn’t fit this story."

DECIDED = [
    ("Your idea about the babies carries the whole film", "It begins with a birth and ends with one. And it is well supported. Researchers looked at 296 peoples, and only in 24 of them do some mothers give birth alone. In 2025 others read the old DNA from Çatalhöyük. When people in one house were related, then mostly through the mothers. So it looks as if the daughters stayed and the men moved in. So your women who stay together are in chapter 3, too. One thing is different from how you told it. The help came first and held small groups together for a very long time. The villages came much later, where there was enough food to stay. So the baby is in chapter 1, and it comes back in chapter 2, because mothers who stay in one place have more children."),
    ("The book", "It is <i>Sapiens</i> by Yuval Noah Harari. I don’t have the whole book. I read the parts he has put on his own website. The film takes two ideas from it: a tribe has to help raise a child, and the question who tamed whom, we the wheat or the wheat us. There the name of the book stands in the picture. The facts all come from other places. In one spot I don’t follow the book: it gives Kushim 29,086 measures of barley, and that is probably a typing mistake for 28,086."),
    ("10 to 15 people", "That is a small camp, but a real one. Among the Ju/’hoansi in southern Africa a camp had about 17 people, among the Hadza about 29. The girl in the film counts fourteen, and then fifteen."),
    ("A lake, not a jungle", "You wrote “jungles”. This camp is by a lake because it was really found there, with huts, beds of grass and fireplaces. The forest is in the film, too, with the BaYaka in Congo."),
    ("What is made up", "The girls, the potter and his daughter, and the birth in that camp. The camp, the village, the towns, the tablets and the numbers are real."),
    ("It was not a straight line", "Two researchers, David Graeber and David Wengrow, say that some peoples gave up farming again, and that some big places had no king. So the film never says that everybody became a farmer. In today’s Ukraine there were places with maybe 15,000 people before Uruk. That’s why the film doesn’t call Uruk the first city."),
    ("Çatalhöyük", "The number of people is a real fight between experts: 600 to 800, or 3,500 to 8,000. The film says both. They also don’t agree how often people were ill there, so the film leaves that out. The DNA shows who was buried in the same house, and later on many of them were not related at all. That the men moved in is what the researchers read from it. The film says that people leave for smaller places in the end. One of them was right next door, on the other side of an old stream."),
    ("Kushim", "It could be a person or the name of an office, so the film says “it may be the oldest name”. Where the tablet was found is not certain either. It is probably from Uruk. The bathtubs are my own sum, with 170 liters in each."),
    ("Rome", "A million is an estimate, and some say only 450,000. Rome didn’t shrink only because of the grain, so the film names the wars, too. And some historians say that grain ships still came for years, only fewer. So the film doesn’t say that they stopped. The enemies in North Africa were the Vandals. The film leaves the name out, because children know that word for something else. Between Rome and London there were giant cities in Iraq and China. To stay short, the film leaves them out, but it doesn’t say that there were none."),
    ("Today’s cities", "The numbers are from the United Nations, from November 2025. They count in a new way: where people live close together, no matter where a city officially ends. That’s why Jakarta is the biggest now, and Tokyo is third. Others count differently and get other numbers. So the numbers only stand in the picture, and Tokyo’s is the only one that is spoken."),
    ("Jo Anderson", "He was enslaved and helped to build the machine. The film says so in one sentence. Without him the story would not be honest."),
    ("The lunch boxes in Mumbai", "Many films still say 200,000 a day. After the pandemic it is about 50,000, and the carriers are about 3,000. The film gives no number."),
    ("A baby on Mars", "Nobody knows yet if a child can grow up healthy there. The end is a dream, and the film says “some day”."),
    ("What makes it right for children", "We wait outside the hut and only hear the cry. No war is shown, and nobody dies in the film."),
    ("What the critics said", "I had an AI score this outline four times while I was working on it. The first three versions got 32, 33 and 31 of 40 points, and the last one got 34. A script needs 34. After that I changed about ten sentences it didn’t like, and that was not scored again. It still finds The roof the weakest chapter, and would rather have The elevator in New York. I kept The roof, because you asked how villages became cities. If you want New York instead, write it in your notes."),
    ("Mistakes in the facts", "Another AI looked for mistakes and found ten points. I looked them up, and nine of them led to a change. The tenth, about Shenzhen, was already right on the page."),
    ("The first outline", "It was about what is under a city: water, dirt, trains, floods. It is saved. If you like, it can become its own film later."),
]
