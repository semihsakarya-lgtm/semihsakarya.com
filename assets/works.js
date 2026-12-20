/*
  İŞ LİSTESİ — siteyi güncellemek için yalnızca bu dosyayı düzenle.
  Sıra = sitedeki sıra (en yeni en üstte).

  - title    : Eserin adı (orijinal)
  - en_title : Uluslararası adı (İngilizce sayfada ikinci satırda görünür; yoksa "")
  - year     : Başlangıç yılı; year_end: bitiş yılı (dizi için, yoksa sil)
  - season   : Sezon (ör. 3) ya da aralık (ör. "1–7")
  - ongoing  : true -> "Devam ediyor" bandı, yıl "2021–günümüz" yazılır
  - new      : true -> "Yeni" bandı
  - type     : { en: "TV Series", tr: "Dizi" } ya da { en: "Feature Film", tr: "Sinema Filmi" }
  - platform : Kanal / platform (Netflix, HBO Max, ATV ...)
  - director : Yönetmen (boş bırakılabilir: "")
  - poster   : "posters/dosya-adi.jpg" (2:3 dikey, 600x900) Türkçe afiş; TR sayfası bunu kullanır
  - poster_en: "posters/en/dosya-adi.jpg" İngilizce afiş; EN sayfası bunu kullanır (yoksa poster)
  - trailer  : YouTube veya Vimeo linki
  - embed    : false yaz -> kanal gömmeye izin vermiyorsa; tıklanınca YouTube yeni sekmede açılır
*/
window.WORKS = [
  {"title": "Pera: Gör Beni", "en_title": "", "year": 2027, "new": true, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Disney+", "director": "Bahadır Karataş", "poster": "posters/pera-gor-beni.jpg", "trailer": "https://www.youtube.com/watch?v=08uH2C7mg-Q"},
  {"title": "Teşkilat", "en_title": "The Shadow Team", "year": 2021, "ongoing": true, "season": "1–7", "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "TRT 1", "director": "", "poster": "posters/teskilat.jpg", "trailer": "https://www.youtube.com/watch?v=o8vlwnaNzTg", "embed": false},
  {"title": "Gassal", "en_title": "The Late Offices", "year": 2026, "season": 3, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "tabii", "director": "", "poster": "posters/gassal-s3.jpg", "trailer": "https://www.youtube.com/watch?v=Ck3wfgQnxGo", "embed": false},
  {"title": "Siyah Kalp", "en_title": "", "year": 2024, "year_end": 2025, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Show TV", "director": "Uluç Bayraktar", "poster": "posters/siyah-kalp.jpg", "poster_en": "posters/en/siyah-kalp.jpg", "trailer": "https://www.youtube.com/watch?v=943FLCZBEl8"},
  {"title": "Düğüm", "en_title": "Dilemma", "year": 2024, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Prime Video", "director": "Can Ulkay", "poster": "posters/dugum.jpg", "trailer": "https://www.youtube.com/watch?v=-CwdpkvS_JM"},
  {"title": "Bambaşka Biri", "en_title": "Another Love", "year": 2023, "year_end": 2024, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "FOX", "director": "Neslihan Yeşilyurt", "poster": "posters/bambaska-biri.jpg", "poster_en": "posters/en/bambaska-biri.jpg", "trailer": "https://www.youtube.com/watch?v=xnf0qRMFjGI"},
  {"title": "Ateş Kuşları", "en_title": "Street Birds", "year": 2023, "year_end": 2024, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "ATV", "director": "", "poster": "posters/ates-kuslari.jpg", "trailer": "https://www.youtube.com/watch?v=jnwQS8MGTow", "embed": false},
  {"title": "Kuş Uçuşu", "en_title": "As the Crow Flies", "year": 2023, "season": 2, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Netflix", "director": "Koray Kerimoğlu", "poster": "posters/kus-ucusu-s2.jpg", "poster_en": "posters/en/kus-ucusu-s2.jpg", "trailer": "https://www.youtube.com/watch?v=-ituCNFzYUA"},
  {"title": "Çekiç ve Gül: Bir Behzat Ç. Hikâyesi", "en_title": "The Hammer and the Rose: A Behzat Ç. Story", "year": 2023, "season": 2, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "BluTV", "director": "", "poster": "posters/cekic-ve-gul-s2.jpg", "poster_en": "posters/en/cekic-ve-gul-s2.jpg", "trailer": "https://www.youtube.com/watch?v=DKbbjuei4ME"},
  {"title": "Dünyayla Benim Aramda", "en_title": "Between the World and Us", "year": 2022, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Disney+", "director": "Hülya Gezer", "poster": "posters/dunyayla-benim-aramda.jpg", "poster_en": "posters/en/dunyayla-benim-aramda.jpg", "trailer": "https://www.youtube.com/watch?v=ofnwWH8Buq0"},
  {"title": "Destan", "en_title": "", "year": 2021, "year_end": 2022, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "ATV", "director": "", "poster": "posters/destan.jpg", "poster_en": "posters/en/destan.jpg", "trailer": "https://www.youtube.com/watch?v=UKVHO6IFxBM", "embed": false},
  {"title": "Yeşilçam", "en_title": "Yeşilçam", "year": 2021, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "BluTV", "director": "Çağan Irmak", "poster": "posters/yesilcam.jpg", "trailer": "https://www.youtube.com/watch?v=AEvZ7QKS4nQ", "embed": false},
  {"title": "Yalancı", "en_title": "The Liar", "year": 2021, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Show TV", "director": "Hülya Gezer", "poster": "posters/yalanci.jpg", "trailer": "https://www.youtube.com/watch?v=g8YHubKh2n0"},
  {"title": "Kardeşlerim", "en_title": "For My Family", "year": 2021, "season": 1, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "ATV", "director": "Serkan Birinci", "poster": "posters/kardeslerim-s1.jpg", "poster_en": "posters/en/kardeslerim-s1.jpg", "trailer": "https://www.youtube.com/watch?v=eRf3z-RJrxs", "embed": false},
  {"title": "Ramo", "en_title": "", "year": 2020, "year_end": 2021, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Show TV", "director": "", "poster": "posters/ramo.jpg", "poster_en": "posters/en/ramo.jpg", "trailer": "https://www.youtube.com/watch?v=eUyqvQF7-Hs"},
  {"title": "Hercai", "en_title": "Hercai", "year": 2019, "year_end": 2021, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "ATV", "director": "", "poster": "posters/hercai.jpg", "poster_en": "posters/en/hercai.jpg", "trailer": "https://www.youtube.com/watch?v=8tkAyjkbadE"},
  {"title": "Zalim İstanbul", "en_title": "Ruthless City", "year": 2019, "year_end": 2020, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Kanal D", "director": "", "poster": "posters/zalim-istanbul.jpg", "trailer": "https://www.youtube.com/watch?v=Wd4Gxkd-GTo", "embed": false},
  {"title": "Afili Aşk", "en_title": "Love Trap", "year": 2019, "year_end": 2020, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Kanal D", "director": "", "poster": "posters/afili-ask.jpg", "trailer": "https://www.youtube.com/watch?v=4X9ZsC1H9eo", "embed": false},
  {"title": "Sofra Sırları", "en_title": "Serial Cook", "year": 2018, "type": {"en": "Feature Film", "tr": "Sinema Filmi"}, "platform": "", "director": "Ümit Ünal", "poster": "posters/sofra-sirlari.jpg", "poster_en": "posters/en/sofra-sirlari.jpg", "trailer": "https://www.youtube.com/watch?v=UgWJRltDRok"},
  {"title": "Kalp Atışı", "en_title": "Heartbeat", "year": 2017, "year_end": 2018, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "Show TV", "director": "", "poster": "posters/kalp-atisi.jpg", "trailer": "https://www.youtube.com/watch?v=YP1g82SN_Eg"},
  {"title": "Kalk Gidelim", "en_title": "", "year": 2017, "year_end": 2020, "type": {"en": "TV Series", "tr": "Dizi"}, "platform": "TRT 1", "director": "", "poster": "posters/kalk-gidelim.jpg", "trailer": "https://www.youtube.com/watch?v=2Cu6VOjZ0f0", "embed": false},
  {"title": "Siccîn 4", "en_title": "Sijjin 4", "year": 2017, "type": {"en": "Feature Film", "tr": "Sinema Filmi"}, "platform": "", "director": "Alper Mestçi", "poster": "posters/siccin-4.jpg", "trailer": "https://www.youtube.com/watch?v=rivB0DjQixs"}
];
