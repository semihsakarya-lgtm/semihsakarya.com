# Semih Sakarya — portfolyo sitesi

Saf HTML/CSS/JS. Derleme yok, sunucu tarafı yok. Klasörü olduğu gibi yükle, çalışır.

```
index.html        İngilizce (ana sayfa, yurt dışı için varsayılan)
tr/index.html     Türkçe
assets/works.js   İŞ LİSTESİ — güncellemek için tek dosya
assets/style.css  Görünüm
assets/site.js    Izgara + fragman oynatıcı
posters/          Afiş görselleri (2:3 dikey, ~800x1200, .jpg veya .webp, <300 KB)
```

## İş eklemek
1. Afişi `posters/` içine koy (ör. `posters/film-adi.jpg`).
2. `assets/works.js` içinde bir blok ekle/düzenle: `poster: "posters/film-adi.jpg"`, `trailer: "https://youtu.be/..."` ya da Vimeo linki.
3. Fragmanı yoksa `trailer: ""` bırak — kart görünür ama tıklanmaz.

## Yayın
- Canlı: https://semihsakarya.com — GitHub Pages, depo `github.com/semihsakarya-lgtm/semihsakarya.com` (main, kök klasör).
- Güncellemek: dosyayı düzenle → `git add -A && git commit -m "..." && git push`. 1-2 dakikada yayına çıkar.
- Alan adı GoDaddy'de kalır. DNS: A @ → 185.199.108.153 / .109 / .110 / .111, CNAME www → semihsakarya-lgtm.github.io.
- `CNAME` dosyasını silme: alan adı bağlantısını o tutuyor.
- Fragman sitede oynamıyorsa ("Bu video kullanılamıyor"), works.js'te o işe `embed: false` ekle: tıklanınca YouTube'da açılır.
