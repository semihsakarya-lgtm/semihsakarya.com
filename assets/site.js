(function () {
  var lang = document.documentElement.lang === "tr" ? "tr" : "en";
  var root = document.documentElement.dataset.root || "";
  var ver = document.documentElement.dataset.v ? "?v=" + document.documentElement.dataset.v : "";
  var T = {
    en: { play: "Play trailer: ", ext: "Watch trailer on YouTube (opens a new tab): ", open: "Open on YouTube", trailer: "Trailer: ", dir: "Directed by ", close: "Close", isNew: "New", ongoing: "Ongoing", present: "present" },
    tr: { play: "Fragmanı oynat: ", ext: "Fragmanı YouTube'da izle (yeni sekme): ", open: "YouTube'da aç", trailer: "Fragman: ", dir: "Yönetmen: ", close: "Kapat", isNew: "Yeni", ongoing: "Devam ediyor", present: "günümüz" }
  }[lang];
  function posterUrl(w) {
    var p = (lang === "en" && w.poster_en) || w.poster;
    return /^https?:/.test(p) ? p : root + p + ver;
  }

  // ---- Trailer URL -> embed URL (YouTube / Vimeo) ----
  function embedUrl(url) {
    if (!url) return "";
    var m = url.match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/))([\w-]{11})/);
    if (m) return "https://www.youtube-nocookie.com/embed/" + m[1] + "?autoplay=1&rel=0";
    m = url.match(/vimeo\.com\/(?:.*\/)?(\d{6,})(?:\/(\w+))?/);
    if (m) {
      var h = m[2] || (url.match(/[?&]h=(\w+)/) || [])[1];
      return "https://player.vimeo.com/video/" + m[1] + "?autoplay=1" + (h ? "&h=" + h : "");
    }
    console.warn("Trailer link not recognised (use a YouTube or Vimeo link):", url);
    return "";
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  // ---- Render the grid ----
  var grid = document.getElementById("grid");
  (window.WORKS || []).forEach(function (w) {
    var li = el("li", "work-item");
    li.dataset.kind = w.type && /film/i.test(w.type.en) ? "film" : "series";
    var src = embedUrl(w.trailer);
    // Trailer that allows embedding -> button opening the player.
    // embed:false (channel blocks embedding) -> link to YouTube in a new tab.
    // No trailer -> plain block.
    var external = src && w.embed === false;
    var btn = el(external ? "a" : src ? "button" : "div", "poster-btn");
    if (external) {
      btn.href = w.trailer;
      btn.target = "_blank";
      btn.rel = "noopener";
      btn.appendChild(el("span", "sr", T.ext));
    } else if (src) {
      btn.type = "button";
      btn.appendChild(el("span", "sr", T.play));
    }

    var poster = el("span", "poster");
    if (w.poster) {
      var img = new Image();
      img.loading = "lazy";
      img.decoding = "async";
      img.alt = "";
      img.width = 800;
      img.height = 1200;
      img.src = posterUrl(w);
      poster.appendChild(img);
    } else {
      var ph = el("span", "ph", w.title);
      ph.setAttribute("aria-hidden", "true");
      poster.appendChild(ph);
    }
    if (w.new || w.ongoing) poster.appendChild(el("span", "badge" + (w.new ? " new" : ""), w.new ? T.isNew : T.ongoing));
    if (src) poster.appendChild(el("span", "play"));
    btn.appendChild(poster);

    var cap = el("span", "caption");
    cap.appendChild(el("span", "t", w.title));
    if (lang === "en" && w.en_title && w.en_title !== w.title) cap.appendChild(el("span", "m", w.en_title));
    var type = (w.type && w.type[lang]) || "";
    var years = w.ongoing ? w.year + "\u2013" + T.present : w.year_end && w.year_end !== w.year ? w.year + "\u2013" + w.year_end : w.year;
    var range = /\D/.test(String(w.season || ""));
    var season = w.season ? (lang === "tr" ? w.season + ". Sezon" : (range ? "Seasons " : "Season ") + w.season) : "";
    cap.appendChild(el("span", "m", [type, season, w.platform, years].filter(Boolean).join(", ")));
    if (w.director) cap.appendChild(el("span", "m", T.dir + w.director));
    btn.appendChild(cap);

    if (src && !external) btn.addEventListener("click", function () { openPlayer(w.title, src, w.trailer); });
    li.appendChild(btn);
    grid.appendChild(li);
  });

  // ---- Count + filters ----
  var items = [].slice.call(grid.children);
  var countEl = document.getElementById("count");
  function setCount(n) { if (countEl) countEl.textContent = n; }
  setCount(items.length);
  [].forEach.call(document.querySelectorAll(".filters button"), function (b, _, all) {
    b.addEventListener("click", function () {
      var f = b.dataset.filter;
      [].forEach.call(document.querySelectorAll(".filters button"), function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      var n = 0;
      items.forEach(function (li) { var show = f === "all" || li.dataset.kind === f; li.hidden = !show; if (show) n++; });
      setCount(n);
    });
  });

  // ---- Hero reel: two rows of posters, duplicated for a seamless loop ----
  var withPoster = (window.WORKS || []).filter(function (w) { return w.poster; });
  function fillRow(id, list) {
    var row = document.getElementById(id);
    if (!row || !list.length) return;
    var seq = list.concat(list); // translateX(-50%) loops exactly one copy
    seq.forEach(function (w) {
      var im = new Image();
      im.src = /^https?:/.test(w.poster) ? w.poster : root + w.poster.replace(/^posters\//, "posters/thumb/") + ver; // reel: always Turkish posters
      im.alt = "";
      im.decoding = "async";
      row.appendChild(im);
    });
  }
  // Two disjoint rows (alternating works), so no poster appears twice on screen side by side.
  // A row is only ever repeated as a whole list, keeping any repeat a full row-length apart.
  var rowA = withPoster.filter(function (w, i) { return i % 2 === 0; });
  var rowB = withPoster.filter(function (w, i) { return i % 2 === 1; });
  function widen(list) {
    var itemW = Math.min(320, Math.max(200, window.innerHeight * 0.3)) * 2 / 3 + 18;
    var out = list.slice();
    while (out.length * itemW < window.innerWidth * 1.15 && list.length) out = out.concat(list);
    return out;
  }
  fillRow("reel-a", widen(rowA));
  fillRow("reel-b", widen(rowB));
  // Pause the reel animation while the hero is off screen (smoother scrolling on phones)
  var hero = document.querySelector(".hero");
  if (hero && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es) {
      hero.classList.toggle("reel-off", !es[0].isIntersecting);
    }).observe(hero);
  }

  // ---- Player dialog ----
  var dlg = document.getElementById("player");
  var frame = dlg.querySelector(".frame");
  var titleEl = dlg.querySelector(".player-title");
  dlg.querySelector(".close").textContent = T.close;

  var openLink = dlg.querySelector(".open-yt");
  openLink.textContent = T.open;

  function openPlayer(title, src, original) {
    titleEl.textContent = title;
    openLink.href = original;
    var f = document.createElement("iframe");
    f.title = T.trailer + title;
    f.allow = "autoplay; fullscreen; picture-in-picture; encrypted-media";
    f.allowFullscreen = true;
    f.referrerPolicy = "strict-origin-when-cross-origin"; // YouTube embeds need a referrer
    f.src = src;
    frame.replaceChildren(f);
    dlg.showModal();
  }
  // "close" fires asynchronously: only clear if the dialog was not reopened meanwhile.
  function stop() { if (!dlg.open) frame.replaceChildren(); }
  dlg.querySelector(".close").addEventListener("click", function () { dlg.close(); });
  dlg.addEventListener("close", stop);
  // click on backdrop closes
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });

  // ---- E-mail (assembled in JS to keep it away from simple scrapers) ----
  document.querySelectorAll("[data-mail]").forEach(function (a) {
    var addr = a.dataset.user + "@" + a.dataset.domain;
    a.href = "mailto:" + addr;
    a.textContent = addr;
  });

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
