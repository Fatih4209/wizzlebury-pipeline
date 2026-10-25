# 60 more episodes so the channel posts 3 a day. Unique words, own song style, own opening; no surprise box.
import json, datetime as dt
E=[]
def ep(code,title,topic,cast,place,music,lines,c1,items,tags):
    see1,move1,w1=c1
    shots=[{"see":see1,"move":move1,"word":w1,"expect":move1}]
    for w,col,see,move in items:
        shots.append({"see":see,"move":move,"word":w,"expect":move,"color":col})
    E.append({"code":code,"title":title,"topic":topic,"tags":tags,"spec":{"cast":cast,"place":place,"music":music,"lines":lines,"shots":shots}})
R,Y,B,G,P,O,K,BR,N,GY="#E53935","#FFC107","#1E88E5","#43A047","#8E24AA","#FB8C00","#EC407A","#8D6E63","#5C6BC0","#607D8B"

ep("PS-40","Night Friends! Bat, Firefly, Hedgehog! 🦇","night animals",["TOOT","ZIZI","KAI"],"A garden at dusk with soft lanterns, purple sky and a big round moon.","cute spooky-but-friendly theremin pop with finger snaps",
 ["Shh shh, who's awake tonight?","Flap flap, a little bat!","Glow glow, a firefly!","Sniff sniff, a hedgehog, hooray!"],
 ("Toot, Zizi and Kai hold small glowing lanterns in the dusky garden, peeking around.","They lift their lanterns and tiptoe forward, eyes wide and smiling.","WHO'S AWAKE?"),
 [("BAT",N,"A tiny cute round bat hangs upside down from a branch and smiles.","The little bat flaps its wings and does a happy loop, Kai giggles."),
  ("FIREFLY",Y,"A glowing firefly floats in front of Zizi's face.","The firefly blinks softly and circles Zizi, she smiles in wonder."),
  ("HEDGEHOG",BR,"A cute round hedgehog sniffs the grass near Toot's feet.","The hedgehog wiggles its nose and curls into a ball, everyone laughs.")],"night animals,bat firefly hedgehog,animals for kids,bedtime song")
ep("PS-41","Open the Barn! Pig, Horse, Sheep! 🐷","farm animals",["PIP","LULU","BOBO"],"A sunny farmyard with a big red barn, hay bales and a wooden fence.","cheerful bluegrass with mandolin and fiddle",
 ["Creak creak, open the barn!","Oink oink, a pig!","Neigh neigh, a horse!","Baa baa, a sheep, hooray!"],
 ("Lulu and Bobo pull open the big red barn doors; Pip sits on a hay bale.","The barn doors swing open, sunlight pours in, the friends gasp.","OPEN THE BARN!"),
 [("PIG",K,"A chubby pink piglet rolls happily in clean straw.","The piglet wiggles its curly tail and oinks, Bobo laughs."),
  ("HORSE",BR,"A gentle brown pony stands by the fence.","The pony nods and swishes its tail, Lulu pats its nose."),
  ("SHEEP","#90A4AE","A fluffy white sheep stands next to Pip.","The fluffy sheep bounces softly, Pip peeps and snuggles into its wool.")],"farm animals,pig horse sheep,animal sounds,barn")
ep("PS-42","Ice Friends! Penguin, Polar Bear, Seal! 🐧","arctic animals",["TIKO","KAI","ZIZI"],"A sparkling snowy ice land with blue ice floes and a pale sky.","sparkly ice-skating waltz with celesta",
 ["Slip slide, on the ice!","Waddle waddle, a penguin!","Big and white, a polar bear!","Clap clap, a seal, hooray!"],
 ("Tiko, Kai and Zizi in warm coats slide gently on smooth ice.","They glide and wobble on the ice, giggling, arms out.","ON THE ICE!"),
 [("PENGUIN",N,"A cute baby penguin waddles on the ice.","The penguin waddles and slides on its belly, Kai cheers."),
  ("POLAR BEAR",B,"A fluffy polar bear cub sits in the snow.","The cub rolls in the snow and waves a paw, Zizi waves back."),
  ("SEAL",GY,"A smiling grey seal lies on an ice floe.","The seal claps its flippers, all three clap too.")],"arctic animals,penguin polar bear seal,cold animals for kids")
ep("PS-43","Grandma's Cupboard! Spoon, Cup, Plate! 🥄","kitchen things",["ROSE","LULU","KAI"],"A warm cottage kitchen with a wooden cupboard, flowers and a checked tablecloth.","light jazz waltz with clarinet",
 ["Grandma, grandma, open the door!","Stir stir, a spoon!","Sip sip, a cup!","Round round, a plate, hooray!"],
 ("Grandma Rose opens a wooden cupboard full of colourful dishes; Lulu and Kai peek in.","The cupboard doors open, dishes sparkle, the kids gasp happily.","WHAT'S INSIDE?"),
 [("SPOON",O,"Lulu holds a big wooden spoon over a bowl.","Lulu stirs the bowl round and round, smiling."),
  ("CUP",B,"Kai holds a blue cup with both hands.","Kai takes a sip and smiles, tiny steam swirls."),
  ("PLATE",R,"Grandma Rose holds up a round red plate.","Rose spins the plate gently, the kids clap.")],"kitchen song,spoon cup plate,learn words,toddler vocabulary")
ep("PS-44","Cookie Cutters! Star, Heart, Oval! ⭐","shapes",["TOOT","ZIZI","BOBO"],"A sunny kitchen table covered with soft cookie dough and cookie cutters.","sweet music-box pop with soft bells",
 ["Press press, what will we make?","Twinkle, a star!","Love love, a heart!","Egg-shaped oval, hooray!"],
 ("Zizi and Bobo stand at the table with a sheet of rolled dough; Toot holds a cookie cutter with his trunk.","Toot presses the cutter into the dough, the kids lean in excited.","WHAT SHAPE?"),
 [("STAR",Y,"A star-shaped cookie lies on the dough.","Zizi lifts the star cookie and smiles."),
  ("HEART",K,"Bobo holds a heart-shaped cookie.","Bobo hugs the heart cookie to his chest, giggling."),
  ("OVAL",O,"An oval cookie sits on a plate.","Toot points at the oval cookie and all three cheer.")],"shapes song,star heart oval,learn shapes,baking with kids")
ep("PS-45","Playground Fun! Slide, Swing, Seesaw! 🛝","playground",["TOOT","LULU","KAI"],"A colourful sunny playground with soft ground, trees and blue sky.","carnival organ waltz with cymbals",
 ["Here we go, the playground!","Whee, the slide!","Back and forth, the swing!","Up and down, the seesaw, hooray!"],
 ("Toot, Lulu and Kai stand at the playground gate looking at the colourful playground.","The gate swings open, they cheer and step in.","PLAYGROUND!"),
 [("SLIDE",R,"Lulu sits at the top of a small red slide.","Lulu slides down slowly and laughs."),
  ("SWING",B,"Kai sits on a swing.","Kai swings gently back and forth, smiling."),
  ("SEESAW",G,"Toot and Lulu sit on a seesaw.","The seesaw goes up and down, they both giggle.")],"playground song,slide swing seesaw,park for kids")
ep("PS-46","Shake the Tree! Pear, Cherry, Lemon! 🍐","fruits",["ROSE","ZIZI","KAI"],"A sunny orchard with fruit trees and green grass.","Spanish flamenco guitar with claps",
 ["Shake shake, the fruit tree!","Juicy pear!","Little red cherry!","Sour lemon, hooray!"],
 ("Grandma Rose gently shakes a low fruit tree branch; Zizi and Kai hold out a basket.","The branch shakes, leaves rustle, the kids look up excited.","SHAKE THE TREE!"),
 [("PEAR",G,"A green pear drops softly into Zizi's hands.","Zizi catches the pear and smiles."),
  ("CHERRY",R,"Two red cherries hang over Kai's ear.","Kai wears the cherries like earrings and laughs."),
  ("LEMON",Y,"Kai tastes a lemon slice.","Kai makes a funny sour face, Rose and Zizi laugh.")],"fruits song,pear cherry lemon,learn fruits")
ep("PS-47","Market Day! Tomato, Corn, Potato! 🍅","vegetables",["ROSE","BOBO","LULU"],"A cheerful outdoor market stall with colourful vegetables under a striped awning.","zydeco accordion and washboard",
 ["Market day, let's go shopping!","Round and red, tomato!","Yellow corn!","Bumpy potato, hooray!"],
 ("Grandma Rose and the kids arrive at a colourful vegetable stall with a little cart.","Rose rolls the cart up, the kids point at the vegetables.","MARKET DAY!"),
 [("TOMATO",R,"Lulu holds a big round red tomato.","Lulu holds up the tomato proudly."),
  ("CORN",Y,"Bobo holds a cob of yellow corn.","Bobo peels back the leaves and grins."),
  ("POTATO",BR,"A bumpy brown potato sits in Rose's hand.","Rose shows the potato, the kids giggle at its bumps.")],"vegetables song,tomato corn potato,healthy food for kids")
ep("PS-48","Under the Log! Ant, Snail, Caterpillar! 🐌","small creatures",["PIP","KAI","ZIZI"],"A green forest floor with moss, a fallen log and tiny flowers.","slow-then-fast tuba march",
 ["Roll the log, who's down there?","March march, an ant!","Slow slow, a snail!","Wiggle wiggle, a caterpillar, hooray!"],
 ("Kai and Zizi gently roll a small log; Pip watches from a mushroom.","The log rolls aside, tiny creatures appear, the friends lean in.","WHO'S THERE?"),
 [("ANT",R,"A cute little red ant carries a leaf.","The ant marches with its leaf, Kai marches too."),
  ("SNAIL",O,"A smiling snail with a spiral shell slides on moss.","The snail slowly peeks out of its shell, Zizi smiles."),
  ("CATERPILLAR",G,"A green caterpillar on a leaf.","The caterpillar wiggles along, Pip wiggles too.")],"bugs song,ant snail caterpillar,nature for kids")
ep("PS-49","Tide Pool! Octopus, Starfish, Turtle! 🐙","sea animals",["PIP","LULU","BOBO"],"Rocky tide pools on a sunny beach with clear shallow water.","Hawaiian slack-key guitar with ukulele",
 ["Peek peek, in the pool!","Wiggly octopus!","Sparkly starfish!","Slow sea turtle, hooray!"],
 ("Lulu and Bobo kneel by a clear tide pool; Pip stands on a rock.","They peek into the water, ripples sparkle, they gasp.","PEEK IN THE POOL!"),
 [("OCTOPUS",P,"A cute purple baby octopus waves from the water.","The octopus waves all its arms, Lulu waves back."),
  ("STARFISH",O,"An orange starfish on a rock.","Bobo gently touches the starfish and smiles."),
  ("TURTLE",G,"A small sea turtle swims in the pool.","The turtle swims slowly past, all three wave.")],"sea animals,octopus starfish turtle,ocean for kids")
ep("PS-50","Fast or Slow? Ready, Set, Go! 🏁","opposites fast slow",["TIKO","BOBO","ZIZI"],"A grassy park track with little flags and trees.","galloping western with whip-crack percussion",
 ["Ready, set, go!","Zoom zoom, fast!","Tiptoe, slow!","Freeze, stop, hooray!"],
 ("Tiko, Bobo and Zizi crouch at a chalk start line on the grass.","They wiggle, ready to race, big grins.","READY, SET, GO!"),
 [("FAST",R,"Tiko zooms ahead with a whoosh.","Tiko races forward quickly with wind lines, Bobo cheers."),
  ("SLOW",B,"Bobo tiptoes very slowly.","Bobo takes big slow tiptoe steps, Zizi giggles."),
  ("STOP",G,"All three freeze in funny poses.","They freeze like statues, then burst out laughing.")],"opposites song,fast slow stop,action song for kids")
ep("PS-51","Hot, Cold, Warm! ☕ Opposites Song","hot and cold",["ROSE","KAI","LULU"],"A cosy kitchen with a window showing snow outside.","lofi chill-hop with soft keys",
 ["Touch and feel, hot or cold?","Ooh, hot soup!","Brrr, cold ice!","Snuggle, warm, hooray!"],
 ("Grandma Rose sets a steaming pot on the table; Kai and Lulu sit wrapped in sweaters.","Steam swirls up, the kids sniff and smile.","HOT OR COLD?"),
 [("HOT",R,"A bowl of soup with steam.","Kai blows on the hot soup, cheeks puffed."),
  ("COLD",B,"Lulu holds an ice cube.","Lulu shivers and giggles holding the ice cube."),
  ("WARM",O,"Rose wraps both kids in a fluffy blanket.","They snuggle under the warm blanket, smiling.")],"opposites song,hot cold warm,learn words")
ep("PS-52","Plane, Boat, Bike! ✈️ Travel Song","transport",["TOOT","KAI","ZIZI"],"A sunny hilltop above a little harbour town with a blue sea.","big-sky orchestral adventure with horns",
 ["Look look, how do we go?","Fly fly, a plane!","Float float, a boat!","Ring ring, a bike, hooray!"],
 ("Toot, Kai and Zizi stand on a hilltop looking over the town and sea.","They point at the sky and the sea, excited.","HOW DO WE GO?"),
 [("PLANE",B,"A little white plane flies over them.","The plane zooms by, they wave."),
  ("BOAT",G,"A colourful boat sails in the harbour.","The boat bobs on the waves, Zizi waves."),
  ("BIKE",R,"Kai sits on a little red bike with training wheels.","Kai rings the bell and pedals slowly, smiling.")],"transport song,plane boat bike,vehicles for kids")
ep("PS-53","Digger, Crane, Truck! 🚜 Building Song","construction vehicles",["TIKO","BOBO","KAI"],"A big sandbox building site with toy construction vehicles and orange cones.","boogie-woogie piano with stomps",
 ["Hard hats on, let's build!","Dig dig, a digger!","Lift lift, a crane!","Dump dump, a truck, hooray!"],
 ("Tiko, Bobo and Kai wear little yellow hard hats in the sandbox.","They tap their hard hats and cheer.","LET'S BUILD!"),
 [("DIGGER",Y,"A yellow toy digger scoops sand.","The digger scoops sand, Bobo claps."),
  ("CRANE",O,"A toy crane lifts a block.","The crane lifts the block high, Kai watches amazed."),
  ("TRUCK",R,"A red toy dump truck.","The truck tips sand out, everyone cheers.")],"construction vehicles,digger crane truck,trucks for kids")
ep("PS-54","Nee-Naw! Fire Truck, Ambulance, Police Car! 🚒","helper vehicles",["TOOT","LULU","BOBO"],"A tidy toy town on a play mat with little houses and roads.","brass fanfare funk with siren-like trumpets",
 ["Nee-naw, here they come!","Splash, fire truck!","Help help, ambulance!","Beep beep, police car, hooray!"],
 ("Toot, Lulu and Bobo kneel on the toy town mat; lights flash at the corner.","Little flashing lights appear, they gasp.","HERE THEY COME!"),
 [("FIRE TRUCK",R,"A red toy fire truck sprays a tiny water arc.","The fire truck sprays water, Lulu claps."),
  ("AMBULANCE","#26A69A","A white toy ambulance with lights.","The ambulance rolls by with flashing lights, Bobo waves."),
  ("POLICE CAR",B,"A blue toy police car.","The police car drives by, Toot salutes with his trunk.")],"emergency vehicles,fire truck ambulance police car")
ep("PS-55","Sun, Comet, Astronaut! ☀️ Space Song","space",["TIKO","ZIZI","KAI"],"Inside a cosy cardboard-style toy spaceship window looking at space.","cosmic disco with sparkly synths",
 ["Blast off, into space!","Hot and bright, the sun!","Whoosh, a comet!","Float float, astronaut, hooray!"],
 ("Tiko, Zizi and Kai sit in a cosy toy spaceship looking out the round window.","The spaceship rumbles gently, stars stream past.","BLAST OFF!"),
 [("SUN",O,"A big friendly glowing sun outside the window.","The sun glows warmly, they shade their eyes and smile."),
  ("COMET",B,"A comet with a sparkly tail flies by.","The comet streaks past, Zizi points."),
  ("ASTRONAUT",N,"Kai floats in a little spacesuit.","Kai floats and spins slowly, everyone laughs.")],"space song,sun comet astronaut,space for kids")
ep("PS-56","Eyes, Ears, Nose! 👀 Face Song","face parts",["TOOT","LULU","KAI"],"A bright playroom with soft cushions.","a cappella beatbox with clapping",
 ["Look at me, what do you see?","Blink blink, eyes!","Wiggle wiggle, ears!","Sniff sniff, nose, hooray!"],
 ("Toot, Lulu and Kai sit in a row facing the camera.","They lean in close with big curious faces.","LOOK AT ME!"),
 [("EYES",B,"Lulu blinks her big eyes.","Lulu blinks and winks playfully."),
  ("EARS",K,"Toot flaps his big ears.","Toot wiggles his huge ears, Kai copies with his hands."),
  ("NOSE",O,"Kai touches his nose.","Kai sniffs a flower and sneezes cutely.")],"body parts song,eyes ears nose,face song for kids")
ep("PS-57","Sleepy, Silly, Proud! 😴 Feelings Song","feelings",["TOOT","BOBO","ZIZI"],"A cosy playroom with a rug and toy shelves.","ragtime piano with tuba",
 ["Toot toot, how are you today?","Yawn yawn, sleepy!","Ha ha, silly!","Ta-da, proud, hooray!"],
 ("Toot, Bobo and Zizi sit on the rug looking at each other.","They tilt their heads curiously and smile.","HOW ARE YOU?"),
 [("SLEEPY",N,"Bobo yawns and rubs his eyes.","Bobo yawns big and nods off, then wakes up."),
  ("SILLY",K,"Zizi makes a silly face.","Zizi sticks out her tongue and crosses her eyes, all laugh."),
  ("PROUD",G,"Toot stands tall next to a block tower.","Toot puffs up proudly, the kids clap.")],"feelings song,emotions for kids,sleepy silly proud")
ep("PS-58","Windy, Cloudy, Rainbow! 🌈 Weather Song","weather",["PIP","LULU","KAI"],"A breezy meadow with tall grass and white clouds.","breezy flute pop with acoustic guitar",
 ["Whoosh, look at the sky!","Windy, windy!","Cloudy, cloudy!","Rainbow, rainbow, hooray!"],
 ("Pip, Lulu and Kai stand in the meadow looking up, grass swaying.","A breeze ruffles their hair, they look up smiling.","LOOK AT THE SKY!"),
 [("WINDY",B,"Wind blows Lulu's buns and the grass.","Lulu leans into the wind and laughs."),
  ("CLOUDY",GY,"Fluffy clouds cover the sky.","Big clouds roll in, Kai points at a bunny-shaped cloud."),
  ("RAINBOW",P,"A bright rainbow arches over the meadow.","The rainbow appears, all three cheer.")],"weather song,windy cloudy rainbow,sky for kids")
ep("PS-59","Spring, Summer, Fall! 🌷 Seasons Song","seasons",["TOOT","ZIZI","BOBO"],"A park with one big tree that changes with the seasons.","classical violin pop",
 ["Round and round, the seasons go!","Flowers grow, spring!","Sunny fun, summer!","Leaves fall, fall, hooray!"],
 ("Toot, Zizi and Bobo stand under a big tree with bare branches.","Tiny buds pop onto the branches, they gasp.","THE SEASONS!"),
 [("SPRING",K,"The tree blooms with pink blossoms.","Petals fall, Zizi catches them."),
  ("SUMMER",Y,"Bright sun, the tree is green, Bobo in sunglasses.","Bobo fans himself and grins."),
  ("FALL",O,"The tree has orange leaves falling.","Leaves float down, Toot catches one on his trunk.")],"seasons song,spring summer fall,learn seasons")
ep("PS-60","Bedtime! Pajamas, Pillow, Blanket! 🌙","bedtime",["ROSE","LULU","KAI"],"A cosy bedroom at night with a warm nightlight.","gentle harp lullaby",
 ["Yawn yawn, it's bedtime!","Cosy pajamas!","Soft soft pillow!","Snuggle blanket, goodnight!"],
 ("Grandma Rose turns on a warm nightlight; Lulu and Kai yawn by the bed.","The nightlight glows, the kids stretch and yawn.","BEDTIME!"),
 [("PAJAMAS",N,"Lulu and Kai wear starry pajamas.","They twirl in their pajamas, giggling."),
  ("PILLOW",B,"Kai hugs a fluffy pillow.","Kai squishes the pillow and smiles sleepily."),
  ("BLANKET",P,"Rose tucks a blanket over both kids.","Rose tucks them in, they snuggle and close their eyes.")],"bedtime song,pajamas pillow blanket,lullaby for kids")
ep("PS-61","Café Treats! Cheese, Juice, Honey! 🧀","foods",["ROSE","ZIZI","BOBO"],"A sunny little café terrace with flowers.","French café accordion musette",
 ["Bonjour, café time!","Yummy cheese!","Fresh juice!","Sweet honey, hooray!"],
 ("Grandma Rose sits with Zizi and Bobo at a café table; a little bell rings.","A tray arrives with treats, the kids clap.","CAFÉ TIME!"),
 [("CHEESE",Y,"A wedge of cheese on a plate.","Bobo nibbles the cheese and smiles."),
  ("JUICE",O,"A glass of orange juice with a straw.","Zizi sips the juice through a straw."),
  ("HONEY",BR,"A pot of golden honey with a dipper.","Honey drips from the dipper, everyone licks their lips.")],"food song,cheese juice honey,learn food words")
ep("PS-62","Pond Friends! Frog, Lizard, Snake! 🐸","reptiles and amphibians",["TIKO","KAI","LULU"],"A sunny pond with lily pads, reeds and warm rocks.","swampy blues harmonica",
 ["Splash, who's at the pond?","Ribbit, a frog!","Sunny rock, a lizard!","Wiggle, a snake, hooray!"],
 ("Tiko, Kai and Lulu crouch by the pond edge.","A splash ripples the water, they gasp.","WHO'S AT THE POND?"),
 [("FROG",G,"A cute frog on a lily pad.","The frog puffs its cheeks and ribbits, Kai copies."),
  ("LIZARD",O,"A small lizard sunbathes on a rock.","The lizard blinks and nods, Lulu nods too."),
  ("SNAKE",P,"A friendly cartoon snake smiles in the grass.","The snake wiggles in an S shape, everyone wiggles.")],"pond animals,frog lizard snake,animals for kids")
ep("PS-63","Savanna! Giraffe, Hippo, Rhino! 🦒","savanna animals",["TIKO","BOBO","ZIZI"],"A golden savanna with acacia trees and a watering hole.","kalimba groove with shakers",
 ["Look far, the savanna!","Tall tall, giraffe!","Splash, hippo!","Stomp, rhino, hooray!"],
 ("Tiko, Bobo and Zizi look through toy binoculars over the savanna.","They lower the binoculars with amazed faces.","THE SAVANNA!"),
 [("GIRAFFE",Y,"A tall friendly giraffe bends its neck.","The giraffe nibbles leaves, Bobo stretches tall."),
  ("HIPPO",K,"A chubby hippo in the watering hole.","The hippo yawns big, Zizi yawns too."),
  ("RHINO",GY,"A baby rhino stands near the friends.","The baby rhino stomps playfully, they cheer.")],"safari animals,giraffe hippo rhino,animals for kids")
ep("PS-64","Forest Friends! Fox, Deer, Squirrel! 🦊","forest animals",["PIP","LULU","KAI"],"A sunny forest clearing with ferns and tall trees.","indie folk with glockenspiel",
 ["Tiptoe, into the woods!","Fluffy tail, a fox!","Gentle deer!","Nibble nibble, squirrel, hooray!"],
 ("Pip, Lulu and Kai tiptoe into the forest clearing.","They tiptoe and look around, whispering happily.","INTO THE WOODS!"),
 [("FOX",O,"A cute fox peeks from the ferns.","The fox swishes its fluffy tail, Lulu smiles."),
  ("DEER",BR,"A spotted fawn stands in the clearing.","The fawn steps closer and sniffs Kai's hand."),
  ("SQUIRREL",BR,"A squirrel on a branch holds a nut.","The squirrel nibbles the nut, Pip peeps.")],"forest animals,fox deer squirrel,woodland for kids")
ep("PS-65","Pizza, Noodles, Soup! 🍕 Food Song","dinner foods",["ROSE","BOBO","KAI"],"A cheerful dinner table with a checked cloth.","Italian tarantella with mandolin",
 ["Dinner time, come and eat!","Cheesy pizza!","Slurp slurp, noodles!","Warm warm soup, hooray!"],
 ("Grandma Rose rings a little dinner bell; Bobo and Kai rush to the table.","The kids sit down and tuck in napkins, grinning.","DINNER TIME!"),
 [("PIZZA",R,"A round pizza with cheese.","Bobo pulls a stretchy cheesy slice, laughing."),
  ("NOODLES",Y,"A bowl of noodles.","Kai slurps a long noodle, it boings."),
  ("SOUP",O,"Bowls of warm soup.","They sip soup and say mmm.")],"food song,pizza noodles soup,dinner time")
ep("PS-66","Movie Night! Popcorn, Pretzel, Yogurt! 🍿","snacks",["TOOT","LULU","ZIZI"],"A cosy living room with a blanket fort and fairy lights.","funky popcorn synth groove",
 ["Movie night, snack time!","Pop pop, popcorn!","Twisty pretzel!","Creamy yogurt, hooray!"],
 ("Toot, Lulu and Zizi sit in a blanket fort with fairy lights.","They snuggle in and wiggle with excitement.","SNACK TIME!"),
 [("POPCORN",Y,"Popcorn pops in a bowl.","Popcorn pops and flies, Toot catches one with his trunk."),
  ("PRETZEL",BR,"Lulu holds a twisty pretzel.","Lulu looks through the pretzel holes and giggles."),
  ("YOGURT",K,"Zizi eats a pink yogurt.","Zizi gets a yogurt mustache and laughs.")],"snacks song,popcorn pretzel yogurt,food for kids")
ep("PS-67","Tractor, Scooter, Helicopter! 🚁","vehicles",["TIKO","KAI","BOBO"],"A countryside field with a dirt path and blue sky.","chugging electro swing",
 ["Brum brum, what goes by?","Chug chug, tractor!","Push push, scooter!","Whirr whirr, helicopter, hooray!"],
 ("Tiko, Kai and Bobo sit on a fence by the field.","A rumbling sound, they look down the path.","WHAT GOES BY?"),
 [("TRACTOR",G,"A green tractor chugs along.","The tractor chugs by, Bobo waves."),
  ("SCOOTER",K,"Kai rides a little scooter slowly.","Kai scoots along the path, grinning."),
  ("HELICOPTER",B,"A small helicopter hovers above.","The helicopter whirs, everyone's hair flutters, they laugh.")],"vehicles song,tractor scooter helicopter")
ep("PS-68","Kick, Throw, Catch! ⚽ Sports Song","actions with a ball",["TOOT","BOBO","KAI"],"A sunny grassy sports field with a small goal.","marching drumline with cheers",
 ["Let's play, on the field!","Kick kick!","Throw throw!","Catch catch, hooray!"],
 ("Toot, Bobo and Kai stand on the grass field in sporty headbands.","They stretch and bounce, ready to play.","LET'S PLAY!"),
 [("KICK",G,"Bobo kicks a soft ball.","Bobo kicks the ball gently into the little goal."),
  ("THROW",B,"Kai throws a soft ball.","Kai throws the ball in an arc."),
  ("CATCH",O,"Toot catches the ball with his trunk.","Toot catches the ball, everyone cheers.")],"sports song,kick throw catch,action song")
ep("PS-69","Jump, Spin, Wiggle! 🕺 Move Song","actions",["TOOT","LULU","ZIZI"],"A bright dance studio with soft floor and colourful lights.","bhangra-style beat with dhol drums",
 ["Everybody, move with me!","Jump jump!","Spin spin!","Wiggle wiggle, hooray!"],
 ("Toot, Lulu and Zizi strike a pose on the dance floor.","Lights twinkle, they start bouncing.","MOVE WITH ME!"),
 [("JUMP",R,"All three jump softly.","They hop up and down happily."),
  ("SPIN",P,"Zizi spins around.","Zizi twirls, her dress floats."),
  ("WIGGLE",G,"Toot wiggles his whole body.","Toot wiggles, the girls copy, giggling.")],"action song,jump spin wiggle,dance song for kids")
ep("PS-70","Guitar, Trumpet, Xylophone! 🎺","musical instruments",["TOOT","KAI","ZIZI"],"A sunny bandstand in a park.","New Orleans brass band",
 ["Strike up the band!","Strum strum, guitar!","Toot toot, trumpet!","Ding dong, xylophone, hooray!"],
 ("Toot, Kai and Zizi stand on a little bandstand with instruments.","They lift their instruments and grin.","STRIKE UP THE BAND!"),
 [("GUITAR",O,"Kai strums a small guitar.","Kai strums and bobs his head."),
  ("TRUMPET",Y,"Toot blows a trumpet.","Toot plays the trumpet, cheeks puffed."),
  ("XYLOPHONE",K,"Zizi taps a colourful xylophone.","Zizi taps the bars, they light up.")],"instruments song,guitar trumpet xylophone,music for kids")
ep("PS-71","Rectangle, Diamond, Spiral! 🔷 Shapes Song","shapes",["TIKO","LULU","BOBO"],"A playful room with floating soft foam shapes.","bouncy minimal electro with bloops",
 ["Spin spin, find the shape!","Long rectangle!","Shiny diamond!","Swirly spiral, hooray!"],
 ("Tiko, Lulu and Bobo look up at floating colourful foam shapes.","The shapes float and twirl, they reach up.","FIND THE SHAPE!"),
 [("RECTANGLE",B,"Bobo holds a long blue rectangle.","Bobo holds the rectangle like a door and peeks through."),
  ("DIAMOND",P,"A sparkly purple diamond shape.","The diamond spins and sparkles, Lulu gasps."),
  ("SPIRAL",O,"An orange swirly spiral shape.","The spiral twirls, Tiko spins along.")],"shapes song,rectangle diamond spiral")
ep("PS-72","Puppy, Goldfish, Guinea Pig! 🐶","pets",["PIP","BOBO","ZIZI"],"A bright pet shop window with plants and toys.","soft ukulele pop with whistling",
 ["Knock knock, pet friends!","Waggy puppy!","Bubbly goldfish!","Squeaky guinea pig, hooray!"],
 ("Pip, Bobo and Zizi look into a bright pet corner.","They press noses close, smiling.","PET FRIENDS!"),
 [("PUPPY",BR,"A fluffy puppy wags its tail.","The puppy licks Bobo's cheek, he giggles."),
  ("GOLDFISH",O,"A goldfish in a bowl.","The goldfish blows bubbles, Zizi blows too."),
  ("GUINEA PIG",K,"A guinea pig munches a carrot slice.","The guinea pig munches, Pip peeps.")],"pets song,puppy goldfish guinea pig")
ep("PS-73","Picnic! Sandwich, Lemonade, Muffin! 🧺","picnic food",["ROSE","LULU","BOBO"],"A sunny hill with a picnic blanket and trees.","summer indie pop with handclaps",
 ["Spread the blanket, picnic time!","Munch, a sandwich!","Sip, lemonade!","Yum, a muffin, hooray!"],
 ("Grandma Rose, Lulu and Bobo flap out a picnic blanket on the hill.","The blanket floats down, they sit and cheer.","PICNIC TIME!"),
 [("SANDWICH",G,"Bobo holds a big sandwich.","Bobo takes a huge bite, cheeks full."),
  ("LEMONADE",Y,"A jug of lemonade.","Lulu pours lemonade, it sparkles."),
  ("MUFFIN",BR,"A blueberry muffin.","Rose shares a muffin, everyone smiles.")],"picnic song,sandwich lemonade muffin")
ep("PS-74","Beach Day! Sandcastle, Shell, Seagull! 🏖️","beach",["TOOT","KAI","ZIZI"],"A sunny beach with soft sand and gentle waves.","tropical house-lite with marimba",
 ["Sunny day, at the beach!","Build a sandcastle!","Shiny shell!","Squawk, a seagull, hooray!"],
 ("Toot, Kai and Zizi sit on the sand with buckets and spades.","They dig and toss sand happily.","BEACH DAY!"),
 [("SANDCASTLE",Y,"A tall sandcastle.","Toot pats the sandcastle top, it stands tall."),
  ("SHELL",K,"Zizi holds a pink shell to her ear.","Zizi listens to the shell and smiles."),
  ("SEAGULL",GY,"A friendly seagull lands nearby.","The seagull hops and squawks, Kai laughs.")],"beach song,sandcastle shell seagull")
ep("PS-75","Camping! Tent, Lantern, Marshmallow! ⛺","camping",["TIKO","BOBO","LULU"],"A cosy forest campsite at dusk with stars appearing.","campfire acoustic sing-along",
 ["Camp camp, under the stars!","Zip zip, a tent!","Glow glow, a lantern!","Gooey marshmallow, hooray!"],
 ("Tiko, Bobo and Lulu stand by a little tent at dusk.","They unzip the tent and peek in, excited.","CAMPING!"),
 [("TENT",G,"A green tent with a cosy inside.","Bobo crawls into the tent and pops his head out."),
  ("LANTERN",Y,"Lulu holds a glowing lantern.","Lulu lifts the lantern, warm light glows."),
  ("MARSHMALLOW",K,"A toasted marshmallow on a stick.","Tiko blows on the marshmallow and takes a gooey bite.")],"camping song,tent lantern marshmallow")
ep("PS-76","Rainy Day! Umbrella, Raincoat, Puddle! ☔","rainy day",["PIP","ZIZI","KAI"],"A rainy street with soft drizzle and colourful houses.","plinky raindrop marimba pop",
 ["Drip drop, it's raining!","Open the umbrella!","Yellow raincoat!","Splash, a puddle, hooray!"],
 ("Pip, Zizi and Kai stand at a doorway watching drizzle.","Raindrops patter, they hold out hands to feel the rain.","IT'S RAINING!"),
 [("UMBRELLA",R,"Zizi opens a red umbrella.","The umbrella pops open, Zizi twirls it."),
  ("RAINCOAT",Y,"Kai in a yellow raincoat.","Kai pulls up the hood and grins."),
  ("PUDDLE",B,"A big puddle on the path.","They jump into the puddle, splash, giggling.")],"rainy day song,umbrella raincoat puddle")
ep("PS-77","Tropical! Kiwi, Pineapple, Coconut! 🍍","tropical fruits",["TOOT","BOBO","LULU"],"A sunny tropical island with palm trees.","reggaeton-lite kids beat",
 ["Island time, tropical fruit!","Fuzzy kiwi!","Spiky pineapple!","Knock knock, coconut, hooray!"],
 ("Toot, Bobo and Lulu walk under palm trees.","A palm tree sways, fruit wobbles above, they look up.","TROPICAL FRUIT!"),
 [("KIWI",G,"Bobo holds a cut kiwi.","Bobo shows the green kiwi inside, wow."),
  ("PINEAPPLE",Y,"Lulu holds a pineapple.","Lulu wears the pineapple top like a hat and laughs."),
  ("COCONUT",BR,"Toot holds a coconut with his trunk.","Toot knocks the coconut, it goes tok tok, everyone laughs.")],"fruits song,kiwi pineapple coconut")
ep("PS-78","Broccoli, Cucumber, Pepper! 🥦","vegetables",["ROSE","KAI","ZIZI"],"A bright kitchen counter with a chopping board.","sultry-cute tango with accordion",
 ["Wash wash, green veggies!","Little tree, broccoli!","Crunchy cucumber!","Red pepper, hooray!"],
 ("Grandma Rose washes vegetables in a bowl; Kai and Zizi stand on stools.","Water splashes, the kids help scrub.","WASH THE VEGGIES!"),
 [("BROCCOLI",G,"Kai holds broccoli like a tiny tree.","Kai makes the broccoli walk like a tree."),
  ("CUCUMBER",G,"Zizi holds cucumber slices over her eyes.","Zizi puts cucumber on her eyes and giggles."),
  ("PEPPER",R,"A shiny red pepper.","Rose shows the pepper, the kids say ooh.")],"vegetables song,broccoli cucumber pepper")
ep("PS-79","Goat, Donkey, Rooster! 🐐 Farm Song","farm animals",["PIP","BOBO","LULU"],"A morning farmyard with a fence and sunrise.","honky-tonk piano",
 ["Cock-a-doodle, morning farm!","Maa maa, a goat!","Hee-haw, a donkey!","Cock-a-doodle, rooster, hooray!"],
 ("Pip, Bobo and Lulu lean on the farm fence at sunrise.","The sun rises, they stretch and smile.","MORNING FARM!"),
 [("GOAT",GY,"A little goat nibbles grass.","The goat bleats and hops, Bobo hops too."),
  ("DONKEY",BR,"A friendly donkey.","The donkey wiggles its long ears, Lulu laughs."),
  ("ROOSTER",R,"A proud rooster on the fence.","The rooster crows, Pip copies with a tiny peep.")],"farm song,goat donkey rooster")
ep("PS-80","Bamboo Forest! Panda, Sloth, Koala! 🐼","cuddly animals",["TIKO","ZIZI","KAI"],"A green bamboo forest with soft light.","plucky koto pop",
 ["Hush hush, in the bamboo!","Munch munch, panda!","Slow slow, sloth!","Hug hug, koala, hooray!"],
 ("Tiko, Zizi and Kai walk through tall green bamboo.","Bamboo sways, they look around in wonder.","IN THE BAMBOO!"),
 [("PANDA",GY,"A baby panda munches bamboo.","The panda rolls over munching, Zizi giggles."),
  ("SLOTH",BR,"A sloth hangs from a branch.","The sloth waves very slowly, Kai waves slowly back."),
  ("KOALA",GY,"A koala hugs a tree.","The koala hugs the tree, Tiko hugs Kai.")],"animals song,panda sloth koala")
ep("PS-81","Kangaroo, Crocodile, Ostrich! 🦘","animals from far away",["TOOT","BOBO","LULU"],"A sunny red-earth bushland with gum trees.","didgeridoo groove with clapsticks",
 ["G'day, let's go explore!","Hop hop, kangaroo!","Snap snap, crocodile!","Run run, ostrich, hooray!"],
 ("Toot, Bobo and Lulu wear explorer hats in the bushland.","They tip their hats and set off smiling.","LET'S EXPLORE!"),
 [("KANGAROO",O,"A kangaroo with a joey in its pouch.","The kangaroo hops, the joey peeks out, Bobo hops."),
  ("CROCODILE",G,"A smiling cartoon crocodile in a river.","The crocodile snaps playfully and smiles."),
  ("OSTRICH",BR,"A tall ostrich.","The ostrich bobs its long neck, Lulu copies.")],"animals song,kangaroo crocodile ostrich")
ep("PS-82","Desert! Camel, Cactus, Pyramid! 🐫","desert",["PIP","KAI","ZIZI"],"A golden desert with sand dunes and a blue sky.","oud and hand-drum pop",
 ["Sandy sandy, the desert!","Bumpy camel!","Prickly cactus!","Pointy pyramid, hooray!"],
 ("Pip, Kai and Zizi stand on a sand dune in sun hats.","Wind blows sand ripples, they shade their eyes.","THE DESERT!"),
 [("CAMEL",BR,"A friendly camel kneels.","The camel blinks long lashes, Zizi pats it."),
  ("CACTUS",G,"A cactus with a flower.","Kai carefully points at the cactus, ouch face, then laughs."),
  ("PYRAMID",Y,"A big pyramid far away.","They point at the pyramid and cheer.")],"desert song,camel cactus pyramid")
ep("PS-83","Robot, Kite, Puzzle! 🤖 Toys Song","toys",["TIKO","LULU","BOBO"],"A sunny playroom with shelves.","8-bit chiptune",
 ["Beep boop, play time!","Beep, a robot!","Fly high, a kite!","Click, a puzzle, hooray!"],
 ("Tiko, Lulu and Bobo sit on the playroom floor.","A toy beeps, they turn and gasp.","PLAY TIME!"),
 [("ROBOT",GY,"A small friendly toy robot.","The robot walks and waves, Bobo dances like a robot."),
  ("KITE",R,"Lulu holds a red kite.","Lulu lifts the kite, it flutters."),
  ("PUZZLE",B,"Big plain puzzle pieces with no pictures or text.","Tiko clicks the last piece, everyone cheers.")],"toys song,robot kite puzzle")
ep("PS-84","Let's Bake! Whisk, Bowl, Oven! 🧁","baking",["ROSE","ZIZI","KAI"],"A sunny kitchen with flour on the counter.","kitchen percussion stomp with pots and pans",
 ["Aprons on, let's bake!","Whisk whisk!","Mix it in a bowl!","Warm oven, hooray!"],
 ("Grandma Rose, Zizi and Kai put on aprons.","They tie aprons and clap flour off their hands.","LET'S BAKE!"),
 [("WHISK",Y,"Zizi whisks eggs.","Zizi whisks fast, a little splash, she giggles."),
  ("BOWL",B,"A big mixing bowl.","Kai stirs the bowl, flour puffs on his nose."),
  ("OVEN",O,"Rose opens the oven with muffins inside.","The oven glows warm, everyone sniffs mmm.")],"baking song,whisk bowl oven")
ep("PS-85","Shorts, T-shirt, Sandals! 🩳 Summer Clothes","summer clothes",["TOOT","KAI","BOBO"],"A sunny garden with a sprinkler.","funky clavinet groove",
 ["Hot day, summer clothes!","Comfy shorts!","Cool t-shirt!","Flip flop, sandals, hooray!"],
 ("Toot, Kai and Bobo stand in the hot sunny garden fanning themselves.","They fan themselves and smile.","SUMMER CLOTHES!"),
 [("SHORTS",B,"Kai wears blue shorts.","Kai spins in his shorts."),
  ("T-SHIRT",G,"Bobo in a green t-shirt.","Bobo poses proudly in his t-shirt."),
  ("SANDALS",O,"Sandals on Kai's feet.","Kai taps his sandals, flip flop, they laugh.")],"clothes song,shorts t-shirt sandals")
ep("PS-86","Kitchen, Bedroom, Bathroom! 🏠 House Song","rooms",["TIKO","ZIZI","LULU"],"A cosy toy-like house cut open to show rooms.","musical theatre showtune",
 ["Come inside, our house!","Cook in the kitchen!","Sleep in the bedroom!","Splash in the bathroom, hooray!"],
 ("Tiko, Zizi and Lulu stand at the front door of a cosy house.","The door swings open, they step inside cheering.","OUR HOUSE!"),
 [("KITCHEN",O,"The kitchen with pots.","Zizi stirs a pot in the kitchen."),
  ("BEDROOM",P,"A bedroom with a cosy bed.","Lulu flops onto the bed and giggles."),
  ("BATHROOM",B,"A bathroom with a tub, no mirror.","Tiko splashes bubbles in the tub.")],"house song,rooms for kids,kitchen bedroom bathroom")
ep("PS-87","Chair, Table, Bed! 🪑 Furniture Song","furniture",["ROSE","BOBO","KAI"],"A tidy sunny living room.","soft rock ballad with piano",
 ["Look around, what's in the room?","Sit on a chair!","Eat at the table!","Sleep in the bed, hooray!"],
 ("Grandma Rose, Bobo and Kai stand in the middle of the living room.","They turn around looking at everything, curious.","WHAT'S IN THE ROOM?"),
 [("CHAIR",R,"Bobo sits on a red chair.","Bobo plops on the chair and swings his legs."),
  ("TABLE",BR,"A wooden table with fruit.","Kai taps the table and smiles."),
  ("BED",B,"A big comfy bed.","Rose fluffs the pillow, the kids yawn.")],"furniture song,chair table bed,learn words")
ep("PS-88","Doctor, Chef, Farmer! 👩‍🍳 Dress Up","jobs",["TOOT","LULU","ZIZI"],"A dress-up corner with a costume rack.","upbeat gospel choir with claps",
 ["Dress up, what will we be?","Doctor, doctor!","Chef, chef!","Farmer, farmer, hooray!"],
 ("Toot, Lulu and Zizi stand by a rack of costumes.","They pull out costumes and gasp.","DRESS UP!"),
 [("DOCTOR","#26A69A","Lulu wears a doctor coat with a toy stethoscope.","Lulu listens to Toot's heart, Toot giggles."),
  ("CHEF",O,"Zizi wears a chef hat.","Zizi stirs a toy pot and tastes, yum."),
  ("FARMER",G,"Toot wears a straw hat.","Toot holds a toy carrot proudly, they cheer.")],"jobs song,doctor chef farmer,dress up for kids")
ep("PS-89","Under, Behind, Inside! 🙈 Hide and Seek","position words",["TIKO","BOBO","ZIZI"],"A cosy playroom with a table, sofa and a big basket.","sneaky tiptoe cartoon swing",
 ["Hide and seek, where are you?","Under the table!","Behind the sofa!","Inside the basket, hooray!"],
 ("Tiko covers his eyes; Bobo and Zizi tiptoe away.","Tiko counts with eyes covered, the kids tiptoe and giggle.","WHERE ARE YOU?"),
 [("UNDER",B,"Bobo hides under the table.","Bobo peeks out from under the table."),
  ("BEHIND",P,"Zizi hides behind the sofa.","Zizi pops up from behind the sofa."),
  ("INSIDE",O,"Tiko finds a wiggling basket.","Tiko opens the basket, both kids pop out laughing.")],"hide and seek song,under behind inside")
ep("PS-90","River, Mountain, Waterfall! 🏞️","nature",["PIP","LULU","KAI"],"A green valley with a river and mountains.","epic adventure orchestral with choir",
 ["Big adventure, look around!","Flowing river!","Tall mountain!","Splashy waterfall, hooray!"],
 ("Pip, Lulu and Kai stand on a little bridge in the valley with backpacks.","They lift their arms at the view, amazed.","BIG ADVENTURE!"),
 [("RIVER",B,"A sparkling river.","A little leaf boat floats down the river, Lulu waves."),
  ("MOUNTAIN",GY,"A tall mountain with snowy top.","They look up at the mountain, wow."),
  ("WATERFALL","#26A69A","A gentle waterfall.","Mist sparkles, a rainbow forms, they cheer.")],"nature song,river mountain waterfall")
ep("PS-91","Dolphin, Jellyfish, Seahorse! 🐬","sea animals",["TIKO","ZIZI","BOBO"],"Inside a small round toy submarine looking at the sea.","dreamy underwater synth pop",
 ["Bubble bubble, under the sea!","Jump jump, dolphin!","Wobbly jellyfish!","Tiny seahorse, hooray!"],
 ("Tiko, Zizi and Bobo look out the round window of a toy submarine.","Bubbles float past, they press close to the window.","UNDER THE SEA!"),
 [("DOLPHIN",B,"A dolphin swims past.","The dolphin flips, Bobo claps."),
  ("JELLYFISH",K,"A glowing pink jellyfish.","The jellyfish wobbles, Zizi wobbles too."),
  ("SEAHORSE",O,"A tiny seahorse.","The seahorse bobs, Tiko waves.")],"sea animals,dolphin jellyfish seahorse")
ep("PS-92","Donut, Lollipop, Chocolate! 🍩","treats",["ROSE","LULU","KAI"],"A colourful candy shop corner.","candy pop with sparkly synths",
 ["Ding ding, sweet shop!","Round donut!","Swirly lollipop!","Yummy chocolate, hooray!"],
 ("Grandma Rose opens the door of a little sweet shop; Lulu and Kai peek in.","A bell jingles, the kids' eyes light up.","SWEET SHOP!"),
 [("DONUT",K,"A pink donut with sprinkles.","Lulu looks through the donut hole."),
  ("LOLLIPOP",P,"A swirly lollipop.","Kai licks the lollipop, it spins."),
  ("CHOCOLATE",BR,"A chocolate square.","Rose shares chocolate, chocolate smudge on Kai's nose.")],"treats song,donut lollipop chocolate")
ep("PS-93","Cereal, Waffle, Berries! 🧇 Breakfast Song","breakfast",["TOOT","ZIZI","BOBO"],"A bright morning kitchen.","morning acoustic pop with claps",
 ["Rise and shine, breakfast!","Crunchy cereal!","Squares, a waffle!","Juicy berries, hooray!"],
 ("Toot, Zizi and Bobo sit at the breakfast table in the sun.","Sunlight fills the room, they stretch and smile.","RISE AND SHINE!"),
 [("CEREAL",Y,"A bowl of cereal.","Bobo crunches cereal loudly, laughing."),
  ("WAFFLE",O,"A golden waffle.","Zizi drizzles syrup on the waffle."),
  ("BERRIES",P,"A bowl of mixed berries.","Toot tosses a berry into his mouth.")],"breakfast song,cereal waffle berries")
ep("PS-94","Loud, Quiet, Shhh! 🔊 Opposites","loud and quiet",["TOOT","KAI","LULU"],"A playroom with drums and pillows.","dynamic classical crescendo and hush",
 ["Listen listen, loud or quiet?","Boom! Loud!","Tiptoe, quiet!","Shhh, the baby's sleeping!"],
 ("Toot, Kai and Lulu sit in a circle with a small drum.","They lean in, listening carefully.","LOUD OR QUIET?"),
 [("LOUD",R,"Kai bangs a drum loudly.","Kai bangs the drum, Toot's ears flap."),
  ("QUIET",B,"Lulu tiptoes softly.","Lulu tiptoes, finger to lips."),
  ("SHHH",P,"Toot holds a sleeping baby doll.","Everyone whispers shhh and smiles softly.")],"opposites song,loud quiet,learn words")
ep("PS-95","Knock Knock! Open, Closed! 🚪","open and closed",["TIKO","BOBO","ZIZI"],"A row of colourful little doors in a playful wall.","cheeky cartoon swing with woodblocks",
 ["Knock knock, who's there?","Open!","Closed!","Peekaboo, hooray!"],
 ("Tiko, Bobo and Zizi stand in front of a colourful little door.","Tiko knocks, they wait with big grins.","KNOCK KNOCK!"),
 [("OPEN",G,"The door is open, Bobo peeks out.","The door swings open, Bobo waves."),
  ("CLOSED",R,"The door is closed.","The door shuts gently, they giggle."),
  ("PEEKABOO",P,"Zizi peeks through a little window in the door.","Zizi pops out, peekaboo, all laugh.")],"opposites song,open closed,peekaboo")
ep("PS-96","Left, Right, Around! 👈 Dance Song","directions",["TOOT","LULU","KAI"],"A barn dance floor with bunting and hay bales.","line-dance country with fiddle",
 ["Ready, partners, let's dance!","Step to the left!","Step to the right!","Turn around, hooray!"],
 ("Toot, Lulu and Kai stand in a row on the dance floor.","They tap their feet, ready to dance.","LET'S DANCE!"),
 [("LEFT",B,"All three step to the left.","They step left together and clap."),
  ("RIGHT",O,"All three step to the right.","They step right together and clap."),
  ("AROUND",P,"They turn around.","They spin around and laugh.")],"directions song,left right around,dance song")
ep("PS-97","Please, Thank You, Sorry! 💛 Manners Song","manners",["ROSE","BOBO","ZIZI"],"A sunny dining room.","warm soul ballad with piano",
 ["Kind words, let's say them!","Please, please!","Thank you!","Sorry, hug, hooray!"],
 ("Grandma Rose sits with Bobo and Zizi at the table.","Rose smiles warmly, the kids sit up straight.","KIND WORDS!"),
 [("PLEASE",Y,"Bobo holds out his plate politely.","Bobo asks nicely, Rose smiles and gives him a cookie."),
  ("THANK YOU",G,"Zizi receives a flower.","Zizi hugs the flower and smiles."),
  ("SORRY",K,"Bobo and Zizi hug after bumping.","They hug and laugh together.")],"manners song,please thank you sorry,kind words")
ep("PS-98","Hello, Goodbye, Hug! 👋 Friends Song","greetings",["TOOT","PIP","TIKO"],"A sunny garden gate with flowers.","sunny pop-rock with handclaps",
 ["Here come my friends!","Hello, hello!","Goodbye, goodbye!","Big hug, hooray!"],
 ("Toot stands at the garden gate; Pip and Tiko walk up the path.","Pip and Tiko arrive, Toot jumps with joy.","MY FRIENDS!"),
 [("HELLO",Y,"Toot waves hello.","Toot waves his trunk, they wave back."),
  ("GOODBYE",B,"Pip and Tiko wave goodbye at the gate.","They wave goodbye, Toot waves too."),
  ("HUG",K,"All three hug.","They squeeze into a big group hug.")],"greetings song,hello goodbye,friendship song")
ep("PS-99","Worm, Beetle, Dragonfly! 🪱 Garden Song","garden creatures",["PIP","KAI","LULU"],"A garden after rain with wet leaves and a puddle.","garage-rock-lite with fuzzy guitar",
 ["After rain, who comes out?","Wiggly worm!","Shiny beetle!","Zip zip, dragonfly, hooray!"],
 ("Pip, Kai and Lulu step out into the garden after rain.","They look down at the wet ground, curious.","WHO COMES OUT?"),
 [("WORM",K,"A cute pink worm pops out of soil.","The worm wiggles, Pip giggles."),
  ("BEETLE",G,"A shiny green beetle.","The beetle opens its wings, Kai gasps."),
  ("DRAGONFLY",B,"A blue dragonfly over the puddle.","The dragonfly zips around, Lulu follows it with her eyes.")],"bugs song,worm beetle dragonfly")
ep("PS-100","Mango, Peach, Blueberry! 🥭 Smoothie Song","fruits",["ROSE","BOBO","LULU"],"A bright kitchen with a blender.","samba with whistles and percussion",
 ["Whirr whirr, smoothie time!","Sweet mango!","Soft peach!","Little blueberry, hooray!"],
 ("Grandma Rose stands at a blender; Bobo and Lulu hold fruit.","The blender whirrs, the kids dance.","SMOOTHIE TIME!"),
 [("MANGO",O,"Bobo holds a mango.","Bobo drops the mango into the blender."),
  ("PEACH",K,"Lulu holds a fuzzy peach.","Lulu rubs the fuzzy peach on her cheek, giggling."),
  ("BLUEBERRY",N,"Blueberries in a cup.","They sip a purple smoothie, purple mustaches, laugh.")],"fruits song,mango peach blueberry,smoothie")
ep("PS-101","Dragon, Castle, Crown! 🐉 Fairy Tale Song","fairy tale",["TOOT","ZIZI","KAI"],"A friendly storybook kingdom with a hill castle.","medieval lute pop with recorder",
 ["Once upon a time!","Friendly dragon!","Big castle!","Shiny crown, hooray!"],
 ("Toot, Zizi and Kai stand on a hill looking at a storybook castle.","A flag waves, they gasp happily.","ONCE UPON A TIME!"),
 [("DRAGON",G,"A tiny friendly green dragon.","The dragon puffs a heart-shaped cloud of smoke, Kai laughs."),
  ("CASTLE",GY,"A pastel castle.","The castle gate opens, they cheer."),
  ("CROWN",Y,"Zizi wears a golden crown.","Zizi bows with the crown, everyone claps.")],"fairy tale song,dragon castle crown")
ep("PS-102","Ship, Island, Treasure! 🏝️ Adventure Song","pirate adventure",["TIKO","BOBO","LULU"],"A little wooden toy ship on a calm sea.","jolly pirate-style polka (not scary)",
 ["Ahoy, sail away!","Big ship!","Little island!","Shiny treasure, hooray!"],
 ("Tiko, Bobo and Lulu stand on the deck of a little toy ship.","The sail fills, they cheer ahoy.","AHOY!"),
 [("SHIP",BR,"The little ship sails.","The ship rocks gently, Bobo holds the wheel."),
  ("ISLAND",G,"A tiny island with one palm tree.","They spot the island and point."),
  ("TREASURE",Y,"Shiny golden coins in the sand.","Lulu digs up sparkly coins, everyone cheers.")],"adventure song,ship island treasure")
ep("PS-103","Unicorn, Fairy, Wand! 🦄 Magic Song","magic",["TOOT","ZIZI","LULU"],"A sparkly flower meadow with soft pastel light.","sparkly fairy waltz with harp and bells",
 ["Sparkle sparkle, magic time!","Pretty unicorn!","Tiny fairy!","Swish, a wand, hooray!"],
 ("Toot, Zizi and Lulu sit in the sparkly meadow; glitter floats.","Glitter swirls around them, they reach out amazed.","MAGIC TIME!"),
 [("UNICORN",P,"A cute baby unicorn with a pastel mane.","The unicorn prances and sparkles, Zizi gasps."),
  ("FAIRY",K,"A tiny glowing fairy.","The fairy flutters around Lulu."),
  ("WAND",Y,"Toot holds a star wand.","Toot waves the wand, flowers bloom, everyone cheers.")],"magic song,unicorn fairy wand")
ep("PS-104","Wake the Volcano! Rumble, Lava, Pop! 🌋","volcano fun",["TIKO","KAI","BOBO"],"A friendly cartoon volcano island with palm trees.","tropical drum and bass-lite",
 ["Rumble rumble, what's that?","Rumble!","Hot lava!","Pop pop, confetti, hooray!"],
 ("Tiko, Kai and Bobo stand safely far from a friendly cartoon volcano.","The ground rumbles softly, they hold hands.","WHAT'S THAT?"),
 [("RUMBLE",BR,"The volcano shakes gently.","The volcano wobbles, they wobble too, giggling."),
  ("LAVA",O,"Orange glowing lava trickles far away.","Lava glows far away, Kai says wow."),
  ("POP",P,"The volcano pops out colourful confetti.","Confetti bursts from the volcano, they dance.")],"volcano song,adventure for kids")
assert len(E)>=61, len(E)
words=set()
for e in E:
    for s in e["spec"]["shots"][1:]:
        assert s["word"] not in words, s["word"]; words.add(s["word"])
json.dump(E, open("plans/preschool_60.json","w"), ensure_ascii=False)
print(len(E))
