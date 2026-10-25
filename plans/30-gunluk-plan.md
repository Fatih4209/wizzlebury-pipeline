# Toot and Friends — 30 günlük plan (otomatik)

Son güncelleme: 25 Ekim 2026. Hazırlayan: Claude. Durum: 30 bölüm `auto_shorts` tablosunda planlı; sistem her gün birini kendisi üretip yayınlıyor.

## Kurallar (Fatih, 25 Ekim)
- Her gün 1 video. Üretim 10:00 TR, yayın **23:00 TR** (ABD öğleden sonra + İngiltere akşamı; kitle İngilizce).
- Her bölüme **yeni bir şarkı** üretilir (Lyria) ve her bölümün müzik tarzı farklıdır.
- **Sürpriz kutu yok.** Her bölümün açılışı farklı (baloncuk, tünel, el arabası, dolap, yumurta, teleskop…).
- Kelimeler 30 bölüm boyunca tekrar etmez. Önceki videolardaki apple, banana, orange, red, blue, yellow balloon, cow, duck, dog kullanılmaz.
- Hazır olunca Telegram'a izleme + iptal linki gelir. İptal edilmezse yayınlanır (Fatih otomatik yayını istedi; 'tamam olmadan yayın yok' kuralı bu seri için kalktı).
- Gemini kontrolü düşükse video yayınlanmaz, o gün atlanır.

## Nasıl çalışır
- `kind: preschool` (migration 030/031). Kareler W, F2–F4 → şarkı S.mp3 → klipler C1–C4 → Gemini şarkıyı dinleyip dizelerin saniyelerini verir → kesmeler, kelime kutuları ve SUBSCRIBE şarkıya oturur → Shotstack → Gemini kontrol → READY → 23:00 yayın.
- Plan dosyası: repo `plans/preschool_30.py`.

## Takvim

| Gün | Tarih | Kod | Başlık | Kadro | Müzik |
|---|---|---|---|---|---|
| 1 | 26.10 | PS-04 | Count the Stars 1, 2, 3! ⭐ Numbers Song for Kids | Toot, Kai, Zizi | soft twinkly lullaby-pop with music box, glockenspiel and gentle claps |
| 2 | 27.10 | PS-05 | Grandma's Garden: Pull Up the Veggies! 🥕 Vegetables Song | Rose, Lulu, Bobo | country hoedown with banjo, fiddle and foot stomps |
| 3 | 28.10 | PS-06 | Bubble Shapes! Circle, Square, Triangle 🔵 Shapes Song | Toot, Bobo, Kai | electro-pop kids song with synth bleeps and handclaps |
| 4 | 29.10 | PS-07 | Beep Beep! Car, Bus, Train! 🚗 Vehicles Song for Kids | Tiko, Kai, Lulu | rock and roll kids song with electric guitar, drums and honk sounds |
| 5 | 30.10 | PS-08 | Sunny, Rainy, Snowy! ☀️ Weather Song for Kids | Toot, Zizi, Bobo | calypso with steel drums and shakers |
| 6 | 31.10 | PS-09 | Shake Your Head, Clap Your Hands! 🙌 Body Dance Song | Toot, Lulu, Kai | funky disco with slap bass and handclaps |
| 7 | 01.11 | PS-10 | Who's in the Sea? Fish, Crab, Whale! 🐠 Sea Animals Song | Pip, Zizi, Kai | surf rock beach song with ukulele and twangy guitar |
| 8 | 02.11 | PS-11 | Toy Wagon! Ball, Teddy, Blocks! 🧸 Toys Song for Kids | Tiko, Bobo, Lulu | toy marching band with snare drum, glockenspiel and tuba |
| 9 | 03.11 | PS-12 | Make a Rainbow! Green, Pink, Purple! 🌈 Colors Song | Toot, Zizi, Bobo | laid-back reggae with offbeat guitar and organ |
| 10 | 04.11 | PS-13 | Roar! Lion, Monkey, Zebra! 🦁 Jungle Animals Song | Tiko, Kai, Lulu | jungle groove with bongos and marimba |
| 11 | 05.11 | PS-14 | Count the Cookies 4, 5, 6! 🍪 Numbers Song | Toot, Bobo, Zizi | jazzy swing with walking bass, brushes and a muted trumpet |
| 12 | 06.11 | PS-15 | Good Morning, Breakfast! Milk, Toast, Egg! 🥛 | Rose, Kai, Zizi | sunny acoustic folk with whistling and guitar |
| 13 | 07.11 | PS-16 | Peekaboo! Happy, Sad, Surprised! 😀 Feelings Song | Toot, Lulu, Bobo | gentle piano pop that turns bouncy and upbeat |
| 14 | 08.11 | PS-17 | Bee, Butterfly, Ladybug! 🐝 Garden Bugs Song | Pip, Lulu, Kai | playful pizzicato strings with a kazoo |
| 15 | 09.11 | PS-18 | Get Dressed! Hat, Socks, Shoes! 👟 Clothes Song | Tiko, Zizi, Bobo | bouncy ska with horns and offbeat guitar |
| 16 | 10.11 | PS-19 | Drum, Bell, Piano! 🥁 Music Instruments Song | Toot, Kai, Lulu | playful orchestral pop with drum, bell and piano |
| 17 | 11.11 | PS-20 | Big or Small?! 🌻 Opposites Song for Kids | Toot, Bobo, Zizi | bouncy polka with accordion and tuba |
| 18 | 12.11 | PS-21 | Zoom to Space! Moon, Planet, Rocket! 🚀 | Tiko, Kai, Zizi | dreamy synthwave with sparkly arpeggios |
| 19 | 13.11 | PS-22 | The Sweet Cart! Pancakes, Cupcake, Ice Cream! 🍦 | Rose, Lulu, Kai | 1950s doo-wop with finger snaps |
| 20 | 14.11 | PS-23 | Who's Hiding? Kitten, Bunny, Hamster! 🐰 Pets Song | Pip, Bobo, Lulu | gentle bossa nova with soft guitar and shakers |
| 21 | 15.11 | PS-24 | Count the Boats 7, 8, 9! ⛵ Numbers Song | Toot, Zizi, Kai | jolly sea shanty with accordion and claps |
| 22 | 16.11 | PS-25 | Bath Time! Sponge, Bubbles, Towel! 🛁 | Toot, Bobo, Kai | bubbly bubblegum pop with whistles and pops |
| 23 | 17.11 | PS-26 | Grandma's Wheelbarrow! Grapes, Strawberry, Watermelon! 🍉 | Rose, Zizi, Bobo | Latin salsa with congas and piano |
| 24 | 18.11 | PS-27 | Paint With Us! Orange, White, Black! 🎨 Colors Song | Tiko, Lulu, Zizi | fun hip hop beat for kids with record scratches |
| 25 | 19.11 | PS-28 | Who's in the Tree? Owl, Parrot, Toucan! 🦉 Birds Song | Pip, Kai, Lulu | playful baroque harpsichord minuet with flute |
| 26 | 20.11 | PS-29 | Good Morning! Wake Up, Brush, Wash! 🪥 Routine Song | Toot, Bobo, Zizi | upbeat Motown soul with tambourine |
| 27 | 21.11 | PS-30 | Autumn Wind! Leaf, Acorn, Mushroom! 🍂 Nature Song | Toot, Lulu, Kai | Celtic folk with tin whistle and fiddle |
| 28 | 22.11 | PS-32 | Crack! Baby Dino! 🦕 Dinosaur Song for Kids | Toot, Kai, Bobo | big-band brass stomp with tuba and drums |
| 29 | 23.11 | PS-33 | Snow Day! Snowman, Sled, Mittens! ⛄ Winter Song | Tiko, Zizi, Kai | cosy winter pop with sleigh bells and piano |
| 30 | 24.11 | PS-31 | Party Time! Confetti, Cake, Party Hats! 🎉 Day 30 | Toot, Pip, Tiko, Lulu, Bobo | happy dance party pop with claps and horns |

Not: 1. gün PS-04 ilk denemede düştü (şarkı yavaştı, 3. çekimde fazla yıldız). Şarkı zamanlaması eklendi; yeniden çekim PS-04B.
