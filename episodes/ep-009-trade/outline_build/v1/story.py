"""The words of outline 1 of The Trade: the opening in four pictures, the five steps, the chapters and the spare chapters."""
P = lambda *a: a
RUN = 815  # seconds

TITLE = "The title. I had an AI compare 14 titles blind with others from the channel. <b>“Why Is Everything Made in China?”</b> was far ahead: it won 86 times in 100. But this outline doesn’t answer it. The best one that fits the film as it is, <b>“What Will We Trade With Aliens?”</b>, won 23 times in 100. I’d take China and make the film answer it: the opening asks about the label on the box, and the box chapter gets a part on why so many factories are in China. China is in the story from the second chapter on. The film would be about half a minute longer. Is that all right, or do you want the aliens?"

FRAMES = [
    ("Sailors lay their goods in a row on the sand and go back to their ship.", "An empty beach. Pots, jars and rolls of cloth stand in a row on the sand. Two sailors walk back to their boat."),
    ("Smoke goes up. People come out of the trees and lay down gold.", "Smoke rises behind the goods. A woman bends down and lays gold beside them."),
    ("Is it enough? The sailors look at it and wait until it is.", "The goods and a small pile of gold lie on the sand. The ship waits out on the water."),
    ("Cut to today. A box comes down in the same spot. Again nobody is there.", "A garden. A drone high up lowers a box on a wire onto the grass."),
]

STEPS = [
    dict(id="swap", h="The swap", ask="What if they don’t want what I have?", when="Kenya, 300,000 years ago, to an island in the Pacific", far="Gets as far as <b>you can go yourself</b>",
         text="A fish for a pot. It only works if the other person wants a fish. So people pick things that everybody wants, such as salt, shells and gold.",
         alt="In a sunny village a man holds up a fish. A woman with a pot is thinking of a basket."),
    dict(id="chain", h="The chain", ask="How do I reach someone on the other side of the world?", when="From China toward Rome, 97", far="Gets <b>4,000 miles</b> across the land",
         text="Hardly anybody goes the whole way. Silk goes from hand to hand, and every hand keeps a share. The people in the middle like it that way.",
         alt="Night in the desert. Three camels with loads walk in a line under the moon."),
    dict(id="wind", h="The wind", ask="How do I carry more?", when="Africa, India and Malacca, 1414 to 1498", far="Reaches <b>a whole ocean</b>",
         text="The wind turns twice a year and carries ships full of cotton cloth, gold and once even a giraffe. While they wait for it, strangers become neighbors.",
         alt="A ship with a big sail in a colorful port. A giraffe stands on its deck."),
    dict(id="price", h="The price", ask="Can everything be bought?", when="West Africa and New England, about 1735 to 1798", far="Reaches <b>every ocean</b>",
         text="Silver buys things everywhere now. Then traders buy people too. A man named Broteer tells us himself what that meant, and how he got free.",
         alt="Evening on a green hill. A boy stands with his flock of sheep and looks out over the land."),
    dict(id="box", h="The box", ask="Why does it take so long?", when="New Jersey, 1937, to every port today", far="Reaches <b>every port on Earth</b>",
         text="A truck driver waits a whole day while men carry his cotton onto a ship. Why not lift the whole truck? One box that fits truck, train and ship changes everything.",
         alt="A crane lifts an orange metal box from a truck. Behind it stands a wall of boxes in many colors."),
]

CH = [
    dict(id="opening", floor=0, a=0, b=75, text=P(
        "A beach in Africa, more than 2,400 years ago. An old Greek book tells this story. Sailors from far away lay their goods in a row on the sand. Then they go back to their ship and make smoke.",
        "People come out of the trees. They look at the goods, lay some gold beside them, and walk away. Now the sailors come back. Not enough? Then they go back to the ship and wait for more. Nobody says a word, and nobody cheats.",
        "Today. High above a garden, a drone stops and lets a box down on a wire. Whoever made the thing inside will never meet the person who opens the box.",
        "How do we get from that beach to a world where everybody trades with everybody? And how will we trade when some of us live on other planets?",
        "It takes five steps: the swap, the chain, the wind, the price and the box.")),
    dict(id="swap", floor=1, a=75, b=185, text=P(
        "Kenya, about 300,000 years ago. Somebody is making a sharp tool out of shiny black stone. It is glass from a volcano, and there is none around here. Some of it comes from 55 miles away, a walk of two or three days. Did they walk there themselves, or did they get it from people who lived there? Nobody knows for sure. But it is one of the oldest signs that people may have traded.",
        "In your family you don’t have to trade. Nobody asks you for two apples before you get your dinner. In a small village it was much the same: people shared, and they remembered who had helped them. Swapping was mostly for strangers.",
        "And swapping is hard. You have a fish, and you want a pot. But the potter doesn’t like fish. She wants a basket. So now you have to find somebody who has a basket and likes fish.",
        "Even much later, a singer from Paris had this problem. She gave a concert on an island in the Pacific, where people had hardly any money. So they paid her with 3 pigs, 23 turkeys, 44 chickens and 5,000 coconuts. She couldn’t eat all that, so she fed the fruit to the pigs.",
        "There is a way out: take something that almost everybody wants, and that keeps. Salt, shells, silver. On the beach it was gold. But you still have to go there yourself. What if the thing you want is 4,000 miles away?"),
         good="Nobody has to make everything alone any more.",
         back="The first stitches: from the volcano to the lake in Kenya, and at the beach. The thread is still short.",
         shot="The fish, the pot and the basket go round in a circle, and nobody gets anything. Then the singer, with more and more chickens around her."),
    dict(id="chain", floor=2, a=185, b=310, text=P(
        "China, the year 97. A general sends out a man named Gan Ying. He is to find the great empire at the other end of the world: Rome. In Rome, rich people wear silk from China, and hardly anybody there knows how it is made. One Roman writes that people comb it off the leaves in a forest.",
        "Gan Ying crosses deserts and mountains. After thousands of miles he stands by a sea, and he asks the sailors to take him on. They shake their heads. “The ocean is huge,” they say. With good wind it takes three months, there and back. With bad wind it can take two years, and some men get so homesick that they die. Gan Ying turns round and goes home. Nobody tells him that by land, Rome’s border is much closer.",
        "Why did they scare him? We don’t know. But silk went through their country, and they earned money from it. If China and Rome had met, who would still have needed them?",
        "That is how the Silk Road worked. It was not one road, and hardly anybody went the whole way. One trader took the silk to the next town and sold it, and the next one took it further. Send a bag of candy through your class, and let everybody take one. What is left for the last row? On the Silk Road, too, every hand kept a share. So the longer the way, the more the silk cost.",
        "A camel carries about 400 pounds, and on the way it needs food, water and rest. A ship can carry as much as 500 camels. And what moves it costs nothing."),
         good="Silk went west, glass and gold went east, and with them went ideas from one end of the world to the other.",
         back="The thread runs from China to Rome, but in many short pieces. Each piece is knotted to the next one.",
         shot="Gan Ying looks out over the water, and then he turns round. After that, one roll of silk goes from hand to hand through six towns, and its price goes up at every stop."),
    dict(id="wind", floor=3, a=310, b=455, text=P(
        "China, 1414. A giraffe walks through the crowd. Nobody here has ever seen one. People say it is a qilin, a magic animal from their old stories, and the emperor has it painted. It is a present from the ruler of Bengal, and it was born in East Africa. How do you get a giraffe across an ocean?",
        "You wait for the wind. On a hot day at the beach, the sand burns your feet while the water is still cool. Asia is like that sand. In summer the land gets hotter than the sea, and a great wind blows in from the ocean. In winter it turns round and blows back. It does that every year. So a ship goes out with one wind and comes home with the other.",
        "In between, everybody has to wait, often for months. And where people from everywhere wait, a city grows. One of them is Malacca in Southeast Asia. A thousand merchants from Gujarat in India live here, and thousands of their sailors come and go. There is porcelain from China, nutmeg from the islands and perfume from Arabia. Gold and ivory from Africa go to India on the same wind. But what almost everybody wants is cotton cloth from India. It is light and bright, and people wear it from Egypt and East Africa all the way to Java.",
        "Calicut, India, 1498. For the first time, ships from Europe have come all the way round Africa. Their captain, Vasco da Gama, wants spices. For the king he has striped cloth, six hats, six washbasins, some sugar, oil and honey. The king’s men look at it and laugh. The poorest merchant gives more than that, they say. It should be gold.",
        "It is the fish and the pot again: Europe wants what India has, but India doesn’t want hats. It wants gold and silver. And Europe gets them on the other side of another ocean, the Atlantic."),
         good="Cities where strangers live side by side, and food, cloth and stories from three continents.",
         back="The thread goes out over the ocean and comes back, out and back, from Africa to India to Malacca, like the wind.",
         shot="The giraffe goes on board. Then one day in the port of Malacca, from the first boat to the evening lamps. The king’s men hold up a hat and laugh."),
    dict(id="price", floor=4, a=455, b=630, text=P(
        "High up in South America there is a mountain full of silver. The Spanish take it in 1545, and later they force the people who live there to dig the silver out. It becomes coins, and soon you can pay with them in America, in Europe and in China. Now silver can buy almost anything. And then traders buy people too.",
        "In America, Europeans have taken land to grow sugar, tobacco and cotton. They want others to do the work, for nothing. So their ships sail to Africa, and there they buy people who were captured in wars and raids. From now on these people belong to somebody, like a thing, and so do their children.",
        "This is Broteer. His father is a prince, and for a year the little boy helps take care of forty sheep. He is back home when an army comes, and he is taken to the sea. A man on a ship buys him. Later Broteer told what the man gave for him: “four gallons of rum, and a piece of calico.” Calico is cotton cloth. It has its name from Calicut, the city in India. The man takes away his name, too. He calls him Venture. That is a word for a risky deal.",
        "More than 12 million people were put on ships like this. Almost two million of them did not live to see the other side.",
        "Broteer has to work in New England for almost thirty years. How does somebody who owns nothing buy himself free? At night he goes fishing and earns a little money of his own. He saves every coin, until it is enough. Very few people ever got that chance. Then he buys the freedom of his two sons, his wife Meg and his daughter. In the end he has a farm and three houses. “My freedom is a privilege which nothing else can equal,” he says. Nothing is worth more.",
        "People fought against slavery from the first day. They ran away, they told their stories, and in Haiti they won their freedom and made a country of their own. Others joined them. In Britain, children gave up cakes and sweets, because the sugar came from slavery. But many people got rich from it, and they held on. In Brazil it ended only in 1888."),
         good="Silver coins that people took all around the world. Slavery gave us nothing good. What stays is what Broteer and many others fought for: a person is not for sale.",
         back="The thread crosses the Atlantic. At both ends a name is stitched, by hand: Broteer. It is the only name on the whole cloth.",
         shot="We see Broteer on his hill, then his face, then his farm. No chains, and nothing from inside the ship. When the big number comes, the music stops, and for two seconds nobody speaks. After the last sentence it stays quiet for three."),
    dict(id="box", floor=5, a=630, b=740, text=P(
        "Slavery is over, but cotton still crosses the oceans, and people still carry it onto the ships by hand. A trucker named Malcom McLean told this story many years later. In 1937 he brings a load of cotton to a pier in New Jersey, and he waits most of the day. And while he sits there, he thinks: why don’t they just lift up my whole truck?",
        "If you move to a new house, you don’t carry every spoon and every sock to the car. You put them in boxes. But ships were still loaded piece by piece: sacks, barrels, crates. They spent as much time in port as at sea, and a lot got stolen.",
        "It is 1956. Malcom’s first ship leaves with 58 big metal boxes. Loading a ship by hand costs almost six dollars a ton. With his boxes, his people say, it costs 16 cents. But a box is only good if it fits everywhere, and every company builds its own. They argue for years. Then Malcom’s company lets everybody use its best part for free: the corners that lock the boxes together. Today the same box fits on ships, trains and trucks all over the world.",
        "Not everybody was happy. Most dockworkers were not needed any more.",
        "Today one ship can carry as much as 12,000 trucks. Look at the label in your T-shirt. The cotton may have grown in one country and been sewn in another, before it crossed the ocean to you. But a box needs a port. What if there is none?"),
         good="Your shoes, your phone and your bananas can come from the other side of the world, and the trip costs only a little.",
         back="Suddenly the thread goes everywhere, back and forth, until the whole cloth holds together.",
         shot="Left, men carry sacks up a plank. Right, a crane lifts one box. The sun goes down on the left, and the right ship is long gone."),
    dict(id="end", floor=6, a=740, b=815, text=P(
        "One day people may live on Mars. But the good moment to fly there comes only every 26 months, when Earth and Mars are in the right places, and the trip takes more than half a year. So people will wait in port again, as they did for the wind.",
        "And the stars? As fast as our farthest spacecraft, you would need more than 70,000 years to the nearest one. But a message gets there in a little over four. So maybe we won’t send things at all. Maybe we’ll trade songs, stories and ideas.",
        "We have already started. In 1977 we sent out two golden records, with music, the song of birds, and hello in 55 languages. It’s like the beach. We have laid something down for people we have never met, and we have stepped back. Now we wait and see if somebody lays something beside it."),
         shot="The red thread leaves the edge of the cloth and goes out between the stars. The golden record floats where the goods lay on the sand. Last, the logo card."),
]

SPARES = [
    ("letter", "The letter", "A desert town in China, about 313. Miwnay’s husband brought her here, and now he is gone. She writes to him: “I would rather be a dog’s or a pig’s wife than yours!” Her daughter adds a line. The letter lay in an old watchtower for almost 1,600 years.",
     "Could go into the chain. I took it out, because it is about a marriage more than about trade.", "Night in the desert. A lamp burns in the window of an old watchtower. A letter lies in front."),
    ("salt", "The salt and the gold", "West Africa, 1324. Slabs of salt cross the Sahara and are traded for gold. King Mansa Musa brought so much gold to Cairo, people said later, that it lost value there.",
     "Could take the place of the chain, but it is a desert again.", "White slabs of salt on one side of a scale, gold on the other."),
    ("plate", "The plate", "No tomatoes in Italy, no chilies in India, no potatoes in Ireland: all of them came from America after 1492. Your dinner is a map.",
     "Could stand between the wind and the price. The film would then be a minute and a half longer.", "A plate with a tomato, a chili and a potato."),
    ("stuck", "The stuck ship", "Egypt, 2021. One ship gets stuck across the Suez Canal for six days, and more than 350 others wait in line. A small digger tries to free it.",
     "Could go into the box, as its second half.", "A huge ship stands across a canal. A tiny yellow digger works at its front."),
]
