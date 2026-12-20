"""Build index.html (EN) and tr/index.html (TR) from one template.

Run:  python tools/build_pages.py
Edit text in STRINGS below, layout in TEMPLATE. Works live in assets/works.js.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
DOMAIN = "semihsakarya.com"

# Contact. Leave PHONE / INSTAGRAM empty to hide them.
MAIL_USER, MAIL_DOMAIN = "semihsakarya", "gmail.com"
PHONE = ""        # e.g. "+90 5xx xxx xx xx"
INSTAGRAM = "semirvin"    # username only, without @

STRINGS = {
    "en": {
        "root": "", "path": "", "out": "index.html",
        "title": "Semih Sakarya, Colorist",
        "desc": "Semih Sakarya is an İstanbul-based colorist grading series, feature films, commercials and music videos. Work released on Netflix, Disney+, HBO Max and Prime Video. SDR, ACES and Dolby Vision HDR. Available for freelance projects worldwide.",
        "og_desc": "Colorist for series, film, commercials and music videos. SDR, ACES and Dolby Vision HDR.",
        "skip": "Skip to work",
        "nav_label": "Sections", "nav_work": "Work", "nav_about": "About", "nav_contact": "Contact",
        "lang_label": "Language",
        "role": "Colorist",
        "intro": "Color grading for series, feature films, commercials and music videos since 2014.",
        "cta_work": "View work", "cta_contact": "Get in touch",
        "released": "Work released on",
        "work_title": "Selected work",
        "filter_label": "Filter work", "f_all": "All", "f_series": "Series", "f_film": "Films",
        "about_title": "About",
        "about_lead": "I shape the final image of a project, from the first pass to the last deliverable.",
        "about": [
            "I grade for every format: TV series, feature films, commercials and music videos. My recent work has been released on Netflix, Disney+, HBO Max and Prime Video.",
            "I started in 2014 as an assistant at Film Standartları, a post-production studio, then spent several years as a freelance color assistant on series, features and commercials. Today I work as a colorist in a color team, grading long-running series and films from first pass to final delivery.",
            "I work daily in SDR, ACES and Dolby Vision HDR pipelines in DaVinci Resolve Studio.",
            "Based in İstanbul, Türkiye. Available for freelance projects, on-site or remote, in English or Turkish.",
        ],
        "facts": [("Since", "2014"), ("Based in", "İstanbul, Türkiye"), ("Formats", "Series, film, commercials, music videos"), ("Pipelines", "SDR, ACES, Dolby Vision HDR"), ("Software", "DaVinci Resolve Studio"), ("Languages", "English, Turkish")],
        "contact_title": "Contact",
        "contact_big": "Let's work together.",
        "contact_sub": "For projects, rates and availability:",
        "l_phone": "Phone", "l_insta": "Instagram",
        "close": "Close",
    },
    "tr": {
        "root": "../", "path": "tr/", "out": "tr/index.html",
        "title": "Semih Sakarya, Colorist",
        "desc": "Semih Sakarya; dizi, sinema filmi, reklam ve müzik klibi renk düzenlemesi yapan İstanbul merkezli colorist. İşleri Netflix, Disney+, HBO Max ve Prime Video'da yayınlandı. SDR, ACES ve Dolby Vision HDR.",
        "og_desc": "Dizi, sinema filmi, reklam ve müzik klibi colorist'i. SDR, ACES ve Dolby Vision HDR.",
        "skip": "İşlere geç",
        "nav_label": "Bölümler", "nav_work": "İşler", "nav_about": "Hakkında", "nav_contact": "İletişim",
        "lang_label": "Dil",
        "role": "Colorist",
        "intro": "2014'ten beri dizi, sinema filmi, reklam ve müzik klibi renk düzenlemesi.",
        "cta_work": "İşleri gör", "cta_contact": "İletişime geç",
        "released": "İşlerin yayınlandığı platformlar",
        "work_title": "Seçili işler",
        "filter_label": "İşleri süz", "f_all": "Hepsi", "f_series": "Dizi", "f_film": "Film",
        "about_title": "Hakkında",
        "about_lead": "Bir projenin son görüntüsünü, ilk geçişten son teslime kadar şekillendiriyorum.",
        "about": [
            "Her formatta renk düzenlemesi yapıyorum: dizi, sinema filmi, reklam ve müzik klibi. Son işlerim Netflix, Disney+, HBO Max ve Prime Video'da yayınlandı.",
            "Post prodüksiyona 2014'te, bir post prodüksiyon stüdyosu olan Film Standartları'nda asistan olarak başladım. Sonraki yıllarda pek çok dizi, sinema filmi ve reklam projesinde freelance renk asistanı olarak çalıştım. Bugün bir renk ekibinde colorist olarak uzun soluklu dizilerin ve filmlerin rengini ilk geçişten son teslime kadar yapıyorum.",
            "DaVinci Resolve Studio'da her gün SDR, ACES ve Dolby Vision HDR iş akışlarıyla çalışıyorum.",
            "İstanbul'da yaşıyorum. Yurt içi ve yurt dışından freelance projelere açığım; yerinde ya da uzaktan, Türkçe veya İngilizce çalışabilirim.",
        ],
        "facts": [("Başlangıç", "2014"), ("Konum", "İstanbul, Türkiye"), ("Formatlar", "Dizi, sinema filmi, reklam, müzik klibi"), ("İş akışı", "SDR, ACES, Dolby Vision HDR"), ("Yazılım", "DaVinci Resolve Studio"), ("Dil", "Türkçe, İngilizce")],
        "contact_title": "İletişim",
        "contact_big": "Birlikte çalışalım.",
        "contact_sub": "Proje, ücret ve müsaitlik için:",
        "l_phone": "Telefon", "l_insta": "Instagram",
        "close": "Kapat",
    },
}

PLATFORMS = ["Netflix", "Disney+", "HBO Max", "Prime Video", "BluTV", "tabii"]

TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}" data-root="{root}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://{domain}/{path}">
  <link rel="alternate" hreflang="en" href="https://{domain}/">
  <link rel="alternate" hreflang="tr" href="https://{domain}/tr/">
  <link rel="alternate" hreflang="x-default" href="https://{domain}/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{og_desc}">
  <meta property="og:url" content="https://{domain}/{path}">
  <meta property="og:image" content="https://{domain}/assets/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#131313">
  <link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist:wght@300..800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{root}assets/style.css">
</head>
<body>
  <a class="skip" href="#work">{skip}</a>

  <header class="top">
    <div class="wrap top-inner">
      <a class="brand" href="#top">Semih Sakarya</a>
      <nav class="sections" aria-label="{nav_label}">
        <a href="#work">{nav_work}</a>
        <a href="#about">{nav_about}</a>
        <a href="#contact">{nav_contact}</a>
      </nav>
      <nav class="lang" aria-label="{lang_label}">
        <a href="{root}" lang="en" hreflang="en" aria-label="English"{cur_en}>EN</a>
        <a href="{root}tr/" lang="tr" hreflang="tr" aria-label="Türkçe"{cur_tr}>TR</a>
      </nav>
    </div>
  </header>

  <main id="top">
    <section class="hero">
      <div class="reel" aria-hidden="true">
        <div class="reel-row" id="reel-a"></div>
        <div class="reel-row reverse" id="reel-b"></div>
      </div>
      <div class="wrap hero-inner">
        <h1 class="name">Semih<br>Sakarya</h1>
        <p class="role">{role}</p>
        <p class="intro">{intro}</p>
        <div class="ctas">
          <a class="btn primary" href="#work">{cta_work}</a>
          <a class="btn" href="#contact">{cta_contact}</a>
        </div>
      </div>
    </section>

    <section class="platforms" aria-label="{released}">
      <div class="wrap platforms-inner">
        <span class="platforms-label">{released}</span>
        <ul>{platforms}</ul>
      </div>
    </section>

    <section class="wrap work" id="work" aria-labelledby="work-title">
      <div class="section-head">
        <h2 id="work-title">{work_title} <span class="count" id="count"></span></h2>
        <div class="filters" role="group" aria-label="{filter_label}">
          <button type="button" data-filter="all" aria-pressed="true">{f_all}</button>
          <button type="button" data-filter="series" aria-pressed="false">{f_series}</button>
          <button type="button" data-filter="film" aria-pressed="false">{f_film}</button>
        </div>
      </div>
      <ul class="grid" id="grid"></ul>
    </section>

    <section class="wrap about" id="about" aria-labelledby="about-title">
      <div class="about-media">
        <img class="portrait" src="{root}assets/semih.jpg" width="800" height="800" alt="Semih Sakarya" loading="lazy" decoding="async">
      </div>
      <div class="about-body">
        <h2 id="about-title" class="kicker">{about_title}</h2>
        <p class="lead">{about_lead}</p>
        {about}
        <dl class="facts">{facts}</dl>
      </div>
    </section>

    <section class="wrap contact" id="contact" aria-labelledby="contact-title">
      <h2 id="contact-title" class="kicker">{contact_title}</h2>
      <p class="contact-big">{contact_big}</p>
      <p class="contact-sub">{contact_sub}</p>
      <a class="mail" data-mail data-user="{mail_user}" data-domain="{mail_domain}" href="#contact">{mail_user} [at] {mail_domain}</a>{contact_links}
    </section>
  </main>

  <footer class="wrap foot">
    <span>&copy; <span id="year">2026</span> Semih Sakarya</span>
    <a href="#top">&uarr;</a>
  </footer>

  <dialog class="player" id="player" aria-labelledby="player-title">
    <div class="player-head">
      <h2 class="player-title" id="player-title"></h2>
      <div class="player-actions">
        <a class="open-yt" href="#" target="_blank" rel="noopener"></a>
        <button class="close" type="button" autofocus>{close}</button>
      </div>
    </div>
    <div class="frame"></div>
  </dialog>

  <script src="{root}assets/works.js"></script>
  <script src="{root}assets/site.js"></script>
</body>
</html>
"""


def build(lang):
    s = dict(STRINGS[lang])
    s["lang"] = lang
    s["domain"] = DOMAIN
    s["cur_en"] = ' aria-current="true"' if lang == "en" else ""
    s["cur_tr"] = ' aria-current="true"' if lang == "tr" else ""
    s["platforms"] = "".join("<li>%s</li>" % p for p in PLATFORMS)
    s["about"] = "\n        ".join("<p>%s</p>" % p for p in s["about"])
    s["mail_user"], s["mail_domain"] = MAIL_USER, MAIL_DOMAIN
    links = []
    if PHONE:
        links.append('<li><span>%s</span><a href="tel:%s">%s</a></li>' % (s["l_phone"], "".join(c for c in PHONE if c.isdigit() or c == "+"), PHONE))
    if INSTAGRAM:
        links.append('<li><span>%s</span><a href="https://www.instagram.com/%s/" target="_blank" rel="noopener">@%s</a></li>' % (s["l_insta"], INSTAGRAM, INSTAGRAM))
    s["contact_links"] = ('\n      <ul class="contact-links">%s</ul>' % "".join(links)) if links else ""
    s["facts"] = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % f for f in s["facts"])
    html = TEMPLATE.format(**s)
    out = os.path.join(SITE, s["out"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", s["out"])


if __name__ == "__main__":
    for l in STRINGS:
        build(l)
