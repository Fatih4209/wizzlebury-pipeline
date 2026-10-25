# 30 daily preschool learning shorts. Every episode: its own song style, its own reveal (never the surprise box), its own words.
import json, datetime as dt

def S(see, move, word, expect, color=None):
    d = {"see": see, "move": move, "word": word, "expect": expect}
    if color: d["color"] = color
    return d

E = []
def ep(code, title, topic, cast, place, music, lines, shots, tags):
    E.append(dict(code=code, title=title, topic=topic, cast=cast, place=place, music=music, lines=lines, shots=shots, tags=tags))

ep("PS-04", "Count the Stars 1, 2, 3! ⭐ Numbers Song for Kids", "numbers 1 to 3", ["TOOT","KAI","ZIZI"],
   "A cosy bedroom at night with a big round open window, a deep blue starry sky outside, a soft rug and a warm little lamp glow.",
   "soft twinkly lullaby-pop with music box, glockenspiel and gentle claps",
   ["Twinkle twinkle, let's count!", "One! One little star!", "Two! Two little stars!", "Three! Three stars, goodnight!"],
   [S("Toot, Kai and Zizi sit together on the rug in front of the open window, looking up at the dark sky with excited faces; Toot raises his trunk.",
      "Toot puffs a swirl of golden sparkles out of the window into the night sky; Kai and Zizi gasp and point up.", "LET'S COUNT!",
      "Toot puffs golden sparkles into the night sky while Kai and Zizi point."),
    S("One big glowing golden star floats in front of the window; Kai holds up one finger, smiling.", "The single star twinkles and bobs; Kai bounces and shows one finger.", "ONE",
      "One glowing star floats by the window and Kai shows one finger.", "#FFC107"),
    S("Two glowing golden stars float in front of the window; Zizi holds up two fingers, delighted.", "The two stars circle each other; Zizi wiggles two fingers and giggles.", "TWO",
      "Two stars circle each other and Zizi shows two fingers.", "#1E88E5"),
    S("Three glowing golden stars float in a row above the three friends on the rug.", "The three stars twinkle; the friends sway, wave goodnight and Toot gives a cute sleepy yawn.", "THREE",
      "Three stars twinkle above the friends, who wave goodnight.", "#8E24AA")],
   "numbers song,counting song,learn numbers,count to 3,one two three,stars")

ep("PS-05", "Grandma's Garden: Pull Up the Veggies! 🥕 Vegetables Song", "vegetables", ["ROSE","LULU","BOBO"],
   "A sunny vegetable garden behind a cottage, neat soil beds with leafy plants, a wooden fence and blue sky.",
   "country hoedown with banjo, fiddle and foot stomps",
   ["Pull, pull, what will grow?", "Crunch crunch, a carrot!", "Pop pop, green peas!", "Pumpkin, pumpkin, hooray!"],
   [S("Grandma Rose kneels by a garden bed; Lulu and Bobo hold a big leafy green top sticking out of the soil, ready to pull.",
      "Lulu and Bobo tug the leaves, the soil wiggles, Grandma Rose cheers them on.", "WHAT WILL GROW?",
      "Lulu and Bobo pull leaves out of the soil while Grandma Rose cheers."),
    S("Lulu proudly holds up a big bright orange carrot with a leafy top; Grandma Rose claps.", "Lulu lifts the carrot high and takes a tiny crunchy bite, eyes sparkling.", "CARROT",
      "Lulu holds up an orange carrot and takes a bite.", "#FB8C00"),
    S("Bobo holds a fat open green pea pod with round peas inside.", "Bobo squeezes the pod, the peas pop out and bounce, he laughs.", "PEAS",
      "Bobo opens a pea pod and the peas pop out.", "#43A047"),
    S("A huge round orange pumpkin sits between the three; all hug it.", "They try to lift the pumpkin, wobble, and Bobo plops down laughing.", "PUMPKIN",
      "The three hug a huge pumpkin and Bobo plops down laughing.", "#E65100")],
   "vegetables song,learn vegetables,carrot,peas,pumpkin,garden for kids")

ep("PS-06", "Bubble Shapes! Circle, Square, Triangle 🔵 Shapes Song", "shapes", ["TOOT","BOBO","KAI"],
   "A bright playroom with soft colourful floor mats, big windows and plants.",
   "electro-pop kids song with synth bleeps and handclaps",
   ["Blow a bubble, what's the shape?", "Round and round, a circle!", "Four sides, a square!", "One, two, three, triangle, hooray!"],
   [S("Toot blows a giant shimmering soap bubble from his trunk; Bobo and Kai watch wide-eyed.", "The bubble grows and wobbles, Bobo and Kai lean in amazed.", "WHAT SHAPE?",
      "Toot blows a giant soap bubble while Bobo and Kai watch."),
    S("A big soft round red cushion shaped like a circle floats; Kai hugs it.", "Kai spins with the round red circle cushion, smiling.", "CIRCLE",
      "Kai hugs and spins with a round red cushion.", "#E53935"),
    S("A soft blue square foam block sits on the mat; Bobo stands on it like a stage.", "Bobo bounces on the blue square block and waves.", "SQUARE",
      "Bobo bounces on a blue square block.", "#1E88E5"),
    S("A big green soft triangle frame stands up; all three peek through it.", "The three peek through the green triangle and burst out laughing.", "TRIANGLE",
      "The three peek through a green triangle and laugh.", "#43A047")],
   "shapes song,learn shapes,circle,square,triangle,shapes for toddlers")

ep("PS-07", "Beep Beep! Car, Bus, Train! 🚗 Vehicles Song for Kids", "vehicles", ["TIKO","KAI","LULU"],
   "A big colourful toy-city play mat in a sunny room, with little roads, a toy tunnel and toy trees.",
   "rock and roll kids song with electric guitar, drums and honk sounds",
   ["Beep beep, who's in the tunnel?", "Vroom vroom, a car!", "Honk honk, a big bus!", "Choo choo, a train, hooray!"],
   [S("Tiko crouches by a toy tunnel on the play mat; Kai and Lulu kneel and peek in; two little headlights glow inside.", "The headlights glow brighter, Tiko's ears perk up, the friends gasp.", "WHO'S COMING?",
      "Tiko and friends peek into a toy tunnel with glowing headlights."),
    S("A shiny red toy car rolls out of the tunnel; Kai cheers.", "The red car zooms in a little circle, Kai claps.", "CAR",
      "A red toy car rolls out and Kai claps.", "#E53935"),
    S("A big yellow toy bus rolls along the road; Lulu waves at it.", "The yellow bus drives by slowly, Lulu waves and giggles.", "BUS",
      "A yellow toy bus drives by and Lulu waves.", "#FFC107"),
    S("A colourful toy train circles the play mat; all three sit behind it.", "The train circles and all three move their arms like train wheels, laughing.", "TRAIN",
      "A toy train circles and the friends chug like a train.", "#1E88E5")],
   "vehicles song,car bus train,learn vehicles,toy cars,choo choo,transport for kids")

ep("PS-08", "Sunny, Rainy, Snowy! ☀️ Weather Song for Kids", "weather", ["TOOT","ZIZI","BOBO"],
   "A green grassy hilltop with wildflowers, wide open sky.",
   "calypso with steel drums and shakers",
   ["Fluffy cloud, what's the weather?", "Sunny, sunny, shine shine!", "Rainy, rainy, drip drop!", "Snowy, snowy, brrr, hooray!"],
   [S("A small friendly fluffy white cloud floats low over Toot, Zizi and Bobo on the hill; they look up curious.", "The cloud bobs and spins above them, they reach up to it.", "WHAT'S THE WEATHER?",
      "A fluffy cloud floats low over the friends on the hill."),
    S("Bright warm sunshine; Zizi wears round sunglasses and dances.", "Sun rays sparkle, Zizi dances in the sunshine.", "SUNNY",
      "Zizi dances in the sunshine with sunglasses.", "#FFC107"),
    S("The little cloud drizzles gentle rain; Bobo holds a yellow umbrella.", "Raindrops patter on the umbrella, Bobo splashes in a tiny puddle.", "RAINY",
      "Light rain falls and Bobo holds a yellow umbrella.", "#1E88E5"),
    S("Soft snowflakes fall on the hill; Toot catches them on his trunk.", "Snowflakes swirl, Toot catches them, the friends shiver and giggle.", "SNOWY",
      "Snowflakes fall and Toot catches them on his trunk.", "#5C6BC0")],
   "weather song,sunny rainy snowy,learn weather,weather for kids,rain,snow")

ep("PS-09", "Shake Your Head, Clap Your Hands! 🙌 Body Dance Song", "body parts", ["TOOT","LULU","KAI"],
   "A sunny lawn with colourful bunting strung between two trees.",
   "funky disco with slap bass and handclaps",
   ["Toot toot, dance with me!", "Shake shake, shake your head!", "Clap clap, clap your hands!", "Stomp stomp, stomp your feet, hooray!"],
   [S("Toot, Lulu and Kai strike a happy dance pose on the lawn under the bunting.", "Toot flaps his big ears and all three start to dance.", "DANCE WITH US!",
      "The three friends start dancing on the lawn."),
    S("All three shake their heads happily, Lulu's buns bouncing.", "They shake their heads side to side to the beat.", "HEAD", "The friends shake their heads.", "#E53935"),
    S("All three clap their hands above their heads, Toot claps his ears.", "They clap their hands to the beat with big smiles.", "HANDS", "The friends clap their hands.", "#FFC107"),
    S("All three stomp their feet on the grass.", "They stomp their feet, Kai plops onto the grass and laughs.", "FEET", "The friends stomp and Kai plops down laughing.", "#43A047")],
   "body parts song,head hands feet,dance song for kids,action song,toddler dance")

ep("PS-10", "Who's in the Sea? Fish, Crab, Whale! 🐠 Sea Animals Song", "sea animals", ["PIP","ZIZI","KAI"],
   "A sunny sandy beach with gentle turquoise waves and a few shells.",
   "surf rock beach song with ukulele and twangy guitar",
   ["Splash splash, who's in the sea?", "Swim swim, a little fish!", "Snip snip, a crab!", "Spray spray, a whale, hooray!"],
   [S("Pip, Zizi and Kai stand at the water's edge as a gentle wave rolls in.", "The wave splashes softly at their feet, they squeal and hop back.", "WHO'S IN THE SEA?",
      "A wave splashes at the friends' feet on the beach."),
    S("A cute orange fish leaps out of a wave in front of Zizi.", "The fish jumps in an arc, Zizi gasps with joy.", "FISH", "An orange fish jumps from the wave.", "#FB8C00"),
    S("A small cute red crab walks sideways on the sand towards Kai.", "The crab snips its claws, Kai giggles and wiggles his fingers back.", "CRAB", "A red crab walks sideways to Kai.", "#E53935"),
    S("A friendly blue whale far out in the sea blows a tall water fountain.", "The whale sprays a fountain, the three cheer and wave.", "WHALE", "A whale sprays water and the friends cheer.", "#1E88E5")],
   "sea animals song,fish crab whale,ocean animals for kids,beach,under the sea")

ep("PS-11", "Toy Wagon! Ball, Teddy, Blocks! 🧸 Toys Song for Kids", "toys", ["TIKO","BOBO","LULU"],
   "A cosy, sunny kids' bedroom with a soft rug, shelves and a window.",
   "toy marching band with snare drum, glockenspiel and tuba",
   ["Roll roll, here's the wagon!", "Bounce bounce, a ball!", "Hug hug, a teddy!", "Stack it up, blocks, hooray!"],
   [S("Tiko pulls a little red wagon covered with a blanket; Bobo and Lulu kneel on the rug, curious.", "The wagon rolls in, the blanket wiggles, Bobo and Lulu lean in.", "TOY TIME!",
      "Tiko pulls in a covered red wagon."),
    S("A striped beach ball bounces out of the wagon; Bobo reaches for it.", "The ball bounces, Bobo catches it and laughs.", "BALL", "A striped ball bounces and Bobo catches it.", "#E53935"),
    S("Lulu hugs a plain soft brown teddy bear.", "Lulu squeezes the teddy and sways happily.", "TEDDY", "Lulu hugs a brown teddy bear.", "#8D6E63"),
    S("A tower of plain colourful wooden blocks with nothing on them stands on the rug.", "The tower wobbles and softly tumbles, everyone laughs.", "BLOCKS", "A block tower wobbles and tumbles.", "#43A047")],
   "toys song,ball teddy blocks,learn toys,toy wagon,toys for toddlers")

ep("PS-12", "Make a Rainbow! Green, Pink, Purple! 🌈 Colors Song", "colors green pink purple", ["TOOT","ZIZI","BOBO"],
   "A sunny garden with a little pond, flower beds and soft green grass.",
   "laid-back reggae with offbeat guitar and organ",
   ["Toot toot, make a rainbow!", "Green, green, a froggy!", "Pink, pink, a flower!", "Purple, purple, hooray!"],
   [S("Toot sprays a fine water mist from his trunk; a soft rainbow appears over Zizi and Bobo.", "The rainbow shimmers into view, Zizi and Bobo gasp and point.", "MAKE A RAINBOW!",
      "Toot sprays mist and a rainbow appears."),
    S("A cute little green frog sits on a lily pad at the pond; Bobo kneels close.", "The frog hops, Bobo jumps back giggling.", "GREEN", "A green frog hops by the pond.", "#43A047"),
    S("Zizi smells a big pink flower in the flower bed.", "Zizi sniffs the pink flower and smiles dreamily.", "PINK", "Zizi smells a pink flower.", "#EC407A"),
    S("All three stand under a big purple umbrella.", "They twirl the purple umbrella and dance.", "PURPLE", "The friends dance under a purple umbrella.", "#8E24AA")],
   "colors song,learn colors,green pink purple,rainbow,colors for toddlers")

ep("PS-13", "Roar! Lion, Monkey, Zebra! 🦁 Jungle Animals Song", "jungle animals", ["TIKO","KAI","LULU"],
   "The edge of a friendly sunny jungle with giant leaves, vines and colourful flowers.",
   "jungle groove with bongos and marimba",
   ["Roar roar, who's in the jungle?", "Roar, roar, a lion!", "Oo oo ah ah, a monkey!", "Stripes, stripes, a zebra, hooray!"],
   [S("Tiko, Kai and Lulu peek out from behind giant green leaves.", "The leaves rustle, Tiko gives a tiny roar, Kai and Lulu giggle.", "WHO'S IN THE JUNGLE?",
      "The friends peek behind giant leaves and Tiko gives a tiny roar."),
    S("A cute fluffy baby lion sits on a rock; Tiko waves.", "The baby lion gives a tiny roar and shakes its mane.", "LION", "A baby lion roars on a rock.", "#FB8C00"),
    S("A playful little monkey hangs from a vine.", "The monkey swings and scratches its head, Lulu copies it.", "MONKEY", "A monkey swings and Lulu copies it.", "#8D6E63"),
    S("A cute zebra foal stands near the friends.", "The zebra trots in place and swishes its tail, all cheer.", "ZEBRA", "A zebra trots and the friends cheer.", "#37474F")],
   "jungle animals song,lion monkey zebra,animal song for kids,safari,zoo animals")

ep("PS-14", "Count the Cookies 4, 5, 6! 🍪 Numbers Song", "numbers 4 to 6", ["TOOT","BOBO","ZIZI"],
   "A warm sunny kitchen with a wooden table, a little oven and pots on shelves.",
   "jazzy swing with walking bass, brushes and a muted trumpet",
   ["Ding! The cookies are ready!", "Four, four cookies!", "Five, five cookies!", "Six, six cookies, yum!"],
   [S("Toot holds a tray of round cookies with his trunk over the table; Bobo and Zizi sit, eyes huge.", "Toot sets the tray down, steam curls up, the kids lick their lips.", "COOKIE TIME!",
      "Toot brings a tray of cookies to Bobo and Zizi."),
    S("Four round cookies in a neat row on a plate.", "The four cookies wiggle cutely, Zizi taps each one.", "FOUR", "Four cookies on a plate.", "#E53935"),
    S("Five round cookies in a row; Bobo stares at them.", "Bobo counts with his finger, nodding.", "FIVE", "Five cookies and Bobo counts them.", "#1E88E5"),
    S("Six round cookies; Bobo sneaks one to his mouth.", "Bobo takes a cheeky bite, Toot and Zizi laugh.", "SIX", "Six cookies and Bobo sneaks a bite.", "#43A047")],
   "counting song,numbers 4 5 6,count cookies,learn numbers,math for toddlers")

ep("PS-15", "Good Morning, Breakfast! Milk, Toast, Egg! 🥛", "breakfast foods", ["ROSE","KAI","ZIZI"],
   "A sunny breakfast table by a window with a checked tablecloth and flowers.",
   "sunny acoustic folk with whistling and guitar",
   ["Good morning, breakfast time!", "Glug glug, milk!", "Munch munch, toast!", "Crack, an egg, hooray!"],
   [S("Grandma Rose lifts a cloth from a breakfast tray; Kai and Zizi sit at the table, excited.", "The cloth lifts, sunlight sparkles on the food, the kids cheer.", "BREAKFAST TIME!",
      "Grandma Rose uncovers a breakfast tray."),
    S("Kai drinks a glass of milk and has a little milk mustache.", "Kai gulps, lowers the glass and grins with a milk mustache.", "MILK", "Kai drinks milk and gets a milk mustache.", "#1E88E5"),
    S("Zizi holds a golden slice of toast.", "Zizi takes a crunchy bite of toast and wiggles happily.", "TOAST", "Zizi bites a slice of toast.", "#FB8C00"),
    S("A boiled egg in an egg cup; Zizi taps it with a spoon.", "The shell cracks, everyone claps.", "EGG", "Zizi taps a boiled egg and it cracks.", "#FFC107")],
   "breakfast song,milk toast egg,food song for kids,good morning song")

ep("PS-16", "Peekaboo! Happy, Sad, Surprised! 😀 Feelings Song", "feelings", ["TOOT","LULU","BOBO"],
   "A cosy living room with a big sofa, cushions and a warm lamp.",
   "gentle piano pop that turns bouncy and upbeat",
   ["Peekaboo, how do you feel?", "Big smile, I'm happy!", "Boo hoo, I'm sad!", "Oh wow, surprised, hooray!"],
   [S("Lulu and Bobo hold up a soft blanket; Toot hides behind it, only his ears showing.", "Toot pops out from behind the blanket, peekaboo, they all giggle.", "HOW DO YOU FEEL?",
      "Toot pops out from behind a blanket: peekaboo."),
    S("Lulu beams with the biggest smile.", "Lulu smiles wide and bounces on the sofa.", "HAPPY", "Lulu smiles big.", "#FFC107"),
    S("Bobo pouts with a tiny tear; Toot pats his head with his trunk.", "Bobo sniffles, Toot pats him and Bobo starts to smile.", "SAD", "Bobo looks sad and Toot comforts him.", "#1E88E5"),
    S("All three gasp with big round mouths and wide eyes.", "They gasp, then burst into laughter together.", "SURPRISED", "The friends look surprised then laugh.", "#8E24AA")],
   "feelings song,emotions for kids,happy sad surprised,peekaboo,social emotional learning")

ep("PS-17", "Bee, Butterfly, Ladybug! 🐝 Garden Bugs Song", "garden bugs", ["PIP","LULU","KAI"],
   "A sunny flower garden full of colourful blooms.",
   "playful pizzicato strings with a kazoo",
   ["Look look, who's in the garden?", "Buzz buzz, a bee!", "Flutter flutter, a butterfly!", "Spots, spots, a ladybug, hooray!"],
   [S("Kai looks through a big toy magnifying glass at the flowers; Lulu and Pip lean in.", "Kai moves the magnifying glass, his eye looks huge, Lulu and Pip giggle.", "WHO'S IN THE GARDEN?",
      "Kai looks through a magnifying glass at the flowers."),
    S("A cute round bee with big eyes hovers over a flower.", "The bee buzzes in a little loop, Pip flaps along.", "BEE", "A cute bee buzzes over a flower.", "#FFC107"),
    S("A colourful butterfly lands on Lulu's hand.", "The butterfly flutters its wings, Lulu smiles softly.", "BUTTERFLY", "A butterfly lands on Lulu's hand.", "#8E24AA"),
    S("A red spotted ladybug crawls on a leaf.", "The ladybug opens its wings and flies off, everyone waves.", "LADYBUG", "A ladybug flies off a leaf.", "#E53935")],
   "bugs song,insects for kids,bee butterfly ladybug,garden song,learn insects")

ep("PS-18", "Get Dressed! Hat, Socks, Shoes! 👟 Clothes Song", "clothes", ["TIKO","ZIZI","BOBO"],
   "A sunny bedroom with a wooden wardrobe and a soft rug.",
   "bouncy ska with horns and offbeat guitar",
   ["Open up, let's get dressed!", "On my head, a hat!", "On my toes, socks!", "On my feet, shoes, hooray!"],
   [S("Tiko opens the doors of a wooden wardrobe full of colourful clothes; Zizi and Bobo stand beside him.", "The doors swing open, a scarf flutters out, the friends cheer.", "GET DRESSED!",
      "Tiko opens a wardrobe full of clothes."),
    S("Tiko wears a little yellow sun hat.", "Tiko tips the hat and spins.", "HAT", "Tiko puts on a hat.", "#FFC107"),
    S("Bobo has striped socks on his hands instead of his feet.", "Bobo wiggles the socks on his hands, Zizi laughs.", "SOCKS", "Bobo wears socks on his hands.", "#E53935"),
    S("Zizi shows off bright red shoes.", "Zizi taps her shoes and dances.", "SHOES", "Zizi shows off red shoes.", "#1E88E5")],
   "clothes song,getting dressed,hat socks shoes,learn clothes,toddler routine")

ep("PS-19", "Drum, Bell, Piano! 🥁 Music Instruments Song", "musical instruments", ["TOOT","KAI","LULU"],
   "A little toy stage with a red curtain in a playroom.",
   "playful orchestral pop with drum, bell and piano",
   ["Ta-da, the music show!", "Boom boom, a drum!", "Ding ding, a bell!", "Plink plink, piano, hooray!"],
   [S("A small red curtain opens on a toy stage; Toot, Kai and Lulu bow.", "The curtain slides open, the friends take a bow.", "MUSIC SHOW!",
      "A curtain opens and the friends bow on a toy stage."),
    S("Kai plays a little red drum with sticks.", "Kai bangs the drum, Toot bobs along.", "DRUM", "Kai plays a drum.", "#E53935"),
    S("Lulu rings a shiny golden hand bell.", "Lulu rings the bell, sparkles fly.", "BELL", "Lulu rings a bell.", "#FFC107"),
    S("Toot plays a small toy piano with his trunk.", "Toot taps the keys, Kai and Lulu dance.", "PIANO", "Toot plays a toy piano.", "#43A047")],
   "music instruments song,drum bell piano,learn instruments,music for kids")

ep("PS-20", "Big or Small?! 🌻 Opposites Song for Kids", "opposites", ["TOOT","BOBO","ZIZI"],
   "A sunny park with a flower bed and a wide sky.",
   "bouncy polka with accordion and tuba",
   ["Splish splash, big or small?", "Big, big, big!", "Small, small, small!", "Up, up, up, hooray!"],
   [S("Toot holds a green watering can with his trunk over a flower bed; Bobo and Zizi watch.", "Toot waters the bed, little sparkles rise.", "BIG OR SMALL?",
      "Toot waters a flower bed."),
    S("A giant sunflower towers over Bobo.", "The sunflower grows taller, Bobo leans back amazed.", "BIG", "A giant sunflower grows over Bobo.", "#FFC107"),
    S("A tiny daisy at Zizi's feet; she kneels close.", "Zizi peeks at the tiny daisy and giggles.", "SMALL", "Zizi looks at a tiny daisy.", "#EC407A"),
    S("A red kite flies up high; all three look up.", "The kite soars up into the sky, the friends point up and cheer.", "UP", "A red kite flies up high.", "#E53935")],
   "opposites song,big and small,learn opposites,up,toddler learning")

ep("PS-21", "Zoom to Space! Moon, Planet, Rocket! 🚀", "space", ["TIKO","KAI","ZIZI"],
   "A backyard at night with a toy telescope, soft grass and a sky full of stars.",
   "dreamy synthwave with sparkly arpeggios",
   ["Five, four, three, two, one!", "Hello, hello, moon!", "Spin spin, a planet!", "Zoom zoom, rocket, hooray!"],
   [S("Kai looks through a toy telescope pointed at the night sky; Tiko and Zizi kneel beside him.", "Kai looks up from the telescope with an amazed face, Tiko and Zizi look up too.", "ZOOM TO SPACE!",
      "Kai looks through a telescope at the night sky."),
    S("A big smiling-bright full moon glows in the sky.", "The moon glows, the friends wave hello.", "MOON", "A bright moon glows and the friends wave.", "#5C6BC0"),
    S("A colourful ringed planet floats in the sky.", "The planet spins slowly, Zizi spins along.", "PLANET", "A ringed planet spins.", "#8E24AA"),
    S("A little red toy rocket flies up into the stars.", "The rocket zooms up with a sparkly trail, all cheer.", "ROCKET", "A rocket zooms into the stars.", "#E53935")],
   "space song,moon planet rocket,space for kids,learn space,countdown")

ep("PS-22", "The Sweet Cart! Pancakes, Cupcake, Ice Cream! 🍦", "sweets", ["ROSE","LULU","KAI"],
   "A sunny park path with a colourful little sweets cart and benches.",
   "1950s doo-wop with finger snaps",
   ["Ding ding, the sweet cart!", "Flip flip, pancakes!", "Yum yum, a cupcake!", "Lick lick, ice cream, hooray!"],
   [S("Grandma Rose pushes a colourful little sweets cart with a bell; Lulu and Kai wait, excited.", "Rose rings the bell, the kids jump with joy.", "SWEET TREATS!",
      "Grandma Rose brings a sweets cart and rings the bell."),
    S("A stack of fluffy pancakes on a plate; Lulu holds the plate.", "A pancake flips in the pan, Lulu claps.", "PANCAKES", "Fluffy pancakes on a plate.", "#FB8C00"),
    S("Kai holds a cupcake with pink frosting.", "Kai takes a bite and wiggles.", "CUPCAKE", "Kai bites a cupcake.", "#EC407A"),
    S("Kai has an ice cream cone; a dab of ice cream sits on his nose.", "Kai licks the ice cream, gets it on his nose, Lulu laughs.", "ICE CREAM", "Kai gets ice cream on his nose.", "#1E88E5")],
   "food song,sweets for kids,pancakes cupcake ice cream,yummy song")

ep("PS-23", "Who's Hiding? Kitten, Bunny, Hamster! 🐰 Pets Song", "pets", ["PIP","BOBO","LULU"],
   "A garden with a round green hedge and a little white gate.",
   "gentle bossa nova with soft guitar and shakers",
   ["Rustle rustle, who's hiding?", "Meow meow, a kitten!", "Hop hop, a bunny!", "Squeak squeak, a hamster, hooray!"],
   [S("Pip, Bobo and Lulu crouch by a rustling green hedge.", "The hedge rustles, the friends lean in curious.", "WHO'S HIDING?",
      "The friends watch a rustling hedge."),
    S("A fluffy grey kitten peeks out of the hedge.", "The kitten stretches and meows, Lulu strokes it.", "KITTEN", "A kitten peeks out and Lulu strokes it.", "#8D6E63"),
    S("A white bunny hops out onto the grass.", "The bunny hops, Bobo hops too.", "BUNNY", "A bunny hops and Bobo copies it.", "#EC407A"),
    S("A tiny golden hamster sits in Bobo's hands.", "The hamster nibbles a seed, Pip peeps happily.", "HAMSTER", "A hamster nibbles in Bobo's hands.", "#FB8C00")],
   "pets song,kitten bunny hamster,learn pets,animal song for toddlers")

ep("PS-24", "Count the Boats 7, 8, 9! ⛵ Numbers Song", "numbers 7 to 9", ["TOOT","ZIZI","KAI"],
   "A calm sunny pond in a park with reeds and a little wooden jetty.",
   "jolly sea shanty with accordion and claps",
   ["Toot toot, count the boats!", "Seven little boats!", "Eight little boats!", "Nine little boats, hooray!"],
   [S("Toot, Zizi and Kai sit on the wooden jetty by the pond; little toy sailboats float in.", "Toot blows gently, the boats glide closer.", "COUNT THE BOATS!",
      "Toy sailboats glide towards the friends on the jetty."),
    S("Seven small colourful toy sailboats float in a row.", "The seven boats bob, Zizi points at them.", "SEVEN", "Seven toy sailboats float.", "#E53935"),
    S("Eight small colourful toy sailboats float in a row.", "The eight boats bob, Kai counts.", "EIGHT", "Eight toy sailboats float.", "#1E88E5"),
    S("Nine small colourful toy sailboats float in a row.", "The nine boats bob, all three cheer.", "NINE", "Nine toy sailboats float and the friends cheer.", "#43A047")],
   "counting song,numbers 7 8 9,count boats,learn numbers,math for kids")

ep("PS-25", "Bath Time! Sponge, Bubbles, Towel! 🛁", "bath time", ["TOOT","BOBO","KAI"],
   "A bright bathroom with a big white tub full of foam, tiles and a plant; no mirror.",
   "bubbly bubblegum pop with whistles and pops",
   ["Splish splash, bath time!", "Squish squish, a sponge!", "Pop pop, bubbles!", "Snuggle up, towel, hooray!"],
   [S("Bobo and Kai sit in the foamy tub; Toot stands beside it.", "Toot showers them with water from his trunk, foam flies, they squeal.", "BATH TIME!",
      "Toot showers Bobo and Kai in a foamy tub."),
    S("Bobo squeezes a yellow sponge.", "Water squishes out of the sponge, Bobo laughs.", "SPONGE", "Bobo squeezes a sponge.", "#FFC107"),
    S("Shiny soap bubbles float around Kai.", "Kai pops the bubbles with his finger.", "BUBBLES", "Kai pops floating bubbles.", "#1E88E5"),
    S("Bobo and Kai wrapped in fluffy towels.", "They snuggle in the towels and giggle.", "TOWEL", "The kids snuggle in towels.", "#43A047")],
   "bath song,bath time for kids,sponge bubbles towel,toddler routine")

ep("PS-26", "Grandma's Wheelbarrow! Grapes, Strawberry, Watermelon! 🍉", "fruits", ["ROSE","ZIZI","BOBO"],
   "A sunny orchard with a berry patch and a wooden wheelbarrow.",
   "Latin salsa with congas and piano",
   ["Grandma's wheelbarrow, what's inside?", "Purple grapes!", "Red strawberry!", "Big watermelon, hooray!"],
   [S("Grandma Rose pushes a wheelbarrow covered with a cloth; Zizi and Bobo walk beside her.", "Rose pulls off the cloth, fruit shines, the kids gasp.", "WHAT'S INSIDE?",
      "Grandma Rose uncovers a wheelbarrow of fruit."),
    S("Zizi holds up a bunch of purple grapes.", "Zizi eats a grape and smiles.", "GRAPES", "Zizi holds purple grapes.", "#8E24AA"),
    S("Bobo holds a big red strawberry.", "Bobo bites the strawberry, juicy and happy.", "STRAWBERRY", "Bobo bites a strawberry.", "#E53935"),
    S("A huge green watermelon; Bobo tries to lift it.", "Bobo strains and wobbles, Rose and Zizi laugh.", "WATERMELON", "Bobo tries to lift a huge watermelon.", "#43A047")],
   "fruits song,grapes strawberry watermelon,learn fruits,healthy food for kids")

ep("PS-27", "Paint With Us! Orange, White, Black! 🎨 Colors Song", "colors orange white black", ["TIKO","LULU","ZIZI"],
   "A bright art studio with easels and paint pots.",
   "fun hip hop beat for kids with record scratches",
   ["Swish swish, paint with us!", "Orange, orange, like the sun!", "White, white, like a cloud!", "Black, black, like the night, hooray!"],
   [S("Tiko dips a big brush; paint splashes; Lulu and Zizi hold paintbrushes.", "Tiko swishes the brush, colourful splashes fly, the girls laugh.", "PAINT WITH US!",
      "Tiko swishes a paintbrush and colours splash."),
    S("Lulu paints a big orange sun on a canvas.", "Lulu adds sun rays, smiling.", "ORANGE", "Lulu paints an orange sun.", "#FB8C00"),
    S("Zizi paints a fluffy white cloud on blue paper.", "Zizi dabs the cloud, it puffs up.", "WHITE", "Zizi paints a white cloud.", "#78909C"),
    S("All three look at a painting of a black night sky with a crescent shape.", "They step back and admire it, cheering.", "BLACK", "The friends admire a black night painting.", "#212121")],
   "colors song,orange white black,painting for kids,learn colors,art")

ep("PS-28", "Who's in the Tree? Owl, Parrot, Toucan! 🦉 Birds Song", "birds", ["PIP","KAI","LULU"],
   "A wooden treehouse platform among leafy branches.",
   "playful baroque harpsichord minuet with flute",
   ["Tweet tweet, who's in the tree?", "Hoo hoo, an owl!", "Squawk squawk, a parrot!", "Big beak, a toucan, hooray!"],
   [S("Pip, Kai and Lulu sit on the treehouse platform looking at a hollow in the trunk.", "Feathers flutter from the hollow, the friends lean in.", "WHO'S IN THE TREE?",
      "Feathers flutter from a tree hollow."),
    S("A fluffy round owl blinks from the hollow.", "The owl blinks slowly and turns its head, Kai giggles.", "OWL", "An owl blinks from the hollow.", "#8D6E63"),
    S("A bright green and red parrot on a branch.", "The parrot flaps and bobs its head, Lulu dances.", "PARROT", "A parrot bobs on a branch.", "#43A047"),
    S("A toucan with a big orange beak sits by Pip.", "The toucan nods, Pip peeps happily.", "TOUCAN", "A toucan nods beside Pip.", "#FB8C00")],
   "birds song,owl parrot toucan,learn birds,animal song for kids")

ep("PS-29", "Good Morning! Wake Up, Brush, Wash! 🪥 Routine Song", "morning routine", ["TOOT","BOBO","ZIZI"],
   "A sunny bedroom at sunrise with a small bathroom sink next door; no mirror.",
   "upbeat Motown soul with tambourine",
   ["Ring ring, good morning!", "Stretch and yawn, wake up!", "Brush brush, brush your teeth!", "Splash splash, wash your face, hooray!"],
   [S("A round alarm clock without numbers jiggles by the bed; Bobo and Zizi peek from blankets; Toot stands by.", "The clock jiggles, sunlight streams in, the kids peek out.", "GOOD MORNING!",
      "An alarm clock jiggles and the kids wake up."),
    S("Bobo stretches and yawns in bed.", "Bobo stretches his arms wide with a big yawn.", "WAKE UP", "Bobo stretches and yawns.", "#FFC107"),
    S("Zizi brushes her teeth at the sink with a foam mustache.", "Zizi brushes, foam grows into a mustache, she laughs.", "BRUSH", "Zizi brushes her teeth with a foam mustache.", "#1E88E5"),
    S("Toot splashes water on Bobo's face from his trunk at the sink.", "Water splashes, Bobo blinks and laughs.", "WASH", "Toot splashes water and Bobo laughs.", "#43A047")],
   "morning routine song,wake up brush wash,good morning song,toddler routine")

ep("PS-30", "Autumn Wind! Leaf, Acorn, Mushroom! 🍂 Nature Song", "nature", ["TOOT","LULU","KAI"],
   "A golden autumn park with orange trees and leaves on the ground.",
   "Celtic folk with tin whistle and fiddle",
   ["Whoosh whoosh, autumn wind!", "Float float, a leaf!", "Tap tap, an acorn!", "Peekaboo, a mushroom, hooray!"],
   [S("A gust of wind swirls golden leaves around Toot, Lulu and Kai.", "Leaves swirl, Toot's ears flap, the kids spin.", "AUTUMN WIND!",
      "A gust of wind swirls leaves around the friends."),
    S("A big orange leaf floats down to Lulu's hands.", "The leaf drifts down, Lulu catches it.", "LEAF", "Lulu catches a falling leaf.", "#FB8C00"),
    S("An acorn taps Kai's head.", "The acorn bounces off, Kai rubs his head and grins.", "ACORN", "An acorn taps Kai's head.", "#8D6E63"),
    S("A cute red mushroom with white spots under a tree.", "All three kneel and peek at it, then cheer.", "MUSHROOM", "The friends find a red mushroom.", "#E53935")],
   "nature song,autumn for kids,leaf acorn mushroom,fall song,learn nature")

ep("PS-32", "Crack! Baby Dino! 🦕 Dinosaur Song for Kids", "dinosaurs", ["TOOT","KAI","BOBO"],
   "A sunny prehistoric-looking garden with ferns and smooth rocks.",
   "big-band brass stomp with tuba and drums",
   ["Crack crack, what's in the egg?", "Stomp stomp, a baby dino!", "Long long neck!", "Roar roar, hooray!"],
   [S("A big speckled egg sits in ferns; Toot, Kai and Bobo crouch around it.", "The egg wobbles and cracks, the friends gasp.", "WHAT'S IN THE EGG?",
      "A big egg wobbles and cracks."),
    S("A cute green baby dinosaur pops out of the shell.", "The baby dino stomps its tiny feet, Kai laughs.", "DINO", "A baby dinosaur hatches and stomps.", "#43A047"),
    S("A gentle long-neck dinosaur peeks over the ferns.", "It lowers its long neck, Bobo pats its nose.", "LONG NECK", "A long-neck dinosaur lowers its head to Bobo.", "#1E88E5"),
    S("All friends and the baby dino roar playfully.", "They all give a tiny roar and laugh.", "ROAR!", "Everyone roars playfully.", "#E53935")],
   "dinosaur song,dinos for kids,baby dinosaur,roar,learn dinosaurs")

ep("PS-33", "Snow Day! Snowman, Sled, Mittens! ⛄ Winter Song", "winter", ["TIKO","ZIZI","KAI"],
   "A snowy garden with pine trees and soft white snow.",
   "cosy winter pop with sleigh bells and piano",
   ["Brrr brrr, it's a snow day!", "Roll roll, a snowman!", "Whee, a sled!", "Warm warm, mittens, hooray!"],
   [S("Tiko, Zizi and Kai stand in fresh snow; snowflakes fall.", "They catch snowflakes and Tiko flops into the snow.", "SNOW DAY!",
      "The friends play in falling snow."),
    S("A round snowman with a carrot nose and scarf.", "The friends pat the snowman, Zizi gives it a hat.", "SNOWMAN", "The friends finish a snowman.", "#1E88E5"),
    S("Kai sits on a red sled at the top of a gentle slope.", "Kai slides slowly down, cheering.", "SLED", "Kai slides on a red sled.", "#E53935"),
    S("All three show cosy knitted mittens.", "They clap their mittens together and laugh.", "MITTENS", "The friends show their mittens.", "#8E24AA")],
   "winter song,snow day,snowman sled mittens,learn winter,kids song")

ep("PS-31", "Party Time! Confetti, Cake, Party Hats! 🎉 Day 30", "party", ["TOOT","PIP","TIKO","LULU","BOBO"],
   "A garden party with bunting, lanterns and a long table.",
   "happy dance party pop with claps and horns",
   ["Toot toot, party time!", "Whoosh, confetti!", "Yum yum, a big cake!", "Party hats on, hooray!"],
   [S("Toot, Pip, Tiko, Lulu and Bobo stand together at a garden party.", "Toot trumpets with his trunk, everyone jumps with joy.", "PARTY TIME!",
      "Toot trumpets and the friends cheer at a party."),
    S("Colourful confetti rains down on everyone.", "Confetti swirls, they twirl and laugh.", "CONFETTI", "Confetti rains on the friends.", "#EC407A"),
    S("A big layered cake with candles on the table.", "The candles flicker, Lulu and Bobo blow.", "CAKE", "The kids blow out cake candles.", "#FB8C00"),
    S("All five wear pointy party hats and dance.", "They dance in a little circle wearing party hats.", "PARTY HATS", "Everyone dances in party hats.", "#8E24AA")],
   "party song,celebration,confetti cake party hats,kids party song")

assert len(E) == 30, len(E)
words = set()
start = dt.date(2026, 10, 26)
out = []
for i, e in enumerate(E):
    for s in e["shots"][1:]:
        assert s["word"] not in words, s["word"]
        words.add(s["word"])
    names = [ {"TOOT":"Toot the baby elephant","PIP":"Pip the chick","TIKO":"Tiko the tiger","ROSE":"Grandma Rose"}.get(c, c.title()) for c in e["cast"] ]
    who = ", ".join(names[:-1]) + " and " + names[-1]
    desc = (f"Sing along with {who} and learn {e['topic']} in English! "
            + " ".join(f"{s['word']}!" for s in e["shots"][1:]) +
            f"\n\nA brand-new learning song for toddlers and preschool kids (ages 2–5). New song every day!\n\n🎵 Lyrics:\n" +
            "\n".join(e["lines"]) +
            "\n\nSubscribe to WIZZLEBURY for a new kids song every day! 🐘\n\n#shorts #kidssongs #toddlerlearning #preschool #learnenglish #nurseryrhymes #kidsvideos")
    tags = e["tags"] + ",kids songs,nursery rhymes,toddler learning,preschool learning,learn english for kids,kids cartoon,toot the elephant,wizzlebury,shorts"
    day = start + dt.timedelta(days=i)
    produce = dt.datetime(day.year, day.month, day.day, 7, 0, tzinfo=dt.timezone.utc)   # 10:00 TR
    publish = dt.datetime(day.year, day.month, day.day, 20, 0, tzinfo=dt.timezone.utc)  # 23:00 TR
    spec = {"kind": "preschool", "cast": e["cast"], "place": e["place"], "music": e["music"], "lines": e["lines"], "shots": e["shots"]}
    out.append(dict(code=e["code"], title=e["title"] + " #shorts", description=desc, tags=tags, spec=spec,
                    produce_at=produce.isoformat(), publish_at=publish.isoformat()))
json.dump(out, open("plans/preschool_30.json", "w"), ensure_ascii=False, indent=1)
print(len(out), out[0]["produce_at"], out[-1]["publish_at"])
