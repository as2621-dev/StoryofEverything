"""The words of outline 3 of The Trade: the opening, the five things, the proofs, the chapters and the spare chapters."""
P = lambda *a: a
RUN = 915  # seconds

TITLE = "The title. I had an AI compare eight new titles blind with others from the channel. <b>“Why Did NASA Buy Moon Dust for One Dollar?”</b> was the best of them: it won 29 times in 100. The film opens with that dust and answers the question at the end. It isn’t a strong title yet. “Why Is Everything Made in China?” won 86 times, but it no longer fits. Do you like the Moon dust, or should I look for more titles while I write?"

READERS = "An AI critic gave outline 2 between 29 and 31 of 40 points. The new version got 27, and after some changes 28. A script needs 34. The critic wanted to know why anybody sells a promise, how a computer earns money with it, and how we get from the wrench back to the Moon. The film says that now, and I have not had it scored again. What is still missing is work for the script: more pauses, and a moment when everything looks fine before it goes wrong. I didn’t follow one piece of advice: the critic wanted to cut the ship that steers itself. You asked for the future, so it stays. A fact check of chapter 5 and the ending found nothing wrong, but some sentences were too strong. They are corrected."

FRAMES = [
    ("Kenya, about 300,000 years ago. Somebody picks up a black stone.", "A hand holds up a shiny black stone. Behind it lies a grassy plain."),
    ("There is no stone like it around here. It comes from far away.", "A volcano in the distance. A dotted line runs from it across the plain."),
    ("Cut to today: dust from the Moon. The price is one dollar.", "The gray ground of the Moon. A glass jar with dust and a price tag that says one dollar."),
    ("Five small things tell the story. Each one fits in your hand.", "A piece of cotton cloth. On it lie a black stone, a red bead, a peppercorn, a chili and a grain of rice."),
]

STEPS = [
    dict(id="stone", h="The stone", topic="The first swaps", ask="How do you trade with a stranger?", when="Kenya, about 300,000 years ago", far="It came <b>55 miles</b>",
         text="You have a fish and you want a fur. But the man with the fur wants a black stone. Swapping is hard. So people also give presents, and little beads go from friend to friend for more than 200 miles.",
         alt="By a river a woman holds up a fish. A man with a warm fur is thinking of a black stone."),
    dict(id="bead", h="The bead", topic="Harappa and Mesopotamia", ask="Who works for people far away?", when="The Indus and Ur, about 2500 BC", far="It came <b>1,400 miles</b>",
         text="A red bead from the Indus lies in a grave in Iraq. There are whole workshops for beads now. There are donkeys, boats, scales, a translator, and the oldest complaint from a customer that we know of.",
         alt="A lane between brick houses. A man drills a hole into a big red bead. A boat waits on the river."),
    dict(id="pepper", h="The peppercorn", topic="The real Silk Road", ask="Was there really one Silk Road?", when="India, Egypt and Rome, about 2,000 years ago", far="It came <b>5,000 miles</b>",
         text="Pepper from India turns up in the desert of Egypt and in a fort in Britain. It came over the sea, with the wind. The Silk Road was a net, and India was in the middle.",
         alt="The yard of an old temple by the sea. A big jar has tipped over, and pepper runs out."),
    dict(id="chili", h="The chili", topic="The big ships", ask="Why does a ship have to be big?", when="Java, India and the Atlantic, 1513 to about 1800", far="It came <b>10,000 miles</b>",
         text="Chilies come from America. A big ship brought them to India. Big ships make the trip so cheap that even onions are worth it. But they carry people, too.",
         alt="A giant ship with orange sails on a deep blue sea. Next to it a small ship looks like a toy."),
    dict(id="rice", h="The grain of rice", topic="Trade today and tomorrow", ask="How can you sell what isn’t here?", when="Osaka, Ghana and the Space Station, 1750 to tomorrow", far="<b>Nobody knows</b> where it came from",
         text="You sell a promise. Today computers do it, faster than you can blink. The real things come on giant ships, and only a computer knows what’s in which box. And one day some things may just come by e-mail.",
         alt="A port in the evening. A giant ship is coming toward us, with a wall of colored boxes on it. A crane lifts one of them, and nobody sits in the crane."),
]

CH = [
    dict(id="opening", floor=0, a=0, b=49, text=P(
        "Kenya, about 300,000 years ago. Somebody picks up a black stone. It is shiny, and sharp as broken glass. But there is no stone like it around here. Some of these come from 55 miles away. How did this get here?",
        "And today? NASA has ordered dust from the Moon. The price: one dollar. But nobody has managed to get it yet.",
        "How did trade get from a black stone all the way to the Moon? And what will we trade when some of us live on other planets?",
        "Five small things tell the story: a stone, a bead, a peppercorn, a chili and a grain of rice.")),
    dict(id="stone", floor=1, a=49, b=138, text=P(
        "<b>The stone.</b> Did somebody walk for days to fetch it? Or did they get it from people who lived there? Nobody knows. But it may be one of the oldest signs of trade.",
        "In your family you don’t have to trade. Nobody asks you for two apples before you get your dinner. In a small group it was much the same: people shared. Swapping was mostly for strangers. Maybe two groups meet at a river. They don’t speak the same language. So they lay their things on the ground and point.",
        "But swapping is hard. You have a fish, and you want a warm fur. The man with the fur doesn’t like fish. He wants a black stone. So now you have to find somebody who has a black stone and likes fish.",
        "There is another way: presents. In the mountains of southern Africa, archaeologists found tiny white beads made of ostrich eggshell. The oldest are about 33,000 years old, and some come from more than 200 miles away. They were probably presents between friends. If I give you a necklace, you give me something later. And when I have nothing to eat, I can come and stay with you.",
        "How far can a bead like that get?"),
         good="Nobody has to find or make everything alone any more. And you have friends far away.",
         back="The black stone is sewn on in Kenya. The red thread to its volcano is as short as a fingernail.",
         shot="The fish, the fur and the stone go round in a circle, and nobody gets anything. Then a tiny white bead goes from hand to hand, from the desert up into the mountains."),
    dict(id="bead", floor=2, a=138, b=279, text=P(
        "<b>The bead.</b> Ur, in Mesopotamia, where Iraq is today. About a hundred years ago, archaeologists open graves that are 4,500 years old. In some of them they find red beads with white patterns. This stone isn’t from here. How did this get here?",
        "It comes from the cities on the Indus River, about 1,400 miles away. One of them is Harappa. They have brick houses, straight streets and whole workshops for beads. An archaeologist tried to drill such a bead the old way. After an hour, the hole was about as deep as a nickel is thick. A long bead takes days.",
        "Why would anybody do that? Because far away there are people who want them. In a village, everybody makes a little of everything. Here some people make beads, day after day, for customers they will never meet.",
        "There are two ways to get there. One goes over the mountains. In the same graves lie shiny blue stones from Afghanistan. An old poem tells of a king who wants stones like these. They come from a city behind seven mountains, and the people there want grain. So he loads his donkeys and sends them off.",
        "The other way goes along the coast, by boat. That is probably how the red beads come. A king boasts that ships from the Indus tie up at his dock. But how do you trade with people you can’t understand? You bring a translator. And how do you know that nobody cheats? You weigh, and even on an island halfway they use the same weights as on the Indus. And if somebody cheats you anyway? You complain. The oldest complaint from a customer that we know of is written on clay, and it is about bad copper.",
        "And the trip along the coast takes forever. Even much later, an explorer needs thirty months from India to Egypt. Straight across the sea it would be much shorter. But who knows the way?"),
         good="Workshops for customers far away, weights you can trust, and people who speak both languages.",
         back="The bead is sewn on at Ur. One red thread runs along the coast to the Indus. A thin blue one comes over the mountains.",
         shot="The drill turns, the sun crosses the lane, and the hole is hardly deeper. A line of donkeys with sacks of grain climbs over seven mountains, one after the other. Later two men argue with their hands, and the translator stands between them."),
    dict(id="pepper", floor=3, a=279, b=462, text=P(
        "<b>The peppercorn.</b> Egypt, by the Red Sea. In the desert, archaeologists dig up a temple that is about 2,000 years old. In the yard stands a big jar with more than 16 pounds of black pepper, enough to fill a small backpack. It comes from the south of India, almost 3,000 miles away. How did this get here?",
        "An old Greek book tells a story. Guards on the coast of Egypt find a ship with one man on it, half dead. Nobody understands him. So they teach him Greek. And then he says: I’m from India. I got lost. But I can show you the way.",
        "You need the wind. On a hot day at the beach, the sand burns your feet while the water is still cool. Asia is like that sand. In summer the land gets hotter than the sea, and a great wind blows in from the ocean. In winter it turns round. So you sail to India with one wind and come home with the other. The way across takes about forty days.",
        "About a hundred years later, 120 ships a year leave from one port in Egypt. An old bill tells us what a ship like that brings home: ivory, perfume and probably a lot of pepper. It’s worth as much as 7,000 soldiers earn in a year.",
        "People from India come, too. In the tombs of the pharaohs, one of them scratches into the wall: Cikai Korran came here and saw. He does it eight times, once 16 feet up. How did he get up there?",
        "The pepper travels on to Rome, and even to a cold fort in the north of Britain, more than 5,000 miles from home. Cloves come to Rome from even farther away. They grow only on a few small islands in Southeast Asia. Later, sailors from Southeast Asia cross the whole ocean. To this day, people on Madagascar, right next to Africa, speak a language from there.",
        "Maybe you have heard of the Silk Road: one long road from China to Rome. Camels really did carry silk across Asia. But there was never just one road. It was a net, over land and over the sea. And in Roman times, India was in the middle of it, with Rome on one side and Southeast Asia on the other. You have seen the pepper and the ships. And almost 7,000 Roman coins have been found in India. In China, there are hardly any from that time.",
        "But the net ends at the great oceans. What is behind them?"),
         good="Pepper in a fort in Britain, Roman gold in India, and names from India in the tombs of Egypt.",
         back="Threads from Egypt, Rome, Britain and the islands of Southeast Asia all meet in India. One runs straight across the ocean to Madagascar. Now everybody can see the net.",
         shot="The jar tips over, and the pepper rolls out over the cloth, all the way to Britain. In the port stands a Buddha made of marble. Korran sits high up on the wall, scratches his name, and looks down."),
    dict(id="chili", floor=4, a=462, b=630, text=P(
        "<b>The chili.</b> Goa, India, in the 1500s. A cook drops a red chili into the pot. Today hardly anybody can imagine Indian food without it. But her grandmother never saw one. Chilies come from America, more than 10,000 miles away. How did this get here?",
        "On a ship. Sending things by ship is cheap. A Roman price list shows it: for the same money, a sack of grain goes about 30 miles by wagon, or more than 1,000 miles by ship. And with a big ship it’s even cheaper. Take a toy block, and build one that is twice as long, twice as wide and twice as high. You need eight blocks. So a ship like that holds eight times as much. But it doesn’t need eight times as many sailors. One of today’s ships can hold as much as 10,000 trucks, and it needs only 25 people.",
        "Back then, the giants sail in Southeast Asia. In 1513 a Portuguese captain fights a ship from Java. Next to it, he writes, one of his own ships “did not look like a ship at all.” Java’s trading ships can carry as much as 2,000 camels. With so much space, you don’t only carry treasure. You carry rice, onions and chickens, too.",
        "Around the same time, ships from Europe begin to cross the Atlantic. Now America is part of the net, too. Chilies go to India, potatoes go to Europe, and silver from America buys Indian cloth.",
        "But ships like these also carry people. In the 1730s, in West Africa, there is a boy. His father is a prince, and the boy helps take care of the sheep. Then an army comes and takes him to the sea. A man on a ship buys him for four gallons of rum and a piece of cotton cloth. He calls him Venture. That is what traders call goods they hope to make money with. More than 12 million people were put on ships like this.",
        "He has to work in New England for almost thirty years, for nothing. At night he goes fishing, he grows potatoes, and he saves every coin, until he can buy himself free. Then he buys his whole family free, one after the other. Later he tells his story in a book. That is how we know his real name: Broteer."),
         good="Chilies in India, potatoes in Europe. Slavery gave us nothing good. What stays is what Broteer and many others fought for: a person is not for sale.",
         back="The chili’s thread runs from America around Africa to India. The last thing is a name, stitched in by hand: Broteer. It’s the only name on the cloth.",
         shot="Two bars show the old Roman price list: how far the same money takes a sack of grain, by wagon and by ship. The ship from Java slides past the small Portuguese one, and it takes a long time. When we hear “America”, the fold in the cloth is opened. Then a quiet hill with sheep. No chains, and nothing from inside a ship. At the big number the music stops, and for two seconds nobody speaks. After his name it stays quiet for three."),
    dict(id="rice", floor=5, a=630, b=824, parts={0: "How commodities are traded now", 3: "How the things travel now", 6: "What comes tomorrow"}, text=P(
        "<b>The grain of rice.</b> Osaka, Japan, about 1750. The street is full of shouting men who are selling rice. But nobody has any with him, and some of it isn’t even in the city yet. How can you sell something that isn’t here?",
        "You sell a promise: in the fall you’ll get my rice, for the price we agree on today. Now the farmer knows what the rice will bring, and the buyer knows what it will cost. It works because one sack of good rice is like the next. Things like that are called commodities: rice, wheat, oil. And nobody can tell you where the wheat in your bread grew.",
        "Today hardly anybody shouts. About three times out of four, a computer makes the deal, faster than you can blink. It buys a promise and sells it on a moment later for a tiny bit more, again and again. So in one year, Chicago sells promises for more than five times the wheat that grows on the whole Earth.",
        "But the real things still have to travel, and most of them come by ship. One of the biggest ships in the world comes into a new port on India’s pepper coast, with room for 24,000 metal boxes. In a line, they would be 90 miles long. Which one has your shoes in it? Only a computer knows, and it tells the cranes what to do. Many of them drive by themselves. People only watch. If something goes wrong, they grab a joystick.",
        "And if the computers stop? On June 27, 2017, a computer virus gets into Maersk, the biggest shipping company in the world. One screen after the other goes black. The ships are fine, but when they come into port, nobody knows what’s in the boxes. The cranes stop. Thousands of trucks have to turn back.",
        "Then they find one last computer that still has the address book of all the others. It’s in Ghana, and it was off because the power was out. The Internet there is too slow, so somebody flies its disk to Nigeria, and somebody else takes it on to England. From hand to hand, like the little white bead. And the boxes move again.",
        "And tomorrow? One ship in Japan already steers itself from port to port. The sailor on the bridge only watches. It stops in Osaka, too, where the men once shouted in the street.",
        "But does everything have to travel? In 2014 there is a test. An astronaut on the Space Station needs a wrench, and a rocket can take months. So people on Earth send only the plan, and a 3D printer up there makes the wrench in four hours. How did this get here? By e-mail."),
         good="You can eat bread without knowing a farmer, and your shoes find their way across half the Earth. But when the computers stop, everything stops.",
         back="We want to sew on the grain of rice, but nobody can say where its thread begins. So the threads run everywhere at once, until the cloth is full. Little lights run along them: the ships. The wrench floats above the cloth. It is the only thing without a thread.",
         shot="Flags on the hills turn into radio towers: the price once took four minutes to the next big city, and now it takes four thousandths of a second from Chicago almost to New York. Two computers sell each other the same sack of wheat, faster and faster, and the sack never moves. In the port, a woman from a fishing family watches the cranes. When the screens go black, the music stops, and for two seconds it’s quiet. We follow the disk from hand to hand through two airports. At the end the wrench grows layer by layer and floats away."),
    dict(id="end", floor=6, a=824, b=915, text=P(
        "But Moon dust doesn’t come by e-mail. The Moon is 239,000 miles away, almost ten times around the Earth. NASA doesn’t really need the dust. It wants to show that you can buy and sell things up there. In March 2025 a little rover arrives to get it. But its lander falls on its side, and the rover can’t get out. NASA is still waiting. Only small and precious things are worth such a trip, just like the red beads back then.",
        "And Mars? The trip takes more than half a year, and Earth and Mars are in the right places for it only every 26 months. So people will wait in port again, as they did for the wind. But a plan gets there in less than half an hour. And what they can’t print, maybe they’ll swap with their neighbors.",
        "The stars are too far for our ships. But a message gets to the nearest one in a little over four years. So maybe there we will trade songs and ideas.",
        "We have already sent some. In 1977 two golden records left the Earth, with music, the song of birds, and hello in 55 languages. Maybe one day somebody finds one, turns it over, and asks: How did this get here?"),
         back="The red thread leaves the cloth, goes past the Moon and out to the stars.",
         shot="The lander lies on its side in the gray dust. Then the golden record turns in the light of a strange star, and a hand reaches for it. The hand has only three fingers. Last, the logo card."),
]

# six pictures for chapter 5, two for each of the three things the owner asked for
NOW = [
    ("How commodities are traded now", [
        ("street", "Osaka, about 1750. They sell rice that isn’t here.", "Evening in Osaka. Men shout and hold up papers. On a roof a man waves a big flag."),
        ("deal", "Today one computer sells the wheat on to the next. The sack never moves.", "Two computers look at each other, and each one says: Sold! Between them stands a sack of wheat with a spider’s web on it.")]),
    ("How the things travel now", [
        ("desk", "South India, 2025. The cranes drive by themselves. Nine women work here, and seven of them come from the fishing village next door.", "A woman sits in front of two big screens, with one hand on a joystick. On the screen a crane lifts a red box, and nobody sits in it."),
        ("disk", "June 2017. The disk from Ghana goes from hand to hand.", "At an airport at night one person gives a disk to another. A sign says London, and a plane takes off.")]),
    ("What comes tomorrow", [
        ("ship", "Japan, 2026. The wheel turns by itself. The first load was motorbikes.", "A ship with colored boxes in front of a mountain with snow. The wheel turns by itself, and a sailor holds a cup of tea."),
        ("wrench", "2014. The plan came by e-mail, and a 3D printer made the wrench.", "On the Space Station an astronaut reaches for a floating white wrench. Next to it a printer is making another one. A dotted line with an envelope comes from the Earth.")]),
]

PROOFS = [
    ("For the real Silk Road", [
        ("jar", "Pepper in the desert", "More than 16 pounds of black pepper from the south of India, in a temple yard on the coast of Egypt. No bigger pile has been found in the old Roman world.", "https://en.wikipedia.org/wiki/Berenice_Troglodytica", "A big jar in a pit in the sand. Black pepper runs out of it."),
        ("bill", "A bill on papyrus", "The goods on one ship from India were worth about nine million sesterces. That was a year’s pay for more than 7,000 Roman soldiers. On board were 167 elephant tusks, perfume and probably a lot of pepper.", "https://dlib.nyu.edu/awdl/isaw/isaw-papers/8/", "An old sheet of papyrus with writing. Next to it two elephant tusks, a small bottle and some pepper."),
        ("fleet", "120 ships a year", "They sailed from one port in Egypt to India. The Greek writer Strabo heard it when he traveled there with the Roman governor.", "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Strabo/2E1*.html", "120 little ships in ten rows."),
        ("names", "Names in the tombs", "Visitors from India left about 30 texts in six tombs in Egypt’s Valley of the Kings. Researchers told the world about them in February 2026. And in the port by the Red Sea, a marble statue of the Buddha was dug up in 2022.", "https://www.smithsonianmag.com/smart-news/this-traveler-from-india-graffitied-his-name-on-five-ancient-tombs-in-egypts-valley-of-the-kings-2000-years-ago-180988318/", "A dark tomb in the light of a torch. A small man looks up at scratches high on the wall."),
        ("coins", "The coins", "A historian counted 5,728 silver and 1,243 gold coins from early Rome that were found in India. In China there are hardly any from that time: one expert says none, another lists 16.", "https://art.torvergata.it/bitstream/2108/89095/1/Julio-Claudian%20denarii%20and%20aurei%20in%20Campania%20and%20India.pdf", "On the left plate 70 gold dots for India, one for every 100 coins. On the right plate one tiny dot for China."),
        ("borneo", "Cloves and a language", "Cloves grew only on a few small islands in Southeast Asia. In the 300s, a church in Rome got 150 pounds of them a year. And people on Madagascar speak a language from there to this day. Its closest relative is spoken on Borneo, 4,500 miles away.", "https://en.wikipedia.org/wiki/Malagasy_language", "The Indian Ocean. A red thread runs from Borneo across the water to Madagascar."),
    ]),
    ("For the big ships", [
        ("price", "A Roman price list, 301", "The money that takes a sack of grain from Egypt to Rome by ship, more than 1,000 miles, gets it only about 30 miles on a wagon.", "https://mail.classics.domains.skidmore.edu/lit-campus-only/primary/translations/Diocletian%20Price%20Edict%20Kropoff%202016.pdf", "Two bars, drawn to scale: a long one for the ship and a very short one for the wagon."),
        ("jong", "A letter from 1513", "A Portuguese captain writes about a giant warship from Java. Next to it, one of his own ships “did not look like a ship at all.”", "https://en.wikipedia.org/wiki/Djong", "A letter with a drawing: a giant ship, and next to it a very small one."),
        ("crew", "25 people", "That was the crew of the Ever Given, a ship with room for as much as 10,000 trucks can carry. In 2021 all 25 came from India.", "https://en.wikipedia.org/wiki/Ever_Given", "A huge ship full of boxes. Above it stand 25 people, everybody who works on board."),
    ]),
]

SPARES = [
    ("beach", "The beach", "An old Greek book tells it: sailors lay their goods on a beach in Africa and go back to their ship. People come out of the trees and lay gold beside them. Nobody says a word, and nobody cheats.",
     "This was the opening of outline 1. I took it out, because you wanted to start with the very first people, and this was only about 2,400 years ago. It fits into the first chapter.", "An empty beach. Pots, jars and rolls of cloth stand in a row on the sand. Two sailors walk back to their boat."),
    ("singer", "The singer and her chickens", "A singer from Paris gave a concert on an island in the Pacific. People paid with what they had: 3 pigs, 23 turkeys, 44 chickens and 5,000 coconuts. She couldn’t eat all that.",
     "Children will love it, and it shows why swapping is hard. But it happened in the 1800s, so I took it out of the first chapter.", "A singer under a palm tree. Around her stand chickens, a pig and a pile of coconuts."),
    ("box", "The box", "In 1956 a trucker named Malcom McLean sends off a ship with 58 big metal boxes. Today the same box fits on a ship, a train and a truck, and nobody has to unpack it on the way.",
     "It shows how the metal boxes in chapter 5 began. It could go before that chapter.", "A crane lifts a red metal box from a truck onto a ship full of boxes."),
    ("salt", "The salt and the gold", "West Africa, 1324. Slabs of salt cross the Sahara and are traded for gold. King Mansa Musa brought so much gold to Cairo, people said later, that it lost value there.",
     "You wanted Africa’s merchants in the film. This could come between the peppercorn and the chili.", "White slabs of salt on one side of a scale, gold on the other."),
    ("oil", "The oil nobody wanted", "Traders pass a promise of oil on like a hot potato. Whoever holds it at the end has to come and get the oil. On April 20, 2020, the oil tanks in the United States are almost full, and suddenly nobody wants it. That day, oil there costs less than nothing.",
     "This was in chapter 5 of outline 2. It made room for the ships and the future. It could come back after the computers that trade wheat.", "Three traders throw a hot piece of paper to each other. Behind them stand oil tanks that are full to the top."),
    ("fish", "The sardines", "South India, 1997. Eleven fishermen can’t sell their sardines, and dump them back into the sea. Less than ten miles away, people are waiting for fish and go home with nothing. Nobody knew. Then come cell phones, and the fishermen call from their boats and ask who needs fish.",
     "It shows how a message can be worth as much as the thing. It could go into chapter 5, before the port on the same coast.", "A fisherman stands in a boat full of sardines and holds a phone to his ear. On the beach people wave with empty baskets."),
]
