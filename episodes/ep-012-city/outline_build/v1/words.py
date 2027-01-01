"""All the words of the outline: the opening in four pictures, the five steps, the chapters, the spare chapters."""
P = lambda *a: a

FRAMES = [
    ("Turkey, 1963. A man knocks through a wall in his basement. Behind it is a room.", "A man in a basement holds a lamp up to a ragged hole in a brick wall. Behind it is a dark room."),
    ("More than a thousand years earlier. People cut a whole city into the soft rock, by hand.", "Two people cut a room into brown rock with picks, by the light of an oil lamp."),
    ("The same lamp, the same hole. But this is Mars, some day.", "Someone in a space suit holds a lamp up to a hole of exactly the same shape, in red rock."),
    ("An elevator with five buttons. The doors close, and we go down.", "The inside of an elevator with five round buttons: water, dirt, trains, floods, room."),
]

STEPS = [
    dict(id="water", h="Water", q="Where does the water for everybody come from?", when="Rome, more than 2,000 years ago", far="Biggest city: Rome, about <b>1 million</b>",
         text="It comes from the hills, for miles and miles, and nothing pushes it. Most of the way it runs under the ground. But water that comes in has to go out again, and then it is dirty.",
         alt="Bright daylight. Water runs from green hills over tall stone arches to a town with red roofs."),
    dict(id="dirt", h="Dirt", q="Where does the dirty water go?", when="London, 1858, and Chicago, 1860", far="Biggest city: London in 1900, <b>6.5 million</b>",
         text="London stinks until it builds sewers. Chicago is too flat for that. So it puts the pipes on top of the streets, and lifts its houses with screws while people go on shopping.",
         alt="A row of brick shops stands on big screws. Below, men turn the screws. Above, people walk in and out of the shops."),
    dict(id="trains", h="Trains", q="How do you get across a city that is too big to walk?", when="London, 1863 and 1890", far="Biggest city: New York in 1950, <b>12.5 million</b>",
         text="Put the train under the street. The first ones are steam engines, and the tunnel fills with smoke. Electric trains clear the air, and the city spreads over the fields. And then it rains.",
         alt="A steam engine with a glowing fire comes through a dark brick tunnel full of smoke. Horses stand in a jam on the street above."),
    dict(id="floods", h="Floods", q="Where does the rain go when the ground is covered with streets?", when="Near Tokyo, since 2002", far="Biggest city: Tokyo in 2000, <b>30 million</b>",
         text="Into a hall that looks like a temple for giants. It takes the water from the storm and pumps it into a big river. Now the city is dry. But the good places are full.",
         alt="A huge blue hall with rows of giant pillars and shallow water on the floor. One tiny person stands in it."),
    dict(id="room", h="Room", q="Where can you live when it is too hot or too cold outside?", when="Coober Pedy, 1915, and Helsinki, today", far="Biggest city: Jakarta in 2025, <b>42 million</b>",
         text="In the rock. A boy finds opals in a desert that is too hot to live in, and people move into the ground. In Helsinki they swim in warm water under the snow. Could you live on Mars like that?",
         alt="Snow falls on a street. Below it, inside grey rock, children swim in a bright warm pool."),
]

CH = [
    dict(id="opening", floor=0, h="Opening", text=P(
            "Turkey, 1963. A man is fixing up his house. He knocks through a wall in the basement, and behind it is a room he has never seen. Behind the room is a tunnel, and it goes down, and down, 280 feet. That is as deep as a house with 25 floors is high.",
            "People cut all this into the soft rock by hand, more than a thousand years ago. When danger came, they went down and rolled a round stone in front of the door. There may have been room for 20,000. The man has a whole city under his house.",
            "He holds up his lamp. And another lamp shines through another hole. This is Mars, some day. If people ever build a city here, it may have to be under the ground, too.",
            "How do we get from this hole in the wall to a city on Mars?",
            "The answer is hiding under our big cities. So we take the elevator down. It stops five times: water, dirt, trains, floods and room.")),
    dict(id="water", floor=1, text=P(
            "Five thousand years ago the biggest city on Earth is Uruk, in the south of today’s Iraq. About 40,000 people live there. They would all fit into one football stadium. They need water every day, so they stay close to a river or a well.",
            "Then Rome grows bigger than any city before it. The wells are not enough any more, and the river is dirty. But far away in the hills there is clear, cold water. So the Romans build a road for it, a long channel of stone.",
            "Nothing pushes the water. It has to run downhill all the way, very gently. One of these channels is about 13 miles long. From one end to the other it drops less than 20 feet. Lay a ruler on the table and push a single hair under one end. That is about how much it tilts.",
            "You may know the tall stone arches from pictures. But most of the way you wouldn’t see the water at all. The longest channel is 57 miles long, and the first 50 are mostly under the ground.",
            "It runs into fountains, baths and toilets. In the end there are eleven channels, and about a million people live in Rome. One of the channels was repaired later. It still brings water to the Trevi Fountain, where people throw in their coins.",
            "But all the water that comes in has to go out again. And now it is dirty."),
         good="Clean water for a million people. A city no longer has to stop growing when its wells are empty.",
         back="The first button goes dark. The city at the top grows from 40,000 people to a million.",
         shot="We float on the water like a leaf: out of the bright hills, into the dark channel, up onto the arches and into the fountain."),
    dict(id="dirt", floor=2, text=P(
            "London, summer 1858. Almost three million people live here, and many have something new at home, a toilet that flushes. But the pipes end in the river, right in the middle of the city. Earlier the dirt also got into the drinking water, and thousands became ill.",
            "It is a hot summer, and the river begins to stink. Right beside it is Parliament, where the laws are made. They soak the curtains in chemicals against the smell. It doesn’t help. By August there is a law, and money for new pipes.",
            "The engineer Joseph Bazalgette builds 82 miles of big tunnels that catch the dirty water and take it past the city. Most of the way it runs downhill, just like in Rome.",
            "But what if there is no downhill? Chicago is as flat as a table and hardly higher than the lake beside it. If you bury a pipe here, the dirty water just sits in it. The engineer Ellis Chesbrough has a plan that sounds crazy. The pipes can’t go under the city. So the city has to go on top of the pipes.",
            "They lay the pipes on the streets and cover them with earth. Now the streets are too high, so the houses have to go up, too.",
            "1860. A whole row of brick and stone shops, more than 300 feet long. Under it are 600 men and 6,000 big screws. Sit on a piano stool and spin, and you go up. That is what these screws do. Somebody gives the signal, and every man turns his ten screws a little. It goes so slowly that the shops stay open. You walk in, buy a hat and walk out, and the shop is a bit higher. After five days the whole row has gone up 4 feet and 8 inches, about as high as a ten-year-old is tall.",
            "The next year they lift a big hotel, with the guests still in it. One of them is puzzled. Every day the steps at the front door are a little steeper.",
            "Now cities can get rid of their dirt, and they grow. Soon London is too big to walk across."),
         good="Streets and rivers that don’t make people ill. London grows to six and a half million people.",
         back="The second button goes dark. The city at the top is now so wide that you can’t see its end.",
         shot="London in sick yellow and green. Then Chicago: one signal, 600 men turn, and everything goes up an inch, with hats, horses and cups of tea."),
    dict(id="trains", floor=3, text=P(
            "The people of London have to get to work. Every morning up to 200,000 of them walk into the middle of the city, between carts, cabs and buses pulled by horses. Often everything stands still.",
            "How big can a city get? In an hour you can walk about three miles. So people live crammed together, close to their work. Charles Pearson, a lawyer, wants workers to have good homes outside the city, and cheap trains to bring them in. But the streets are full. So the train has to go under the street.",
            "Workers dig a trench along the street, lay the tracks, build a roof over them and put the street back on top. On 10 January 1863 it opens, the first railway that takes people under a city. 38,000 people ride on the first day. Charles Pearson did not live to see it.",
            "It works, but the trains are steam engines. They burn a fire, in a tunnel. Smoke fills the stations. Later a pharmacist even has his own medicine for people who feel sick from the ride. It gets its name from the railway: Metropolitan Mixture.",
            "Then comes electricity. In 1890 an electric train runs deep under London, with no fire and no smoke.",
            "In an hour, a train takes you 15 miles, five times as far as your feet. Draw both circles on a map. The big one has 25 times as much land. Now a city can get really big. By 1950 New York is the biggest, with more than 12 million people. Today more than 200 cities have trains like this.",
            "And so the cities spread out, street after street and roof after roof, until fields and meadows are gone. And then it rains."),
         good="You can live far from where you work. A city can be as wide as an hour on the train.",
         back="The third button goes dark. The city at the top stretches out along the train lines like the arms of a star.",
         shot="Two men sit in the first train and disappear in smoke until only their hats are left. Then the light goes on, and the air is clear."),
    dict(id="floods", floor=4, text=P(
            "A soccer field near Tokyo. In the corner stands a small hut. You open the door and go down 116 steps. At the bottom is a hall that is longer than one and a half football fields. It has 59 pillars, each as tall as a house with six floors. It looks like a temple for giants. There is mud on the floor. What is it for?",
            "Pour a glass of water on a sponge, and it’s gone. Pour it on a plate, and it runs over the edge. There used to be rice fields here, and they held the rain like a sponge. Then streets and roofs came, and now the ground is like a plate. It also lies low, between big rivers. So it was flooded again and again.",
            "Now a big storm is coming. The small rivers rise. But before they flood the streets, the water falls into giant holes, deep and round. The Statue of Liberty, without her stone base, would fit into one of them. From there it runs through a tunnel, 160 feet under the ground and four miles long. Then it rises into the hall. The water climbs up the pillars. And four giant pumps push it out into a big river. At full power they could empty a school swimming pool in one second. One. Gone. Two. Gone.",
            "This happens about seven times a year. On the other days you can go down and visit.",
            "In the year 2000 the biggest city on Earth is Tokyo, with 30 million people. The good places are full. What is left are places where it is too hot, too cold or too dangerous to live. So where can you go?"),
         good="Many homes near Tokyo stay dry. And other cities near big rivers can do the same.",
         back="The fourth button goes dark. In the city at the top there is no free spot left.",
         shot="First the hall is empty, and we hear one drop. Then the same hall from the same spot, and the water comes."),
    dict(id="room", floor=5, text=P(
            "The desert in Australia, February 1915. A few men are looking for gold in terrible heat. A 14-year-old boy, Willie Hutchison, is bored in the camp and goes exploring by himself. What he brings back isn’t gold. It shines in all colors. He has found opals, and they are worth a lot of money.",
            "So people come to dig. But how do you live here? On many summer days it is over 100 degrees, and there is hardly any water. The first ones give up after three weeks. But the next ones notice something. Down in their mines it is cool. So they stay down there, and make rooms.",
            "Think of the beach on a hot day. The sand on top burns your feet. Dig down as deep as your arm, and it’s cool. Deep in the rock, summer and winter feel almost the same. The town is called Coober Pedy, and people still live like that. They have bedrooms, a kitchen and a bathroom in the rock.",
            "Does it work for a whole city, and against the cold? Helsinki, the capital of Finland, in January. Snow is falling. A girl with a swim bag walks through a door and goes down. A few minutes later she jumps into warm water. The whole swimming pool is inside solid rock. There is a playground 100 feet under the ground, a go-kart track and a hockey rink.",
            "And all of this can also be a shelter. If there is ever danger, there is room down here for everybody in Helsinki.",
            "Two things are missing: fresh air and the sun. So machines bring in the air, and lamps make it bright. Now people can live almost anywhere."),
         good="A cool home in the desert, a warm place in the snow, and room on top for parks.",
         back="The last button goes dark. The biggest city is now Jakarta, with 42 million people, a thousand times as many as in Uruk. Then a sixth button lights up. It is red.",
         shot="First the desert, white with heat, and one step down it is cool and blue. Then the same step down in Helsinki, out of the snow and into the warm."),
    dict(id="end", floor=6, text=P(
            "Mars. The first city here will have all these problems on its very first day.",
            "Water? There is ice under the ground, in many places probably less than three feet down. Dirt? Nothing is thrown away. On the space station they already get 98 of 100 drops back, even from the toilet, and drink them again. Trains? You can’t just walk to school, because there is hardly any air. So tunnels go from house to house. Floods? It never rains on Mars. Something else comes down, all day and all night: radiation, rays from space that you can’t see and that make you ill. About ten feet of ground keep most of it out. And room? There may be huge caves, made by lava long ago.",
            "And something to breathe? A small machine has already made oxygen on Mars. It was enough for a small dog for ten hours.",
            "It sounds like the future. But go back to the hole in the wall in Turkey and walk in with the lamp. Here is a well, deep down, for water. Here are the animals, near the top, so that the smell can get out. These holes in the ceiling go all the way up. There are more than 50 of them, and they bring in fresh air. It is all here already. People thought of it more than a thousand years ago, with no engine and no electric light.",
            "One day a family on Mars needs one more room. A child is allowed to make the first hole. The wall breaks, the child holds up a lamp, and looks through."),
         shot="The same hole, the same lamp as in the opening. But this time there is light on the other side: a street, trees, and people who wave. Last, the logo card."),
]

SPARES = [
    dict(id="cat", h="The cat in the pipe", when="New York, 1897", text="Air pushes letters through pipes under the streets, at 30 miles an hour. On the first day they also send a live cat through. It comes out a bit dizzy, but fine. In the end the pipes are 27 miles long.",
         swap="Could take the place of Trains. It is funnier, but it doesn’t help a city to grow.", alt="A cat looks out of an open mail tube. Letters fly around it."),
    dict(id="up", h="The way up", when="New York, 1854", text="Elisha Otis stands high up on a platform and has the rope cut with an axe. It drops a few inches and stops. Three years later the first shop gets a safe elevator for people, and houses can grow into the sky.",
         swap="Could take the place of Room. It is the other answer when a city is full, but it goes away from Mars.", alt="A man with a top hat stands on a platform high up. The rope above him has been cut, but he does not fall."),
    dict(id="wires", h="The black sky", when="New York, 1888", text="So many wires hang over the streets that the sky looks black. Then a snowstorm tears them down, and the trains on their high tracks get stuck. After that more and more wires go under the ground, and later the trains, too.",
         swap="Could take the place of Floods. Snow and wires instead of water, and Mars needs electricity, too.", alt="Snow falls on a street. Poles with dozens of wires lean over, and some wires have come down."),
    dict(id="cold", h="The cold river", when="Paris, today", text="Pipes under the streets carry cold water to the Louvre, the museum with the Mona Lisa. The river Seine helps to cool it. A few big machine rooms do the work of thousands of small machines on the roofs.",
         swap="Could go into Room. It is important when summers get hotter, but there is not much to see.", alt="Blue pipes run under a street from a river to a glass pyramid."),
]

TITLE = "<b>The title.</b> You liked “What Is Hiding Under Every Big City?”, so I’d keep it. I had an AI compare eight titles blind. This one came second with 94 points. “A Man Broke Through His Wall and Found a City” had 100, but it tells only the opening. Is that all right?"

DECIDED = [
    ("Three tunnels became one", "Dirty water, trains and floods were all tunnels. Now only the train is one. Dirt happens on the streets of Chicago, where the houses go up. Floods happen in a hall like a temple. And Room is new: a boy in a desert, and a swimming pool under the snow."),
    ("Chicago is the big surprise", "The Chicago story is hard to believe, but newspapers of the time wrote about it, and there is a picture of it from 1860. The hotel has two different numbers of screws, 1,000 and 5,000, so the film gives none for it. And the city was not lifted all at once. It took many years."),
    ("How the city in Turkey was found", "One story says that a man knocked through a wall while he fixed up his house. Another says that his chickens kept disappearing through a crack. The film tells the first one. Nobody seems to know the man’s name."),
    ("How old that city is", "The experts don’t agree. Some say almost 3,000 years, some say about 1,200. “More than a thousand years” is right for both. The 20,000 people are a guess that everybody repeats, so the film says “there may have been room for”. The Greeks who lived there still knew the rooms until they had to leave in 1923."),
    ("The floors are in order of time, not of depth", "The elevator goes down through history. In real life the flood hall is not under the trains, and all of these places are in different cities. The film shows each one on the map."),
    ("The biggest cities", "Nobody counted people 5,000 years ago, so 40,000 and one million for Rome are estimates. In 2025 the United Nations changed the way they count. The numbers for Tokyo in 2000 and Jakarta in 2025 are both from the new count. The older ones are from historians."),
    ("The flood hall is not under Tokyo itself", "It protects the towns north of it. The film says “near Tokyo”, and it doesn’t say that the hall made Tokyo big."),
    ("What makes it right for children", "The illness in London gets one sentence and no picture. The shelters in Helsinki are called shelters, without any war. The dirt is funny more than disgusting. Nobody gets hurt in the film."),
    ("What is left out", "The new sewers first took London’s dirty water only further down the river. Cleaning it came later. The film says “past the city”, and that is true. The first tunnel for goods trains under a city was in Liverpool, in 1830, so the film says “the first railway that takes people”. A famous line of Bazalgette’s, “we’re only going to do this once”, is probably made up, so it is not in."),
    ("What my two critics said", "I had an AI read outline 1 twice. It gave 29 and 33 of 40 points; a script needs 34. Both times Room was the weakest chapter, because nothing went wrong in it, and the surprise in Turkey came too early. So Room now begins with the boy in the desert, and the opening no longer tells what the rooms are for. The new version has not been scored again."),
    ("Willie, 14 years old", "He is real, and he found the opals on 1 February 1915. Some books say he was 15. He died young, a few years later. The film doesn’t need that, so it is not in."),
    ("Mars is a maybe", "Nobody lives there, and nobody has a finished plan. The ice, the radiation and the small air machine are real. The caves have been seen only from above, through holes in their roofs."),
]
