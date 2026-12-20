"""Build index.html (EN) and tr/index.html (TR) from one template.

Run:  python tools/build_pages.py
Edit text in STRINGS below, layout in TEMPLATE. Works live in assets/works.js.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
DOMAIN = "semihsakarya.com"

# Contact. Leave PHONE / INSTAGRAM empty to hide them.
MAIL_USER, MAIL_DOMAIN = "semih", "semihsakarya.com"
PHONE = "+90 507 334 15 71"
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
        "intro": "Color grading for series, feature films, commercials and music videos since 2016.",
        "cta_work": "View work", "cta_contact": "Get in touch",
        "released": "Work released on",
        "work_title": "Filmography",
        "filter_label": "Filter work", "f_all": "All", "f_series": "Series", "f_film": "Films",
        "about_title": "About",
        "about_lead": "I have been working in post-production since 2016. Projects I have worked on have been released on Netflix, Disney+, HBO Max and Prime Video, as well as on Türkiye's major networks.",
        "about": [
            "I started my career in 2016 as an assistant at Film Standartları, a post-production studio. After a year as a studio assistant, I specialized in color grading and went on to work on many series, films and commercials. Today I work as a colorist in a color grading team.",
            "I am proficient in SDR, ACES and Dolby Vision HDR workflows in DaVinci Resolve Studio.",
            "Based in İstanbul, Türkiye. Available for freelance projects in Türkiye and abroad, on site or remote, in English or Turkish.",
        ],
        "facts": [("Since", "2016"), ("Based in", "İstanbul, Türkiye"), ("Formats", "Series, film, commercials, music videos"), ("Pipelines", "SDR, ACES, Dolby Vision HDR"), ("Software", "DaVinci Resolve Studio"), ("Languages", "English, Turkish")],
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
        "intro": "Dizi, sinema, reklam ve klip için 2016'dan beri renk düzenleme.",
        "cta_work": "İşleri gör", "cta_contact": "İletişime geç",
        "released": "İşlerin yayınlandığı platformlar ve kanallar",
        "work_title": "Filmografi",
        "filter_label": "İşleri süz", "f_all": "Hepsi", "f_series": "Dizi", "f_film": "Film",
        "about_title": "Hakkında",
        "about_lead": "2016'dan beri post prodüksiyon sektöründeyim. Çalıştığım projeler Netflix, Disney+, HBO Max ve Prime Video'nun yanı sıra Türkiye'nin büyük kanallarında yayınlandı.",
        "about": [
            "Mesleğime 2016 yılında Film Standartları post prodüksiyon stüdyosunda asistan olarak başladım. Bir yıl stüdyo asistanlığımın ardından renk düzenleme alanında uzmanlaştım. Bu süreçte birçok dizi, film ve reklam projesinde görev aldım. Şu an bir renk düzenleme ekibinde colorist olarak çalışıyorum.",
            "DaVinci Resolve Studio'da SDR, ACES ve Dolby Vision HDR iş akışlarına hâkimim.",
            "İstanbul'da yaşıyorum. Yurt içinden ve yurt dışından freelance projelere açığım; stüdyoda ya da uzaktan, Türkçe veya İngilizce.",
        ],
        "facts": [("Başlangıç", "2016"), ("Konum", "İstanbul, Türkiye"), ("Formatlar", "Dizi, sinema filmi, reklam, müzik klibi"), ("İş akışı", "SDR, ACES, Dolby Vision HDR"), ("Yazılım", "DaVinci Resolve Studio"), ("Dil", "Türkçe, İngilizce")],
        "contact_title": "İletişim",
        "contact_big": "Birlikte çalışalım.",
        "contact_sub": "Proje, ücret ve müsaitlik için:",
        "l_phone": "Telefon", "l_insta": "Instagram",
        "close": "Kapat",
    },
}

# (name, logo file in assets/logos/); CSS class logo-<file stem> sets its height
PLATFORMS = [("Netflix", "netflix.svg"), ("Disney+", "disney.svg"), ("HBO Max", "hbomax.svg"), ("Prime Video", "prime.svg"), ("BluTV", "blutv.svg"), ("tabii", "tabii.svg"),
             ("TRT 1", "trt1.svg"), ("Show TV", "showtv.svg"), ("ATV", "atv.png"), ("Kanal D", "kanald.png"), ("FOX", "fox.svg")]

IG_ICON = '<svg class="ig" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg>'

TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}" data-root="{root}" data-v="{v}">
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
  <link rel="stylesheet" href="{root}assets/style.css?v={v}">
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
        <img class="portrait" src="{root}assets/semih.jpg?v={v}" width="800" height="800" alt="Semih Sakarya" loading="lazy" decoding="async">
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

  <script src="{root}assets/works.js?v={v}"></script>
  <script src="{root}assets/site.js?v={v}"></script>
</body>
</html>
"""


def asset_version():
    """Short hash of every asset and poster, so browsers fetch changed files at once
    instead of serving GitHub Pages' 10-minute cached copies."""
    import hashlib
    h = hashlib.sha1()
    for d in ("assets", "posters"):
        for dp, _, fs in sorted(os.walk(os.path.join(SITE, d))):
            for f in sorted(fs):
                with open(os.path.join(dp, f), "rb") as fh:
                    h.update(f.encode()); h.update(fh.read())
    return h.hexdigest()[:8]


def build(lang):
    s = dict(STRINGS[lang])
    s["lang"] = lang
    s["v"] = asset_version()
    s["domain"] = DOMAIN
    s["cur_en"] = ' aria-current="true"' if lang == "en" else ""
    s["cur_tr"] = ' aria-current="true"' if lang == "tr" else ""
    s["platforms"] = "".join('<li class="logo-%s"><img src="%sassets/logos/%s?v=%s" alt="%s" loading="lazy" decoding="async"></li>' % (f.split(".")[0], s["root"], f, s["v"], n) for n, f in PLATFORMS)
    s["about"] = "\n        ".join("<p>%s</p>" % p for p in s["about"])
    s["mail_user"], s["mail_domain"] = MAIL_USER, MAIL_DOMAIN
    links = []
    if PHONE:
        links.append('<li><span>%s</span><a href="tel:%s">%s</a></li>' % (s["l_phone"], "".join(c for c in PHONE if c.isdigit() or c == "+"), PHONE))
    if INSTAGRAM:
        links.append('<li><span>%s</span><a href="https://www.instagram.com/%s/" target="_blank" rel="noopener">%s@%s</a></li>' % (s["l_insta"], INSTAGRAM, IG_ICON, INSTAGRAM))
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
