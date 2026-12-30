# Bizi geridə qoyan nədir? (31 dekabr 2026 gecə analizi)
Baxılan: son ayın 1.542 "what if" kanalı (təxminən 21.000 film), Studio-da öz rəqəmlərimiz (WhatIfVille + IFJitsu), 46 filmin ilk 2 dəqiqəsi.
İşləyənlər: mən, Codex-lər, əlavə Claude. Əsas iddiaları ayrıca bir Codex və əlavə Claude təkzib etməyə çalışdı; aşağıda yalnız ondan sonra qalanlar var.

## Real səbəblər (sübutun gücünə görə)
1. **Bir filmin tutma ehtimalı kiçikdir (güclü sübut).** Hələ hiti olmayan kanalda bir filmin 10 min baxışı keçmə ehtimalı təxminən 3 %-dir.
   21 filmdən heç birinin keçməməsi sırf şansla da 53 % halda olur. Eyni mövzunu çəkən kiçik kanalların 53 %-ni keçirik: ortadayıq, nə pis, nə fərqli.
2. **Mövzularımızın çoxu zəif qrupdandır (orta-güclü).** Əksəri "bir güc + rəqəm"dir. Belə mövzu kiçik kanalda 10 minə ~4 % çatır, crush/qız mövzusu ~15 %
   (eyni kanalın içində 1,5 dəfə çox baxış). "Hər gün/hər dəfə" və sonsuz IQ zəifdir.
3. **Filmi mövzunun isti vaxtına salmırıq (orta).** Baxışımızın 77–95 %-i başqa videoların yanındakı tövsiyədən gəlir. O an isti olan mövzu kanalın öz
   səviyyəsindən 1,57 dəfə çox baxış alır [1,33–1,86]. 21 filmdən cəmi 3-ü belə idi: 3.700, 472, 122 baxış (qalanların ortası 182).
   `hidden` IFNation-un iki hiti ilə eyni günlərdə çıxmışdı, ən çox tamaşaçını da onlar göndərib. Sürətin özünün təsiri hələ sübut olunmayıb.
4. **Keyfiyyəti AI zövqü ilə ölçürük (orta).** Hakimlər mətnlərimizə 8,3, real hitlərə 6,8 verir, amma hitlə zəif filmi ayıra bilmir.
   Ən yüksək bal alan `nolook` tamaşaçını ən pis saxlayıb (0:30-da 47 %). `hidden` çıxılsa, son 8 filmdə CTR 5,6-dan 4,9 %-ə düşüb, baxılma dəyişməyib (128 → 132 saniyə): düzəlişlərimiz rəqəmi qaldırmayıb (az film, dəqiq deyil).
5. **Tamaşaçı tez gedir (rəqəm dəqiq, müqayisə zəif).** Filmin 16–31 %-nə baxılır. Kiçik kanal üçün tapdığım bir müqayisə: orta 28 %.
   Açılışlarımız çox atılır: "çaşdırır" qeydi bizdə 45 %, hitlərdə 22 %, zəiflərdə 6 %.
6. **Filmlərimiz qısadır (zəif).** Bizdə 9,3 dəq, kiçik kanalların 10 min+ filmlərində 13,4, 300 min+ filmlərdə 14,2. 12–20 dəq bir az yaxşı görünür.

## Səbəb OLMAYANLAR
- Rəsm keyfiyyəti: 4 kor hakim hitlə zəifi şəkildən ayıra bilmədi, bizimki hitlərlə eyni səviyyədədir.
- Thumbnail: bizimki real hitlərin yanında 77 % seçildi (AI hakimlər bizim üsluba meyilli ola bilər). Tam bağlanmış sual deyil, amma əsas səbəbə oxşamır.
- Kəsilmə, danışıq sürəti, səs gücü: hitlərlə təxminən eynidir. YouTube-un kanalı cəzalandırdığına dair işarə yoxdur.
- Az film: gündəlik film sayı ilə uğur arasında əlaqə yoxdur (0,01).

## IFJitsu
32,7 min abunə ölüdür: `believe` ilk 3 saat 44 dəqiqədə 28 dəfə göstərildi, 0 klik. Abunə sayı burada üstünlük vermir.

## Nə edək
1. Mövzunu radar və real rəqəmlə seçək (`tools/wave_radar.py`, `tools/title_score.py`). Yarısı isti mövzu, yarısı öz hekayəmiz; 10 filmdən sonra müqayisə.
2. Mövzuda ikinci insan və hiss olsun. 3. Açılış: bir yer, bir insan, bir problem; ilk 30 saniyədə "5 həftə əvvəl" yox. 4. 12–15 dəqiqə.
5. AI yalnız səhv axtarsın, film seçməsin.
Başlıq namizədləri (söz modeli / eyni adlı film): Scariest Girl Became Your Bodyguard 99/0 · Snowed In With the Meanest Girl 98/0 · Babysit Your Bully's
Little Sister 96/0 · Mafia Boss Became Your Babysitter 95/0 · Born in a City That Banned Children 95/0 · World's Scariest Villain Adopted You 86/0 ·
Your Whole School Was Secretly Protecting You 67/0. Söz modeli bizim filmlərdə zəif işləyib (0,16), yalnız ən pisləri atmaq üçündür.
Gözləyənlər: lunchchef 89 · wrongkid 64 · gullrock 29 · weakest 18 · lend 5 · believe 2 · tensec 0.

## Dürüst proqnoz
Növbəti 40 filmdə ən azı bir 10 min+ film ehtimalı təxminən 30–65 %. Yoxlama bunu dəqiq hesablamağın mümkün olmadığını deyir.
## Çatmayan alət
YouTube Analytics API: filmin tutma əyrisini oxşar uzunluqlu bütün YouTube videoları ilə müqayisə edir. Pulsuzdur, amma quraşdırma sahibin hesabı ilə olur. Təcili deyil.
