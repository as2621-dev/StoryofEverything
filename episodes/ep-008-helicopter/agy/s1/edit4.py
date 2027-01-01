t=open('draft_3.md',encoding='utf-8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
def sec(h,body):
    global t
    i=t.index('## '+h); j=t.find('\n## ',i); e=len(t) if j<0 else j+1
    t=t[:i]+'## '+h+'\n\n'+body.strip()+'\n'+('' if j<0 else '\n')+t[e:]
r(" What if something tilted went round and round, like a screw going into wood? Then the air might push it up."," What if something tilted went round and round, like a screw going into wood?")
r(" And he wrote down how to test it. Make a small one out of paper,"," He also wrote how to test it. Make a small one out of paper,")
r("It was made of cork, bamboo and paper, and a twisted rubber band turned two paper screws. Toys like that are old. The oldest ones we know come from China, long before Leonardo. The boys called theirs the bat, and they played with it until it broke. Their names were Wilbur and Orville Wright. Later, the whole world knew them for their airplane.",
  "It was made of cork, bamboo and paper. A twisted rubber band turned two paper screws, one this way and one that way. The oldest toys like it that we know come from China, long before Leonardo. The boys called theirs the bat. Their names were Wilbur and Orville Wright, and later they built a famous airplane.")
r(" A bigger bat should fly even better. But it was the other way round. The bigger the bat, the less it flew."," A bigger bat should fly even better. Instead, the bigger the bat, the less it flew.")
r("Why is big so hard? You can see it with building blocks. Take one block.","Why is big so hard? Take a building block.")
r(" But a strong engine makes a new problem.\n\nYou can feel it on a swivel chair. Lift your feet,"," But a strong engine makes a new problem.\n\nSit on a swivel chair, lift your feet,")
r(" Most helicopters are still built like this today.\n\nLater, a small jet engine turned the blades, and it was stronger and lighter. That helped, because the higher you go, the thinner the air gets, and the less there is to push against. In 1972, an almost empty helicopter climbed to nearly forty-one thousand feet,",
  " Most helicopters are still built like this.\n\nLater, a jet engine turned the blades. It was strong and light, and that helped, because the higher you go, the thinner the air gets. In 1972, an almost empty helicopter climbed to nearly forty-one thousand feet,")
r("But a helicopter can do something that no fast airplane can. It can stand still in the air.","But Igor's machine can do something even better. It can stand still in the air.")
r(" But there was no place to land. He had to turn round and leave them there."," But there was no place to land, and he had to turn round.")
r(" There was a second man in the helicopter now, to work the line. The pilot held still in the storm, and the first man came up. They set him down on the beach and went back for the other one."," The helicopter stood still in the storm, and the first man came up. He was set down on the beach, and the helicopter went back for the other one.")
r(" He hung there, as deep as a house is high, and he could not go up or down. So the pilot flew him to the beach like that."," Now he hung there, three floors down, and he could not go up or down. So the pilot flew him to the beach like that.")
r(" It flies as long as you run. Stop, and it comes down. An airplane has to rush forward all the time, too. In a helicopter, only the blades rush, round and round, and the rest can stand still."," It flies as long as you run. Stop, and it comes down. An airplane has to rush forward all the time, too. In a helicopter, only the blades rush, and the rest can stand still.")
r("The doctors were worried about that, so they tested it. It breathes a little better like this than lying on its side. About ten minutes later, it is at a truck, on the way to its new home.","The doctors were worried about that, so they tested it. It breathes a little better like this than lying on its side. About ten minutes later, it is at a truck, on its way to a new home.")
r("Can't a helicopter just fly everything up there, and the climbers, too?","Can't a helicopter just take everybody to the top?")
sec("4b Three things need air","""In 2005, one really did land there. It stayed for three minutes and fifty seconds. But that was a test. The pilot was alone, and he had taken out everything he did not need, even the other seats.

On the top of Everest, there is only a third of the air we have down here. And three things need air. The blades have less to push against. The engine gets weak. And you could not think straight after about two minutes, without a mask. That is too little for a helicopter full of people. So you still have to walk.""")
sec("4c Nobody inside","""But take away two of the three. An electric motor burns no fuel, so it runs without air. And if nobody sits inside, nobody has to breathe. That is a drone.

Now something hums over the heads of the guides. The ice lies far below the top, so there is enough air for the blades. In about ten minutes, the drone is across, with oxygen for the climbers. On the way back, it takes their trash down. In one spring, that was more than six thousand pounds, as much as two small cars.

It needs no tail, because half of its rotors turn one way and half the other way. But it wants to tip over all the time, like a broom that you balance on your hand. So a small computer keeps it level, many times a second.

And if something goes wrong, there is a person on the ground who can help. But what if there is nobody for millions of miles? And almost no air?""")
sec("5b Five hundred times a second","""MiMi Aung led the team that had to solve this. She grew up in Burma and Malaysia, and she loved math. When she was sixteen, she flew to America, alone. "A lot of people thought it was not possible to fly at Mars," she says.

In the chamber, a hand on a joystick was not good enough. And on Mars, there is not even a hand. A radio signal took about fifteen minutes to get there. Move the joystick here, and it would be far too late.

So the helicopter had to balance itself, five hundred times a second. In one blink of your eye, that is fifty times or more. It did that with a computer like the one in a phone.""")
r(" To find air like that here, you would have to go more than twice as high as any helicopter has ever been. An electric motor does not mind. But the blades still need something to push against."," Here, you would have to go more than twice as high as any helicopter has ever been to find air like that. An electric motor does not mind. But the blades still need something to push against.")
r("In Canada, in 2013, a man sat down between four giant rotors. Together, they reached across half a football field. He pedaled, and he went up, eleven feet high, with nothing but his legs. It worked because the blades were so big and turned so slowly. That takes very little power.","In Canada, in 2013, a man sat between four giant rotors, half a football field across. He pedaled, and he went up, eleven feet high, with nothing but his legs. Big blades that turn slowly need very little power.")
r(" The first electric flying taxis are being tested now, but none of them comes to your roof yet. And maybe one day, one will even take you up Everest. But bring a mask."," The first electric flying taxis are being tested now, but none of them comes to your roof yet. And maybe one day, one will even take you up Everest. Bring a mask.")
r("MiMi Aung tore up her speech. It was meant to fly five times. It flew seventy-two times.\n\nLook at it closely. It has two rotors, one above the other, and they turn opposite ways. So did the bat that bumped against the ceiling in Iowa.","MiMi Aung tore up her speech. The helicopter was built for five flights. It made seventy-two.\n\nLook at it closely. It has two rotors, and they turn opposite ways, like the bat that bumped against the ceiling in Iowa.")
r(" It was the shadow of the helicopter, in the air."," The helicopter was in the air.")
open('draft_4.md','w',encoding='utf-8',newline='\n').write(t)
