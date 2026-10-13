-- =====================================================================
-- M417 / WIZZLEBURY  -  021 locked characters (approved by the owner)
--
-- 13 October, 22:38: after EP01 failed (high-school look, characters
-- changing face and clothes) the owner chose a new look from test pictures:
-- 7-year-old children, a bright primary-school classroom, warm golden
-- light, uniform boys sky-blue / girls pink sweater vest over a white polo,
-- every child with his own backpack colour. He approved one locked picture
-- per character, and a new character, Zara (Mia's best friend).
-- Every later scene is drawn only from these pictures.
-- =====================================================================
create table if not exists public.character_lock (
    code text primary key,
    name text not null,
    ref_file text not null,
    look text not null,
    approved_at timestamptz
);
alter table public.character_lock enable row level security;

insert into public.character_lock (code, name, ref_file, look, approved_at) values
('FATIH', 'Fatih', 'auto/lock/FATIH_LOCK_V1.jpg', 'a 7-year-old boy with tousled brown hair, white polo shirt, sky-blue knitted sweater vest, grey trousers, red backpack', now()),
('MIA', 'Mia', 'auto/lock/MIA_LOCK_V1.jpg', 'a 7-year-old girl with long wavy light-brown hair and a lilac hair clip, white polo shirt, pink knitted sweater vest, grey pleated skirt, purple backpack', now()),
('TOMBIK', 'Tombik', 'auto/lock/TOMBIK_LOCK_V1.jpg', 'a chubby 7-year-old boy with curly ginger hair, white polo shirt, sky-blue knitted sweater vest, grey trousers, yellow backpack', now()),
('OMER', 'Omer', 'auto/lock/OMER_LOCK_V1.jpg', 'a 7-year-old boy with short black twists and dark skin, white polo shirt, sky-blue knitted sweater vest, grey trousers, white sneakers with orange laces, orange backpack', now()),
('BRUCE', 'Bruce', 'auto/lock/BRUCE_LOCK_V3.jpg', 'a 7-year-old boy with straight black hair, white polo shirt, sky-blue knitted sweater vest, grey trousers, teal backpack', now()),
('ZARA', 'Zara', 'auto/lock/ZARA_LOCK_V1.jpg', 'a 7-year-old girl, Mia''s best friend, big dark-brown curly hair with a yellow headband, light-brown skin, freckles, white polo shirt, pink knitted sweater vest, grey pleated skirt, mint-green backpack', now()),
('TEACHER', 'Miss Lily', 'auto/lock/TEACHER_LOCK_V2.jpg', 'a young woman teacher with brown hair in a ponytail, round glasses, mustard-yellow cardigan over a white blouse, dark blue trousers', now())
on conflict (code) do update set ref_file = excluded.ref_file, look = excluded.look, approved_at = excluded.approved_at;

insert into public.auto_shorts_settings (key, value, description) values
('look_style', 'premium 3D animated family film for young children, soft rounded Pixar style like Inside Out and Luca, warm golden morning sunlight, rich saturated colours, cosy bright primary-school classroom for 7-year-olds with small light-wood desks for two, little colourful plastic chairs, children''s drawings, colourful paper stars, a reading corner with cushions, plants, a globe, nothing written anywhere', 'Approved look (owner, 13 Oct 22:29)')
on conflict (key) do update set value = excluded.value, description = excluded.description;
