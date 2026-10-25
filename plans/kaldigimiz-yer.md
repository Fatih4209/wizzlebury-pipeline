# Kaldığımız yer — her sohbetin başında ÖNCE bunu oku

Ayrıntılar: **`claude/30-gunluk-senaryo-toot.md`** (güncel takvim), `claude/otomatik-short-sistemi.md`, `claude/yazar-odasi.md`.

**Son güncelleme: 25 Ekim 2026, 21:20 (TR)**

## 25 Ekim akşam — GÜNLÜK OTOMATİK YAYIN KURULDU
- Fatih: her gün otomatik paylaşım, YouTube'un yoğun saatinde. Her bölümde farklı şarkı; sürpriz kutu, banana gibi şeyler tekrar etmesin.
- **Günde 3 video** (Fatih: "en başından günde 3 dedim"). ~90 bölüm `auto_shorts` tablosunda (PS-04B…PS-33 ve PS-40…PS-100; bölüm listesi repo `plans/preschool_30.py` + `plans/preschool_60.py`). Yayın saatleri TR 16:00, 23:00, 03:00; üretim sabah 10:00–11:00. İlk yayınlar 25.10 akşamı: 22:00 PS-04B, 23:30 PS-40, 00:30 PS-41. Takvim ~23 Kasım'a kadar dolu. `daily_limit`=5.
- Fatih: "para önemli değil, sistem ilerlesin"; bakiye bitince kendisi yükler.
- Yeni `kind: preschool` (repo migrations 030, 031): kareler W/F2–F4 → her bölüme yeni Lyria şarkısı (S.mp3, her bölümde farklı müzik tarzı) → 4 klip → Gemini şarkıyı dinleyip dizelerin saniyelerini verir → kesme/kelime/SUBSCRIBE şarkıya oturur (video ≈ 20–25 sn) → Shotstack → Gemini kontrol → READY + Telegram'a izle/iptal linki → 23:00'te yayın.
- "Tamam olmadan yayın yok" kuralı bu seri için kalktı (Fatih otomatik istedi); Telegram iptal linki duruyor. Kontrol düşerse o gün yayın yok.
- Eski kadronun tüm PLANNED/READY satırları iptal edildi (19 adet). Yazar odası otomatiği kapatıldı (`writer_auto=false`).
- 23 Ekim'de Colors ve Animals videoları YouTube'a herkese açık yüklenmiş (DB kaydı). Fatih "hiç paylaşmadık" dedi; kanalda kontrol etmesi istendi.
- Google faturası çalışıyor (25.10'da klipler üretildi). Tahmini maliyet ≈ 3–5 $/video; 30 gün ≈ 100–150 $. 2.000 TL yaklaşık 2 hafta yeter.
- İlk denemede öğrenilen: Lyria 128 BPM'e uymuyor, dizeler ~5,5 sn arayla geliyor → zamanlama adımı eklendi. Shotstack 'zoom' geçişi ilk karede dev bulanık yazı yapıyor → 'fade'. Gece gökyüzü sahnesinde sayma bölümünde fazla yıldız çiziliyor → istemde "başka yıldız yok".
- Dosya kopyalama Make senaryosu (7932186) kapalı; kopyalama için `webhook_qc` kullanılabilir (indirip yükler).

## 23 Ekim — YÖN DEĞİŞTİ: okul öncesi (anasınıfı) öğretici kısalar
- Fatih'in kararı: liseli/ilkokul tarzı bitti. Hedef 3–5 yaş. Tam çizgi film çocuk karakterleri, öğretici (İngilizce kelime), ilk saniyede kanca, müzikli. Basit ve ucuz, çok üretim.
- **Kadro (onaylı)**, kilitli referanslar `public-refs/preschool/chars/*_REF_V1.jpg` (ROSE → GRANNY_REF_V1.jpg):
  - Çocuklar: LULU (topuzlu, mercan tulum), BOBO (çilli, turuncu perçem, mavi tişört), KAI (esmer, turuncu gözlük, sarı kapüşon), ZIZI (küt saç, mor çiçek toka, lila puantiyeli elbise)
  - Hayvanlar: TOOT (nane yeşili bebek fil, sarı papyon — kanalın yüzü), PIP (sarı civciv, kırmızı bere), TIKO (bebek kaplan, mavi atkı)
  - Yetişkin: Büyükanne ROSE
- Elle yapılan bölümler: ep01 Fruits (yayınlanmadı), ep02 Colors ve ep03 Animals (23.10 YouTube'a yüklendi).
- Önizleme Telegram'a: Make aracı **8143544** "M417 Telegram önizleme".

## KURALLAR (Fatih)
- Fatih teknik değil, **Türkçe, kısa**. Maliyeti harcamadan önce söyle. Anahtar/şifre sohbete yazılmaz.
- Toot serisi otomatik yayınlanır (25 Ekim kararı); Telegram'daki iptal linkiyle durdurulabilir. Diğer her şey için Fatih'in "tamam"ı gerekir.
- Her bölümde farklı şarkı ve farklı açılış; sürpriz kutu ve önceki kelimeler tekrar etmez.
- Gemini kontrolü tutarsız olabilir; son söz Fatih'te.
- Telifli karakter/şarkı yok; her şey bize ait.

## Sınırlar ve maliyet
- Google video: günde 20 istek (Tier 1), ~03:00–10:00 TR arası sıfırlanır. 8 sn klip ≈ 0,15 $/sn 1080p.
- Shotstack ≈ 1 kredi/dk. Supabase dosya sınırı ≈ 50 MB. Shotstack linkleri ~24 saatte silinir; bitmiş video depoya kopyalanır.
- YouTube Make yüklemesi günde ~3'ten sonra 403 verebilir.

## Dersler
- Çok referans + küçük yüz = karakter kayması. İstemlerde "girl", "sassy", "smirk" kelimelerinden kaçın.
