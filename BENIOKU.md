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

## Yayına almadan önce
- `index.html` ve `tr/index.html` içindeki `__DOMAIN__` yazan yerleri alan adınla değiştir (ör. `semihsakarya.com`).
- Paylaşım görseli: `assets/og.jpg` (1200x630) — WhatsApp/LinkedIn önizlemesinde çıkar.

## GoDaddy'ye yükleme
**A) GoDaddy'de hosting paketi varsa (cPanel / Web Hosting):**
GoDaddy → Ürünlerim → Web Hosting → Yönet → cPanel → Dosya Yöneticisi → `public_html`.
Bu klasörün içeriğini (index.html, tr/, assets/, posters/) `public_html` içine yükle. BENIOKU.md'yi yüklemene gerek yok.

**B) Sadece alan adı varsa (hosting yok) — ücretsiz yol:**
Siteyi Netlify / Cloudflare Pages / GitHub Pages'e koy (sürükle-bırak), sonra GoDaddy → Alan adı → DNS'te
verilen A / CNAME kayıtlarını gir. HTTPS otomatik gelir. Hosting parası ödemene gerek kalmaz.
