/* CHAMSX v2 — interactions & generative visuals (no framework; Lenis for smooth scroll) */
(function () {
  "use strict";
  var CFG = window.CHAMSX_CONFIG || {};
  var root = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var isMobile = window.matchMedia("(max-width:760px)").matches;
  var DPR = Math.min(window.devicePixelRatio || 1, isMobile ? 1.5 : 1.75);
  root.classList.remove("no-js");

  /* ---------- X geometry (same as the logo, 100x100 box) ---------- */
  var X_POLYS = [
    { pts: [4,16,16,4,47,35,35,47], k: "a" }, { pts: [65,53,96,84,84,96,53,65], k: "a" },
    { pts: [4,84,16,96,80,32,68,20], k: "b" }, { pts: [52,8,92,8,92,48], k: "b" }
  ];

  /* ---------- Loader & ready state ---------- */
  var body = document.body;
  var loader = document.querySelector(".loader");
  function ready() { body.classList.add("is-ready"); }
  if (loader && !root.classList.contains("no-loader") && !reduce) {
    var count = loader.querySelector(".loader__count"), bar = loader.querySelector(".loader__bar");
    var start = performance.now(), loaded = false, minT = 1100;
    window.addEventListener("load", function () { loaded = true; });
    (function tick(now) {
      var el = now - start, p = Math.min(1, el / minT);
      if (!loaded) p = Math.min(p, 0.9);
      if (el > 3200) { p = 1; loaded = true; }
      var v = Math.round(p * 100);
      count.textContent = (v < 10 ? "00" : v < 100 ? "0" : "") + v;
      bar.style.width = v + "%";
      if (p < 1) requestAnimationFrame(tick);
      else { loader.classList.add("is-done"); setTimeout(ready, 250); try { sessionStorage.setItem("cx-l", "1"); } catch (e) {} }
    })(start);
  } else {
    if (loader) loader.style.display = "none";
    requestAnimationFrame(function () { setTimeout(ready, 60); });
  }

  /* ---------- Smooth scroll ---------- */
  var lenis = null;
  if (window.Lenis && !reduce) {
    lenis = new window.Lenis({ lerp: 0.1, wheelMultiplier: 1, smoothWheel: true }); window.__lenis = lenis;
    (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(performance.now());
    document.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function (e) { var id = a.getAttribute("href"); if (id.length > 1 && document.querySelector(id)) { e.preventDefault(); lenis.scrollTo(id, { offset: -80 }); } });
    });
  }

  /* ---------- Header ---------- */
  var header = document.querySelector(".header"), lastY = 0;
  function onScroll() {
    var y = window.scrollY;
    header.classList.toggle("is-scrolled", y > 40);
    header.classList.toggle("is-hidden", y > 300 && y > lastY + 2 && !body.classList.contains("menu-open"));
    if (y < lastY - 2) header.classList.remove("is-hidden");
    lastY = y;
  }
  onScroll(); window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------- Menu overlay ---------- */
  var burger = document.querySelector(".burger"), menu = document.getElementById("menu");
  function setMenu(open) {
    body.classList.toggle("menu-open", open);
    burger.setAttribute("aria-expanded", open); burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    if (open) { menu.removeAttribute("inert"); if (lenis) lenis.stop(); } else { menu.setAttribute("inert", ""); if (lenis) lenis.start(); }
  }
  if (burger) {
    burger.addEventListener("click", function () { setMenu(!body.classList.contains("menu-open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && body.classList.contains("menu-open")) setMenu(false); });
  }
  var clock = document.querySelector("[data-clock]");
  if (clock) {
    var tick2 = function () { try { clock.textContent = new Date().toLocaleString("en-IN", { timeZone: "Asia/Kolkata", weekday: "short", day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }) + " IST"; } catch (e) {} };
    tick2(); setInterval(tick2, 30000);
  }

  /* ---------- Page transitions ---------- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a"); if (!a || e.defaultPrevented) return;
    var href = a.getAttribute("href") || "";
    if (a.target || a.hasAttribute("download") || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    if (!/\.html(\?|#|$)/.test(href) || /^(https?:)?\/\//.test(href)) return;
    if (reduce) return;
    e.preventDefault(); body.classList.add("is-leaving");
    setTimeout(function () { window.location.href = href; }, 480);
  });
  window.addEventListener("pageshow", function (e) { if (e.persisted) body.classList.remove("is-leaving"); });

  /* ---------- Split words ---------- */
  document.querySelectorAll("[data-split]").forEach(function (el) {
    var parts = el.innerHTML.trim().split(/(<[^>]+>|\s+)/).filter(Boolean);
    el.innerHTML = parts.map(function (tok) {
      if (/^\s+$/.test(tok)) return " ";
      if (/^</.test(tok)) return tok;
      return '<span class="w"><span>' + tok + "</span></span>";
    }).join("");
    if (!el.closest(".phero")) el.classList.add("sw");
    el.querySelectorAll(".w>span").forEach(function (s, i) { s.style.transitionDelay = (i * 0.04) + "s"; });
  });

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll(".rv,.rv-st,.sw,.clip-in,[data-observe]");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.06 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else revealEls.forEach(function (el) { el.classList.add("is-in"); });

  /* ---------- Scroll-linked word reveal ---------- */
  var rws = [];
  document.querySelectorAll(".reveal-words").forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(function (w) { return '<span class="rw">' + w + "</span>"; }).join(" ");
    rws.push({ el: el, words: el.querySelectorAll(".rw") });
  });
  function updateRW() {
    var vh = window.innerHeight;
    rws.forEach(function (o) {
      var r = o.el.getBoundingClientRect();
      var p = reduce ? 1 : Math.max(0, Math.min(1, (vh * 0.82 - r.top) / (r.height + vh * 0.25)));
      var n = Math.round(p * o.words.length);
      o.words.forEach(function (w, i) { w.style.opacity = i < n ? 1 : 0.18; });
    });
  }
  if (rws.length) { updateRW(); window.addEventListener("scroll", updateRW, { passive: true }); }

  /* ---------- Counters ---------- */
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var target = +el.dataset.count, pad = el.dataset.pad ? +el.dataset.pad : 2;
    function fmt(v) { var s = String(v); while (s.length < pad) s = "0" + s; return s; }
    el.textContent = fmt(reduce ? target : 0);
    if (reduce) return;
    new IntersectionObserver(function (en, ob) {
      if (!en[0].isIntersecting) return; ob.disconnect();
      var t0 = performance.now();
      (function step(t) { var p = Math.min(1, (t - t0) / 1600), e = 1 - Math.pow(1 - p, 4); el.textContent = fmt(Math.round(target * e)); if (p < 1) requestAnimationFrame(step); })(t0);
    }, { threshold: .5 }).observe(el);
  });

  /* ---------- Visibility-aware animation loop helper ---------- */
  function animLoop(canvas, draw, fps) {
    var visible = false, last = 0, interval = 1000 / (fps || 60), raf = null, t0 = performance.now();
    function frame(now) {
      raf = null; if (!visible) return;
      if (now - last >= interval - 1 && !(canvas.dataset.when === "menu" && !document.body.classList.contains("menu-open"))) { last = now; draw((now - t0) / 1000); }
      raf = requestAnimationFrame(frame);
    }
    new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible && !raf) raf = requestAnimationFrame(frame); }, { rootMargin: "100px" }).observe(canvas);
    document.addEventListener("visibilitychange", function () { if (document.hidden) visible = false; else { visible = true; if (!raf) raf = requestAnimationFrame(frame); } });
    if (reduce) { draw(4.2); visible = false; }
  }
  function sizeCanvas(c) {
    var w = c.clientWidth, h = c.clientHeight;
    c.width = Math.max(1, Math.round(w * DPR)); c.height = Math.max(1, Math.round(h * DPR));
    return { w: c.width, h: c.height };
  }
  function smooth(a, b, x) { var t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); }

  /* ---------- Isometric block field: the Forward X rises out of the grid ---------- */
  function BlockField(canvas) {
    var ctx = canvas.getContext("2d");
    var mode = canvas.dataset.blocks || "hero";
    var N = mode === "hero" ? (isMobile ? 22 : 34) : (isMobile ? 18 : 28);
    var W, H, tw, th, ox, oy, mx = -999, my = -999, cells = [], xmap = {};
    function buildX() {
      xmap = {};
      var c = Math.floor(N / 2), L = Math.round(N * 0.17), ci = c - 1, cj = c;
      for (var j = cj - L; j <= cj + L + 1; j++) { xmap[ci + "," + j] = 2; xmap[(ci + 1) + "," + j] = 2; }
      for (var i = ci - L; i <= ci + L + 1; i++) { if (i >= ci - 1 && i <= ci + 2) continue; xmap[i + "," + cj] = 1; xmap[i + "," + (cj + 1)] = 1; }
      var ti = ci + 1, tj = cj - L - 3, k = Math.max(3, Math.round(L * 0.75));
      for (var a = 0; a <= k; a++) for (var b = 0; b <= k - a; b++) { var ii = ti - a + b, jj = tj + a + b; xmap[ii + "," + jj] = 3; xmap[(ii - 1) + "," + jj] = xmap[(ii - 1) + "," + jj] || 3; }
    }
    function resize() {
      var s = sizeCanvas(canvas); W = s.w; H = s.h;
      tw = Math.max(W * (mode === "hero" ? 1.35 : 1.5), H * 2.3) / N; th = tw * 0.5;
      ox = W * (mode === "hero" ? (W > 1040 ? 0.72 : 0.6) : 0.62); oy = H * 0.5 - (N * th) / 2 - th * 1.5;
      cells = [];
      for (var s2 = 0; s2 <= 2 * (N - 1); s2++) for (var i = 0; i < N; i++) { var j = s2 - i; if (j < 0 || j >= N) continue; cells.push([i, j]); }
      buildX();
    }
    resize(); window.addEventListener("resize", resize);
    canvas.parentElement.addEventListener("pointermove", function (e) { var r = canvas.getBoundingClientRect(); mx = (e.clientX - r.left) * DPR; my = (e.clientY - r.top) * DPR; });
    canvas.parentElement.addEventListener("pointerleave", function () { mx = my = -999; });
    var gi = -99, gj = -99;
    function draw(t) {
      ctx.clearRect(0, 0, W, H);
      var cyc = mode === "hero" ? 10 : 12, ph = (t % cyc) / cyc;
      var rise = mode === "hero" ? (t < 1.2 ? smooth(.2, 1.2, t) : 1 - smooth(.78, .9, ph) + smooth(.94, 1, ph)) : 1 - smooth(.6, .72, ph) + smooth(.85, .97, ph);
      if (reduce) rise = 1;
      if (mx > -999) { var dx = (mx - ox) / (tw / 2), dy = (my - oy) / (th / 2); gi = (dx + dy) / 2; gj = (dy - dx) / 2; } else { gi = gj = -99; }
      var drift = t * 0.6, inset = 0.88, hw = tw / 2 * inset, hh = th / 2 * inset, base = th * 1.6, cx0 = (N - 1) / 2;
      for (var n = 0; n < cells.length; n++) {
        var i = cells[n][0], j = cells[n][1];
        var x = ox + (i - j) * tw / 2, yb = oy + (i + j) * th / 2;
        if (x < -tw || x > W + tw || yb > H + th * 6) continue;
        var wave = Math.sin(i * 0.32 + drift) * Math.cos(j * 0.27 - drift * 0.8) * 0.5 + Math.sin((i + j) * 0.15 - t * 0.9) * 0.35;
        var h = (wave + 1) * th * 0.55;
        var xv = xmap[i + "," + j] || 0;
        if (xv) h += th * (xv === 1 ? 2.2 : 3.2) * rise + Math.sin(t * 2 + i * .3) * th * .15 * rise;
        if (gi > -99) { var d2 = (i - gi) * (i - gi) + (j - gj) * (j - gj); h += Math.exp(-d2 / 6) * th * 2.4; }
        var y = yb - h;
        var depth = (i + j) / (2 * N), dist = Math.min(1, Math.hypot(i - cx0, j - cx0) / (N * 0.62));
        var fog = Math.max(0, 1 - dist * 0.95) * (0.35 + 0.65 * smooth(0, .55, depth));
        var hn = Math.min(1, h / (th * 4));
        var L0 = 20 + 120 * hn + 30 * fog;
        var top, left, right;
        if (xv && rise > 0.05) {
          var a = Math.min(1, rise) * (0.55 + 0.45 * fog), bl = xv === 1 ? [0, 92, 230] : [37, 139, 255];
          top = "rgba(" + Math.round(bl[0] + 120 * (1 - a) * .2) + "," + Math.round(bl[1] + 60 * a * .4) + "," + bl[2] + "," + (0.35 + 0.65 * a) + ")";
          left = "rgba(0," + Math.round(60 + 40 * a) + "," + Math.round(170 + 40 * a) + "," + (0.3 + 0.7 * a) + ")";
          right = "rgba(0," + Math.round(36 + 20 * a) + "," + Math.round(110 + 30 * a) + "," + (0.3 + 0.7 * a) + ")";
        } else {
          var g = Math.round(L0 * fog + 10), al = 0.25 + 0.75 * fog;
          top = "rgba(" + g + "," + g + "," + Math.round(g * 1.06) + "," + al + ")";
          left = "rgba(" + Math.round(g * .55) + "," + Math.round(g * .55) + "," + Math.round(g * .6) + "," + al + ")";
          right = "rgba(" + Math.round(g * .32) + "," + Math.round(g * .32) + "," + Math.round(g * .36) + "," + al + ")";
        }
        var cy = y + th / 2, colH = h + base;
        ctx.fillStyle = left; ctx.beginPath(); ctx.moveTo(x - hw, cy); ctx.lineTo(x, cy + hh); ctx.lineTo(x, cy + hh + colH); ctx.lineTo(x - hw, cy + colH); ctx.fill();
        ctx.fillStyle = right; ctx.beginPath(); ctx.moveTo(x + hw, cy); ctx.lineTo(x, cy + hh); ctx.lineTo(x, cy + hh + colH); ctx.lineTo(x + hw, cy + colH); ctx.fill();
        ctx.fillStyle = top; ctx.beginPath(); ctx.moveTo(x, cy - hh); ctx.lineTo(x + hw, cy); ctx.lineTo(x, cy + hh); ctx.lineTo(x - hw, cy); ctx.fill();
        if (xv && rise > 0.3) { ctx.strokeStyle = "rgba(120,180,255," + (0.5 * rise * fog) + ")"; ctx.lineWidth = DPR * .8; ctx.stroke(); }
      }
    }
    animLoop(canvas, draw, isMobile ? 30 : 60);
  }

  /* ---------- ASCII renderer ---------- */
  var CHARS = " .:-=+*#%@";
  function Ascii(canvas) {
    var ctx = canvas.getContext("2d");
    var mode = canvas.dataset.ascii || "reel";
    var light = canvas.dataset.tone === "light";
    var W, H, cs, cols, rows, mask, atlas, aw;
    function buildAtlas() {
      aw = cs; atlas = document.createElement("canvas"); atlas.width = aw * CHARS.length; atlas.height = aw * 2;
      var a = atlas.getContext("2d"); a.font = Math.round(cs * 1.05) + "px GeistMono, ui-monospace, monospace"; a.textAlign = "center"; a.textBaseline = "middle";
      for (var k = 0; k < CHARS.length; k++) {
        a.fillStyle = light ? "#0A0C12" : "#E8ECF4"; a.fillText(CHARS[k], k * aw + aw / 2, aw / 2);
        a.fillStyle = "#3D97FF"; a.fillText(CHARS[k], k * aw + aw / 2, aw + aw / 2);
      }
    }
    function buildMask() {
      var m = document.createElement("canvas"); m.width = cols; m.height = rows; var c = m.getContext("2d");
      var s = Math.min(cols, rows) * (mode === "x" ? 0.78 : mode === "reel" ? 0.62 : 0.7);
      var ox = (cols - s) / 2 + (mode === "reel" ? cols * 0.0 : 0), oy = (rows - s) / 2;
      c.fillStyle = "#fff";
      X_POLYS.forEach(function (p) { c.beginPath(); for (var k = 0; k < p.pts.length; k += 2) { var px = ox + p.pts[k] / 100 * s, py = oy + p.pts[k + 1] / 100 * s; k ? c.lineTo(px, py) : c.moveTo(px, py); } c.closePath(); c.fill(); });
      var d = c.getImageData(0, 0, cols, rows).data; mask = new Float32Array(cols * rows);
      for (var q = 0; q < cols * rows; q++) mask[q] = d[q * 4 + 3] / 255;
    }
    function resize() {
      var s = sizeCanvas(canvas); W = s.w; H = s.h;
      cs = Math.round((isMobile ? 9 : 11) * DPR);
      cols = Math.ceil(W / cs); rows = Math.ceil(H / cs);
      buildAtlas(); buildMask();
    }
    resize(); window.addEventListener("resize", resize);
    var mx = -1, my = -1;
    canvas.parentElement.addEventListener("pointermove", function (e) { var r = canvas.getBoundingClientRect(); mx = (e.clientX - r.left) / r.width * cols; my = (e.clientY - r.top) / r.height * rows; });
    canvas.parentElement.addEventListener("pointerleave", function () { mx = my = -1; });
    var blobs = []; for (var b = 0; b < 7; b++) blobs.push({ a: Math.random() * 6.28, r: 0.18 + Math.random() * 0.3, s: 0.12 + Math.random() * 0.2, z: 0.12 + Math.random() * 0.16 });
    function draw(t) {
      ctx.clearRect(0, 0, W, H);
      var bc = blobs.map(function (bb) { return [cols * (0.5 + Math.cos(bb.a + t * bb.s) * bb.r * 1.3), rows * (0.5 + Math.sin(bb.a * 1.7 + t * bb.s * 1.3) * bb.r), (bb.z * Math.max(cols, rows)) * (bb.z * Math.max(cols, rows))]; });
      var pulse = 0.65 + 0.35 * Math.sin(t * 1.4);
      for (var y = 0; y < rows; y++) for (var x = 0; x < cols; x++) {
        var v = 0, m = mask[y * cols + x];
        if (mode === "reel" || mode === "wave") {
          for (var k = 0; k < bc.length; k++) { var dx = x - bc[k][0], dy = (y - bc[k][1]) * 1.6; v += Math.exp(-(dx * dx + dy * dy) / bc[k][2]) * 0.75; }
          v += (Math.sin(x * 0.09 + t * 0.8) + Math.cos(y * 0.13 - t * 0.6)) * 0.06 + 0.05;
        } else {
          v = 0.08 + (Math.sin(x * 0.12 + y * 0.08 + t * 1.2) + 1) * 0.06;
        }
        if (mode !== "wave") v = v * (1 - m) + m * (0.55 + 0.45 * pulse * (0.6 + 0.4 * Math.sin(x * 0.3 - t * 3 + y * 0.2)));
        if (mx >= 0) { var ddx = x - mx, ddy = (y - my) * 1.6; v += Math.exp(-(ddx * ddx + ddy * ddy) / 40) * 0.6; }
        if (v < 0.07) continue;
        v = Math.min(1, v);
        var ci = Math.min(CHARS.length - 1, Math.floor(v * CHARS.length));
        var blue = m > 0.5 && mode !== "wave" ? 1 : 0;
        ctx.globalAlpha = 0.25 + 0.75 * v;
        ctx.drawImage(atlas, ci * aw, blue * aw, aw, aw, x * cs, y * cs, cs, cs);
      }
      ctx.globalAlpha = 1;
    }
    var start = function () { animLoop(canvas, draw, isMobile ? 20 : 30); };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { resize(); start(); }); else start();
  }

  document.querySelectorAll("canvas[data-blocks]").forEach(function (c) { try { BlockField(c); } catch (e) { console.warn(e); } });
  document.querySelectorAll("canvas[data-ascii]").forEach(function (c) { try { Ascii(c); } catch (e) { console.warn(e); } });

  /* ---------- Idea node flow ---------- */
  document.querySelectorAll("[data-flow]").forEach(function (flow) {
    var nodes = Array.prototype.slice.call(flow.querySelectorAll(".node"));
    var svg = flow.querySelector("svg.wires"), panelT = flow.querySelector("[data-ftitle]"), panelP = flow.querySelector("[data-ftext]");
    var idx = 0, timer = null, paths = [], pulse = null, pathLoop = null;
    var NS = "http://www.w3.org/2000/svg";
    function center(n) { var b = n.querySelector(".node__box").getBoundingClientRect(), f = flow.getBoundingClientRect(); return { x: b.left - f.left + b.width / 2, y: b.top - f.top + b.height / 2, w: b.width / 2 }; }
    function curve(a, b) {
      if (Math.abs(a.y - b.y) < 4) return "M" + (a.x + a.w) + "," + a.y + " L" + (b.x - b.w) + "," + b.y;
      var mx = (a.x + b.x) / 2; return "M" + (a.x + a.w) + "," + a.y + " C" + (mx + 40) + "," + a.y + " " + (mx - 40) + "," + b.y + " " + (b.x - b.w) + "," + b.y;
    }
    function layout() {
      if (getComputedStyle(svg).display === "none") return;
      svg.innerHTML = ""; paths = [];
      for (var k = 0; k < nodes.length - 1; k++) {
        var a = center(nodes[k]), b = center(nodes[k + 1]), p = document.createElementNS(NS, "path");
        var d = (b.y > a.y + 4 && Math.abs(b.x - a.x) < 30) ? "M" + a.x + "," + (a.y + a.w) + " L" + b.x + "," + (b.y - b.w) : curve(a, b);
        p.setAttribute("d", d); svg.appendChild(p); paths.push(p);
      }
      var g = center(nodes[nodes.length - 1]), dv = center(nodes[3]), loop = document.createElementNS(NS, "path");
      loop.setAttribute("d", "M" + (g.x - g.w) + "," + g.y + " C" + (g.x - 120) + "," + (g.y + 60) + " " + (dv.x + 40) + "," + (g.y + 60) + " " + dv.x + "," + (dv.y + dv.w));
      loop.setAttribute("opacity", ".5"); svg.appendChild(loop); pathLoop = loop;
      pulse = document.createElementNS(NS, "circle"); pulse.setAttribute("r", 4); svg.appendChild(pulse);
      set(idx, true);
    }
    function set(i, silent) {
      idx = i;
      nodes.forEach(function (n, k) { n.classList.toggle("is-active", k === i); n.classList.toggle("is-done", k < i); n.setAttribute("aria-pressed", k === i); });
      paths.forEach(function (p, k) { p.classList.toggle("on", k < i); });
      if (!silent || true) { panelP.style.opacity = 0; setTimeout(function () { panelT.textContent = nodes[i].dataset.title; panelP.textContent = nodes[i].dataset.text; panelP.style.opacity = 1; }, reduce ? 0 : 200); }
    }
    var pt0 = performance.now();
    (function anim(now) {
      if (pulse && paths.length) {
        var p = paths[Math.min(idx, paths.length - 1)], L = p.getTotalLength(), f = ((now - pt0) % 1400) / 1400, pt = p.getPointAtLength(L * f);
        pulse.setAttribute("cx", pt.x); pulse.setAttribute("cy", pt.y);
      }
      if (!reduce) requestAnimationFrame(anim);
    })(pt0);
    function auto() { stop(); if (reduce) return; timer = setInterval(function () { set((idx + 1) % nodes.length); }, 2800); }
    function stop() { if (timer) clearInterval(timer); timer = null; }
    nodes.forEach(function (n, k) { n.addEventListener("click", function () { set(k); stop(); }); n.addEventListener("mouseenter", function () { set(k); stop(); }); n.addEventListener("focus", function () { set(k); stop(); }); });
    flow.addEventListener("mouseleave", auto);
    window.addEventListener("resize", layout);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout); else layout();
    setTimeout(layout, 600);
    set(0);
    new IntersectionObserver(function (e) { if (e[0].isIntersecting) auto(); else stop(); }, { threshold: .25 }).observe(flow);
  });

  /* ---------- Process tabs ---------- */
  document.querySelectorAll("[data-tabs]").forEach(function (wrap) {
    var data = JSON.parse(wrap.querySelector("script[type='application/json']").textContent);
    var tabs = Array.prototype.slice.call(wrap.querySelectorAll(".tab"));
    var swap = wrap.querySelectorAll(".tabpanel__swap");
    var T = wrap.querySelector("[data-t-title]"), P = wrap.querySelector("[data-t-text]"), N = wrap.querySelector("[data-t-n]"), CT = wrap.querySelector("[data-t-card]"), bars = wrap.querySelectorAll(".bar"), chips = wrap.querySelectorAll(".row2 span"), foot = wrap.querySelector("[data-t-foot]");
    var idx = 0, t0 = performance.now(), DUR = 5200, inView = false, paused = false;
    function set(i) {
      idx = i; t0 = performance.now();
      tabs.forEach(function (t, k) { t.classList.toggle("is-active", k === i); t.setAttribute("aria-selected", k === i); t.style.setProperty("--p", k < i ? 1 : 0); });
      swap.forEach(function (s) { s.classList.add("is-out"); });
      setTimeout(function () {
        var d = data[i];
        N.textContent = "Step 0" + (i + 1) + " / 06"; T.textContent = d.title; P.textContent = d.text; CT.textContent = d.card; foot.textContent = d.foot;
        bars.forEach(function (b, k) { b.querySelector("em").textContent = d.bars[k][0]; b.querySelector("i").style.setProperty("--w", d.bars[k][1]); });
        chips.forEach(function (c, k) { c.textContent = d.chips[k]; c.classList.toggle("on", k === d.on); });
        swap.forEach(function (s) { s.classList.remove("is-out"); });
      }, reduce ? 0 : 260);
    }
    tabs.forEach(function (t, k) { t.addEventListener("click", function () { paused = true; set(k); tabs[k].style.setProperty("--p", 1); }); });
    new IntersectionObserver(function (e) { inView = e[0].isIntersecting; if (inView) t0 = performance.now(); }, { threshold: .3 }).observe(wrap);
    (function loop(now) {
      if (inView && !paused && !reduce) {
        var p = (now - t0) / DUR; tabs[idx].style.setProperty("--p", Math.min(1, p));
        if (p >= 1) set((idx + 1) % tabs.length);
      } else if (!inView) t0 = now - ((parseFloat(tabs[idx].style.getPropertyValue("--p")) || 0) * DUR);
      requestAnimationFrame(loop);
    })(t0);
    set(0);
  });

  /* ---------- Work filters ---------- */
  document.querySelectorAll("[data-filters]").forEach(function (bar) {
    var grid = document.querySelector(bar.dataset.filters);
    bar.addEventListener("click", function (e) {
      var b = e.target.closest(".filter"); if (!b) return;
      bar.querySelectorAll(".filter").forEach(function (x) { x.classList.toggle("is-active", x === b); x.setAttribute("aria-pressed", x === b); });
      var cat = b.dataset.cat;
      grid.querySelectorAll("[data-cat]").forEach(function (card) { card.hidden = !(cat === "all" || card.dataset.cat.split("|").indexOf(cat) > -1); });
    });
  });

  /* ---------- Verified contact details ---------- */
  var wa = (CFG.whatsappNumber || "").replace(/[^\d]/g, "");
  if (wa) document.querySelectorAll("[data-wa-pending]").forEach(function (el) { el.hidden = true; });
  if (wa) document.querySelectorAll("[data-wa-row]").forEach(function (el) { el.hidden = false; });
  document.querySelectorAll("[data-whatsapp]").forEach(function (el) {
    if (!wa) { el.hidden = true; return; }
    el.hidden = false; el.href = "https://wa.me/" + wa + "?text=" + encodeURIComponent(CFG.whatsappMessage || "Hello CHAMSX, I would like to discuss a project."); el.target = "_blank"; el.rel = "noopener";
  });
  document.querySelectorAll("[data-email]").forEach(function (el) {
    if (!CFG.email) { el.hidden = true; return; }
    el.hidden = false; var a = el.tagName === "A" ? el : el.querySelector("a"); if (a) { a.href = "mailto:" + CFG.email; if (!a.dataset.keep) a.textContent = CFG.email; }
  });

  /* ---------- Enquiry form (posts to /api/contact, which sends both emails through Resend) ---------- */
  var params = new URLSearchParams(location.search);
  function uid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return "x" + Date.now().toString(36) + Math.random().toString(36).slice(2, 12);
  }
  document.querySelectorAll("form[data-enquiry]").forEach(function (form) {
    var status = form.querySelector(".form__status"), btn = form.querySelector("button[type=submit]"), started = Date.now();
    var submissionId = uid(), busy = false;
    function preset(name, val) { var el = form.querySelector("[name=" + name + "]"); if (el && val && [].some.call(el.options, function (o) { return o.value === val; })) el.value = val; }
    preset("enquiry_type", params.get("type")); preset("service", params.get("service"));
    var endpoint = CFG.formEndpoint || "";
    function show(cls, html) { status.className = "form__status " + cls; status.innerHTML = html; status.setAttribute("role", cls === "is-error" ? "alert" : "status"); }
    function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
    var mailto = CFG.email ? '<a href="mailto:' + esc(CFG.email) + '">' + esc(CFG.email) + "</a>" : "us by email";
    if (!endpoint) { show("is-info", "The enquiry form is being connected. Until then, please email " + mailto + "."); btn.disabled = true; }
    function validate(f) {
      var wrap = f.closest(".field"); if (!wrap) return true;
      var err = wrap.querySelector(".field__error"), v = (f.value || "").trim(), msg = "";
      if (f.required && !v) msg = f.tagName === "SELECT" ? "Please choose an option." : "This field is required.";
      else if (f.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = "Please enter a valid email address, like name@company.com.";
      else if (f.type === "tel" && v && !/^[+()\d\s-]{7,20}$/.test(v)) msg = "Please enter a valid phone number, including the country code.";
      else if (f.name === "name" && v && v.length < 2) msg = "Please enter your full name.";
      else if (f.name === "description" && v && v.length < 20) msg = "Please tell us a little more (at least 20 characters).";
      wrap.classList.toggle("has-error", !!msg); f.setAttribute("aria-invalid", msg ? "true" : "false"); if (err) err.textContent = msg;
      return !msg;
    }
    form.querySelectorAll("input,select,textarea").forEach(function (f) {
      f.addEventListener("blur", function () { if (f.value) validate(f); });
      f.addEventListener("input", function () { if (f.closest(".field.has-error")) validate(f); });
      f.addEventListener("change", function () { if (f.closest(".field.has-error")) validate(f); });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (busy) return;
      var ok = true, first = null;
      form.querySelectorAll(".field input,.field select,.field textarea").forEach(function (f) { if (!validate(f)) { ok = false; first = first || f; } });
      if (!ok) { show("is-error", "Please check the highlighted fields and try again."); first.focus(); return; }
      if (!endpoint) return;
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = typeof v === "string" ? v.trim() : ""; });
      data.submissionId = submissionId; data.elapsedMs = Date.now() - started; data.page = location.pathname;
      busy = true; btn.disabled = true; btn.classList.add("is-loading"); btn.setAttribute("aria-busy", "true");
      show("is-info", "Sending your enquiry…");
      var ctrl = window.AbortController ? new AbortController() : null, timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 20000);
      fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data), signal: ctrl ? ctrl.signal : undefined })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { r: r, j: j }; }); })
        .then(function (res) {
          var j = res.j || {};
          if (res.r.ok && j.ok) {
            form.reset(); submissionId = uid(); started = Date.now();
            var msg = "<b>Thank you. Your enquiry has been received.</b> Your reference is <b>" + esc(j.reference || "") + "</b>. ";
            msg += j.confirmationSent ? "We've sent a confirmation to your email address." : "We'll reply to the email address you provided.";
            show("is-success", msg);
            return;
          }
          if (res.r.status === 400 && j.fields) {
            Object.keys(j.fields).forEach(function (k) { var f = form.querySelector("[name=" + k + "]"); if (!f) return; var w = f.closest(".field"); if (w) { w.classList.add("has-error"); var er = w.querySelector(".field__error"); if (er) er.textContent = j.fields[k]; f.setAttribute("aria-invalid", "true"); } });
            show("is-error", esc(j.message || "Please check the highlighted fields and try again."));
            return;
          }
          if (res.r.status === 429) { show("is-error", "You've sent several enquiries in a short time. Please wait a few minutes and try again, or email " + mailto + "."); return; }
          throw new Error(j.message || "failed");
        })
        .catch(function () { show("is-error", "We couldn't send your enquiry just now. Nothing was submitted. Please try again in a moment, or email " + mailto + " directly."); })
        .finally(function () { clearTimeout(timer); busy = false; btn.disabled = false; btn.classList.remove("is-loading"); btn.removeAttribute("aria-busy"); });
    });
  });

  /* ---------- Services: business-type selector, section index, architecture ---------- */
  document.querySelectorAll("[data-aud]").forEach(function (box) {
    var tabs = [].slice.call(box.querySelectorAll(".aud__tab"));
    function pick(t, focus) {
      tabs.forEach(function (x) { var on = x === t; x.classList.toggle("is-active", on); x.setAttribute("aria-selected", on); x.tabIndex = on ? 0 : -1; var p = document.getElementById(x.getAttribute("aria-controls")); if (p) p.hidden = !on; });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { pick(t); });
      t.addEventListener("keydown", function (e) {
        var k = e.key, n = null;
        if (k === "ArrowRight" || k === "ArrowDown") n = tabs[(i + 1) % tabs.length];
        else if (k === "ArrowLeft" || k === "ArrowUp") n = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (k === "Home") n = tabs[0]; else if (k === "End") n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); pick(n, true); }
      });
    });
    document.querySelectorAll("[data-aud-go]").forEach(function (a) {
      a.addEventListener("click", function () { var t = document.getElementById("aud-t-" + a.dataset.audGo); if (t) pick(t); });
    });
  });
  var spyLinks = [].slice.call(document.querySelectorAll("[data-spy]"));
  if (spyLinks.length) {
    var spyIO = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) spyLinks.forEach(function (a) { a.classList.toggle("is-on", a.dataset.spy === e.target.id); }); });
    }, { rootMargin: "-45% 0px -50% 0px" });
    spyLinks.forEach(function (a) { var t = document.getElementById(a.dataset.spy); if (t) spyIO.observe(t); });
  }
  document.querySelectorAll("[data-arch]").forEach(function (el) {
    new IntersectionObserver(function (en, o) { if (en[0].isIntersecting) { el.classList.add("is-in"); o.disconnect(); } }, { threshold: .25 }).observe(el);
  });
  document.querySelectorAll("[data-art]").forEach(function (el) {
    new IntersectionObserver(function (en, o) { if (en[0].isIntersecting) { el.classList.add("is-in"); o.disconnect(); } }, { threshold: .3 }).observe(el);
  });

  /* ---------- Build Your Idea: the idea grows as you scroll ---------- */
  document.querySelectorAll("[data-iv]").forEach(function (iv) {
    var steps = [].slice.call(document.querySelectorAll("[data-ist]")), dots = [].slice.call(document.querySelectorAll(".ip__dot"));
    var nEl = document.querySelector("[data-iv-n]"), tEl = document.querySelector("[data-iv-t]"), rail = document.querySelector(".ip__rail i");
    var cur = -1;
    function set(i) {
      if (i === cur) return; cur = i;
      iv.dataset.stage = i;
      steps.forEach(function (s, k) { s.classList.toggle("is-on", k === i); s.classList.toggle("is-past", k < i); });
      dots.forEach(function (d, k) { d.classList.toggle("is-on", k <= i); d.setAttribute("aria-current", k === i ? "step" : "false"); });
      if (rail) rail.style.transform = "scaleX(" + (steps.length > 1 ? i / (steps.length - 1) : 1) + ")";
      if (nEl) nEl.textContent = ("0" + (i + 1)).slice(-2);
      if (tEl) tEl.textContent = steps[i].querySelector(".ist__t").textContent;
    }
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) set(+e.target.dataset.ist); });
    }, { rootMargin: "-48% 0px -48% 0px" });
    steps.forEach(function (s) { io.observe(s); });
    dots.forEach(function (d) {
      d.addEventListener("click", function () {
        var t = steps[+d.dataset.go]; if (!t) return;
        var y = t.getBoundingClientRect().top + scrollY - innerHeight / 2 + t.offsetHeight / 2;
        if (window.__lenis) window.__lenis.scrollTo(y); else scrollTo({ top: y, behavior: reduce ? "auto" : "smooth" });
        set(+d.dataset.go);
      });
    });
    set(0);
  });

  /* ---- Signature effects (v2.1) ---- */
  var fine = window.matchMedia("(pointer: fine)").matches;

  // 1. Decode / scramble: mono labels resolve like compiled output when they enter view
  var GL = "01<>/\\{}[]=+*#XACHMS";
  function scramble(el) {
    if (el.dataset.scr) return; el.dataset.scr = "1";
    var txt = el.textContent, len = txt.length, f = 0, total = Math.min(28, 10 + len);
    (function step() {
      var out = "";
      for (var i = 0; i < len; i++) {
        var c = txt[i];
        out += (c === " " || i < (f / total) * len) ? c : GL[(Math.random() * GL.length) | 0];
      }
      el.textContent = out;
      if (++f <= total) requestAnimationFrame(step); else el.textContent = txt;
    })();
  }
  if (!reduce) {
    var scrIO = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { scramble(e.target); scrIO.unobserve(e.target); } }); }, { threshold: .6 });
    document.querySelectorAll(".label, .eco__body small, .row small, [data-scramble]").forEach(function (el) {
      if (el.children.length) { var t = Array.prototype.find.call(el.childNodes, function (n) { return n.nodeType === 3 && n.textContent.trim(); }); if (!t) return; var sp = document.createElement("span"); sp.textContent = t.textContent; el.replaceChild(sp, t); el = sp; }
      scrIO.observe(el);
    });
    if (fine) document.querySelectorAll(".nav a, .menu a, .footer a").forEach(function (a) {
      if (a.children.length) return;
      a.addEventListener("mouseenter", function () { delete a.dataset.scr; scramble(a); });
    });
  }

  // 2. Forward X scroll meter: the rising stroke of the X fills as you read the page
  (function () {
    var m = document.createElement("button");
    m.className = "xmeter"; m.type = "button"; m.setAttribute("aria-label", "Back to top");
    m.innerHTML = '<svg viewBox="0 0 100 100" aria-hidden="true"><defs><clipPath id="xm-c"><rect id="xm-r" x="0" y="0" width="0" height="100"/></clipPath></defs>' +
      '<g class="xmeter__base"><polygon points="4,16 16,4 47,35 35,47"/><polygon points="65,53 96,84 84,96 53,65"/><polygon points="4,84 16,96 80,32 68,20"/><polygon points="52,8 92,8 92,48"/></g>' +
      '<g clip-path="url(#xm-c)"><polygon fill="#0066FF" points="4,16 16,4 47,35 35,47"/><polygon fill="#0066FF" points="65,53 96,84 84,96 53,65"/><polygon fill="#258BFF" points="4,84 16,96 80,32 68,20"/><polygon fill="#258BFF" points="52,8 92,8 92,48"/></g></svg><span class="xmeter__pct">0</span>';
    document.body.appendChild(m);
    var r = m.querySelector("#xm-r"), pct = m.querySelector(".xmeter__pct");
    function upd() {
      var h = document.documentElement.scrollHeight - innerHeight, p = h > 0 ? Math.min(1, Math.max(0, scrollY / h)) : 0;
      r.setAttribute("width", (p * 100).toFixed(1)); pct.textContent = Math.round(p * 100);
      m.classList.toggle("is-on", scrollY > innerHeight * .6); m.classList.toggle("is-done", p > .985);
    }
    addEventListener("scroll", upd, { passive: true }); addEventListener("resize", upd); upd();
    m.addEventListener("click", function () { if (window.__lenis) window.__lenis.scrollTo(0); else scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }); });
  })();

  if (!reduce && fine) {
    // 3. Magnetic buttons
    document.querySelectorAll(".btn").forEach(function (b) {
      b.addEventListener("pointermove", function (e) { var r = b.getBoundingClientRect(); b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * .18).toFixed(1) + "px," + ((e.clientY - r.top - r.height / 2) * .28).toFixed(1) + "px)"; });
      b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    });
    // 4. Blueprint spotlight: a blue grid lights up under the cursor on cards
    document.querySelectorAll(".svc, .ind, .eco, .cap, .why__item, .feat3 > div").forEach(function (c) {
      c.classList.add("spot");
      c.addEventListener("pointermove", function (e) { var r = c.getBoundingClientRect(); c.style.setProperty("--mx", (e.clientX - r.left) + "px"); c.style.setProperty("--my", (e.clientY - r.top) + "px"); });
    });
    // 5. 3D tilt on ecosystem logos and mock screens
    document.querySelectorAll(".eco__logo, .mock").forEach(function (el) {
      el.addEventListener("pointermove", function (e) { var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; el.style.transform = "perspective(900px) rotateX(" + (-y * 6).toFixed(2) + "deg) rotateY(" + (x * 8).toFixed(2) + "deg)"; });
      el.addEventListener("pointerleave", function () { el.style.transform = ""; });
    });
  }

  // 6. Velocity skew on the big marquee/ticker text and section headings (subtle)
  if (!reduce) {
    var sk = document.querySelectorAll("[data-skew], .hero__marquee, .phero h1"), lastY = scrollY, v = 0;
    if (sk.length) animLoop(document.body, function () { var d = scrollY - lastY; lastY = scrollY; v += (Math.max(-40, Math.min(40, d)) - v) * .12; var s = (v * -.06).toFixed(2); sk.forEach(function (el) { el.style.transform = "skewY(" + s + "deg)"; }); }, 60);
  }


  // 7. Forward X: assemble when in view
  var fxIO = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("is-in"); e.target.querySelectorAll(".fx").forEach(function (f) { f.classList.add("is-in"); }); fxIO.unobserve(e.target); } }); }, { threshold: .4 });
  document.querySelectorAll("[data-fx], .fx:not(.loader__x)").forEach(function (el) { if (!el.closest(".loader")) fxIO.observe(el); });

  // 8. Hero light follows the cursor (eased)
  var hero = document.querySelector(".hero"), glow = hero && hero.querySelector(".hero__glow");
  if (glow && !reduce && fine) {
    var gx = 72, gy = 42, tx = 72, ty = 42;
    hero.addEventListener("pointermove", function (e) { var r = hero.getBoundingClientRect(); tx = (e.clientX - r.left) / r.width * 100; ty = (e.clientY - r.top) / r.height * 100; });
    animLoop(glow, function () { gx += (tx - gx) * .08; gy += (ty - gy) * .08; glow.style.setProperty("--gx", gx.toFixed(2) + "%"); glow.style.setProperty("--gy", gy.toFixed(2) + "%"); }, 60);
  }

  // 9. Development journey: scroll-linked progress rail
  document.querySelectorAll(".journey").forEach(function (j) {
    var host = j.closest("section") || j, steps = j.querySelectorAll(".journey__steps span");
    function upd() {
      var r = host.getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight * .85 - r.top) / (r.height * .8)));
      j.style.setProperty("--jp", p.toFixed(3));
      steps.forEach(function (s, k) { s.classList.toggle("on", p >= k / steps.length + .01); });
    }
    addEventListener("scroll", upd, { passive: true }); upd();
  });


  /* ---------- About (v4): scroll stories, X philosophy, 3D X tilt, parallax, cursor ---------- */
  (function () {
    var vh = innerHeight; addEventListener("resize", function () { vh = innerHeight; });
    var mqSticky = window.matchMedia("(min-width: 761px)");
    // Scroll-linked stories: CHAMS letters, how-we-work path, audience journey
    var stories = Array.prototype.map.call(document.querySelectorAll("[data-scrolly]"), function (s) {
      return { el: s, n: +s.getAttribute("data-scrolly"), items: s.querySelectorAll("[data-k]"), nodes: s.querySelectorAll(".abaud__node"), clip: s.querySelector(".abaud__clip"), last: -1 };
    });
    function story() {
      stories.forEach(function (o) {
        var r = o.el.getBoundingClientRect(), sticky = !reduce && mqSticky.matches && r.height > vh * 1.6, p;
        if (sticky) p = Math.min(1, Math.max(0, -r.top / (r.height - vh)));
        else p = Math.min(1, Math.max(0, (vh * 0.62 - r.top) / r.height));
        if (reduce) p = 1;
        o.el.style.setProperty("--p", p.toFixed(4));
        if (o.clip) o.clip.setAttribute("width", (p * 104).toFixed(2));
        if (o.nodes.length) o.nodes.forEach(function (nd, k) { nd.classList.toggle("is-on", p * (o.nodes.length - 1) + 0.02 >= k); });
        if (o.n > 1) {
          var k = Math.min(o.n - 1, Math.floor(p * o.n * 0.999 + (sticky ? 0 : 0.0001)));
          if (k === o.last) return; o.last = k;
          o.items.forEach(function (it) { var i = +it.getAttribute("data-k"); it.classList.toggle("is-on", i === k); it.classList.toggle("is-done", i < k); });
        }
      });
    }
    if (stories.length) { story(); addEventListener("scroll", story, { passive: true }); addEventListener("resize", story); }

    // The X philosophy: six interactive points around the X
    document.querySelectorAll("[data-xphil]").forEach(function (root) {
      var pts = root.querySelectorAll(".abx__pt"), items = root.querySelectorAll(".abx__item"), rays = root.querySelectorAll(".abx__ray"), core = root.querySelector(".abx__core");
      var cur = 0, user = false, timer = null, visible = false;
      function set(k) {
        cur = k;
        pts.forEach(function (b, i) { b.setAttribute("aria-pressed", i === k ? "true" : "false"); });
        items.forEach(function (it, i) { it.classList.toggle("is-on", i === k); });
        rays.forEach(function (ry, i) { ry.classList.toggle("is-on", i === k); });
        if (core) { core.classList.remove("is-pulse"); void core.offsetWidth; core.classList.add("is-pulse"); setTimeout(function () { core.classList.remove("is-pulse"); }, 600); }
      }
      pts.forEach(function (b, i) {
        b.addEventListener("click", function () { user = true; set(i); });
        b.addEventListener("keydown", function (e) {
          if (e.key === "ArrowRight" || e.key === "ArrowDown") { e.preventDefault(); user = true; set((i + 1) % pts.length); pts[(i + 1) % pts.length].focus(); }
          if (e.key === "ArrowLeft" || e.key === "ArrowUp") { e.preventDefault(); user = true; var j = (i + pts.length - 1) % pts.length; set(j); pts[j].focus(); }
        });
      });
      root.addEventListener("pointerenter", function () { user = true; });
      set(0);
      if (!reduce && "IntersectionObserver" in window) {
        new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }, { threshold: .35 }).observe(root);
        timer = setInterval(function () { if (visible && !user && getComputedStyle(pts[0]).display !== "none") set((cur + 1) % pts.length); }, 4200);
      }
    });

    // 3D X: follows the pointer with easing; gentle idle sway otherwise
    document.querySelectorAll("[data-ox-tilt]").forEach(function (host) {
      var obj = host.querySelector(".ox3d__obj"); if (!obj) return;
      var zone = host.closest("section") || host, tx = 0, ty = 0, x = 0, y = 0;
      var bx = parseFloat(getComputedStyle(obj).getPropertyValue("--rx")) || 10, by = parseFloat(getComputedStyle(obj).getPropertyValue("--ry")) || -20;
      if (reduce) return;
      obj.style.transition = "none";
      if (fine) zone.addEventListener("pointermove", function (e) { var r = zone.getBoundingClientRect(); tx = ((e.clientX - r.left) / r.width - .5) * 2; ty = ((e.clientY - r.top) / r.height - .5) * 2; });
      zone.addEventListener("pointerleave", function () { tx = 0; ty = 0; });
      animLoop(host, function (s) {
        x += (tx - x) * .06; y += (ty - y) * .06;
        obj.style.setProperty("--rx", (bx - y * 12 + Math.sin(s * .7) * 2).toFixed(2) + "deg");
        obj.style.setProperty("--ry", (by + x * 22 + Math.cos(s * .5) * 3).toFixed(2) + "deg");
      }, 60);
    });

    // Subtle parallax
    if (!reduce) {
      var par = Array.prototype.slice.call(document.querySelectorAll("[data-par]"));
      if (par.length) {
        var parUpd = function () {
          par.forEach(function (el) {
            var r = el.getBoundingClientRect(); if (r.bottom < -200 || r.top > vh + 200) return;
            var d = (r.top + r.height / 2 - vh / 2) * parseFloat(el.getAttribute("data-par"));
            el.style.translate = "0 " + d.toFixed(1) + "px";
          });
        };
        parUpd(); addEventListener("scroll", parUpd, { passive: true });
      }
    }

    // Small electric-blue cursor on the About page (desktop, motion allowed)
    if (document.querySelector("[data-cursor-page]") && fine && !reduce) {
      var c = document.createElement("div"); c.className = "cur"; c.setAttribute("aria-hidden", "true"); document.body.appendChild(c);
      var cx = -100, cy = -100, px = -100, py = -100;
      addEventListener("pointermove", function (e) { px = e.clientX; py = e.clientY; c.classList.add("is-on"); c.classList.toggle("is-big", !!(e.target.closest && e.target.closest("a,button,[role=button]"))); }, { passive: true });
      document.addEventListener("pointerleave", function () { c.classList.remove("is-on"); });
      (function loop() { cx += (px - cx) * .22; cy += (py - cy) * .22; c.style.transform = "translate(" + cx.toFixed(1) + "px," + cy.toFixed(1) + "px)"; requestAnimationFrame(loop); })();
    }
  })();


  /* ---------- Services (v4): visual loops, pointer response, accordion ---------- */
  (function () {
    function whenVisible(el, cb) { var v = false; if ("IntersectionObserver" in window) new IntersectionObserver(function (en) { v = en[0].isIntersecting; }, { threshold: .25 }).observe(el); return function () { return v && !document.hidden; }; }
    // Web: desktop layout and phone take turns, unless the visitor is hovering
    if (!reduce) document.querySelectorAll("[data-cycle]").forEach(function (el) {
      var vis = whenVisible(el), host = el.closest(".sv") || el, hov = false;
      host.addEventListener("pointerenter", function () { hov = true; }); host.addEventListener("pointerleave", function () { hov = false; });
      setInterval(function () { if (vis() && !hov) el.classList.toggle("is-alt"); }, +el.getAttribute("data-cycle") || 4000);
    });
    // AI network: leans toward the pointer
    if (!reduce && fine) document.querySelectorAll("[data-pointer]").forEach(function (el) {
      var host = el.closest(".sv") || el;
      host.addEventListener("pointermove", function (e) { var r = el.getBoundingClientRect(); el.style.setProperty("--mx", (((e.clientX - r.left) / r.width - .5) * 2).toFixed(2)); el.style.setProperty("--my", (((e.clientY - r.top) / r.height - .5) * 2).toFixed(2)); });
      host.addEventListener("pointerleave", function () { el.style.setProperty("--mx", 0); el.style.setProperty("--my", 0); });
    });
    // Data: the dashboard refreshes while in view
    if (!reduce) document.querySelectorAll("[data-update]").forEach(function (el) {
      var vis = whenVisible(el), bars = el.querySelectorAll(".vda__bar");
      setInterval(function () {
        if (!vis()) return;
        bars.forEach(function (b) { b.style.setProperty("--h", (.25 + Math.random() * .7).toFixed(2)); });
        el.style.setProperty("--ring", (.15 + Math.random() * .45).toFixed(2));
      }, 2600);
    });
    // Hero system: six elements drift with the pointer; the nearest connection lights up
    document.querySelectorAll("[data-svh]").forEach(function (root) {
      var nodes = root.querySelectorAll(".svh__n"), lines = root.querySelectorAll(".svh__l"), zone = root.closest("section") || root;
      function light(k) { nodes.forEach(function (n, i) { n.classList.toggle("is-on", i === k); }); lines.forEach(function (l, i) { l.classList.toggle("is-on", i === k); }); }
      nodes.forEach(function (n, i) { n.addEventListener("focus", function () { light(i); }); n.addEventListener("pointerenter", function () { light(i); }); });
      if (reduce || !fine) return;
      zone.addEventListener("pointermove", function (e) {
        var r = root.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2, dx = e.clientX - cx, dy = e.clientY - cy;
        var ang = Math.atan2(dy, dx) * 180 / Math.PI + 90; if (ang < 0) ang += 360;
        light(Math.round(ang / 60) % 6);
        nodes.forEach(function (n, i) { var d = 6 + (i % 3) * 3; n.style.setProperty("--px", (dx / r.width * d).toFixed(1) + "px"); n.style.setProperty("--py", (dy / r.height * d).toFixed(1) + "px"); });
      });
      zone.addEventListener("pointerleave", function () { light(-1); nodes.forEach(function (n) { n.style.setProperty("--px", "0px"); n.style.setProperty("--py", "0px"); }); });
    });
    // Ideas: caption follows the stage of the idea
    var cap = document.querySelector("[data-sid-cap]");
    if (cap) {
      var words = ["An idea", "It expands", "Possibilities branch out", "A connected system", "A real digital possibility"], last = -1;
      var host = cap.closest("[data-scrolly]");
      addEventListener("scroll", function () { var on = host.querySelector(".sid__g.is-on"); var k = on ? +on.getAttribute("data-k") : 0; if (k !== last) { last = k; cap.textContent = words[k]; } }, { passive: true });
    }
    // Services rail: the active service lights up; the line follows the scroll
    document.querySelectorAll("[data-svrail]").forEach(function (wrap) {
      var links = wrap.querySelectorAll(".svs__rail a"), secs = wrap.querySelectorAll(".sv"), cur = -1;
      function upd() {
        var r = wrap.getBoundingClientRect(), mid = innerHeight * .5, k = 0;
        wrap.style.setProperty("--p", Math.min(1, Math.max(0, (mid - r.top) / r.height)).toFixed(4));
        secs.forEach(function (s, i) { if (s.getBoundingClientRect().top < mid) k = i; });
        if (k === cur) return; cur = k;
        links.forEach(function (a, i) { a.classList.toggle("is-on", i === k); a.classList.toggle("is-done", i < k); if (i === k) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
      }
      upd(); addEventListener("scroll", upd, { passive: true }); addEventListener("resize", upd);
    });
    // FAQ accordion: one open at a time, keyboard friendly
    document.querySelectorAll("[data-acc]").forEach(function (acc) {
      var qs = Array.prototype.slice.call(acc.querySelectorAll(".acc__q"));
      function set(q, open) { q.setAttribute("aria-expanded", open ? "true" : "false"); q.closest(".acc__it").classList.toggle("is-open", open); }
      qs.forEach(function (q, i) {
        q.addEventListener("click", function () { var open = q.getAttribute("aria-expanded") !== "true"; qs.forEach(function (o) { set(o, false); }); set(q, open); });
        q.addEventListener("keydown", function (e) {
          var j = null;
          if (e.key === "ArrowDown") j = (i + 1) % qs.length; else if (e.key === "ArrowUp") j = (i + qs.length - 1) % qs.length; else if (e.key === "Home") j = 0; else if (e.key === "End") j = qs.length - 1;
          if (j !== null) { e.preventDefault(); qs[j].focus(); }
        });
      });
    });
  })();

  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
