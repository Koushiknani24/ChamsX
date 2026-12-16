/* CHAMSX Innovation page: GSAP + ScrollTrigger motion language, lazy Three.js hero,
   cursor, interactive cards, journey, research network and manuscript. Loaded only on innovation.html. */
(function () {
  "use strict";
  var page = document.querySelector(".inv"); if (!page) return;
  var root = document.documentElement, body = document.body;
  var mqReduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var reduce = mqReduce.matches;
  var fine = window.matchMedia("(hover:hover) and (pointer:fine)").matches;
  var mobile = window.matchMedia("(max-width:760px)").matches;
  var gsap = window.gsap, ST = window.ScrollTrigger, Split = window.SplitText;
  var hasG = !!(gsap && ST);
  if (hasG) { gsap.registerPlugin(ST); if (Split) gsap.registerPlugin(Split); }
  if (hasG && window.__lenis && window.__lenis.on) window.__lenis.on("scroll", ST.update);

  /* ---------- Entrance (CSS-driven so it can never get stuck) ---------- */
  var introOn = root.classList.contains("inv-in");
  if (introOn) {
    try { sessionStorage.setItem("cx-inv", "1"); } catch (e) {}
    setTimeout(function () { var el = page.querySelector(".inv-intro"); if (el) el.remove(); root.classList.remove("inv-in"); }, 1700);
  }
  function whenReady(cb) {
    var wait = introOn ? 880 : 0;
    function go() { setTimeout(cb, wait); }
    if (body.classList.contains("is-ready")) return go();
    var done = false, mo = new MutationObserver(function () { if (!done && body.classList.contains("is-ready")) { done = true; mo.disconnect(); go(); } });
    mo.observe(body, { attributes: true, attributeFilter: ["class"] });
    setTimeout(function () { if (!done) { done = true; mo.disconnect(); go(); } }, 4000);
  }

  /* ---------- Journey: expandable stages (works without GSAP) ---------- */
  page.querySelectorAll(".ivj__more").forEach(function (b) {
    b.addEventListener("click", function () {
      var open = b.getAttribute("aria-expanded") !== "true";
      b.setAttribute("aria-expanded", String(open));
      b.closest(".ivj__st").classList.toggle("is-open", open);
      if (hasG) setTimeout(function () { ST.refresh(); }, 560);
    });
  });

  /* ---------- Research network: focus a node (works without GSAP) ---------- */
  var net = page.querySelector("[data-ivn]"), setNode = function () {};
  if (net) {
    var nodes = [].slice.call(net.querySelectorAll(".ivn__n")), cap = net.querySelector("[data-ivn-cap]");
    var parts = net.querySelectorAll("[data-a],[data-k]");
    var cur = 0, hold = false, netVisible = false;
    setNode = function (i) {
      cur = i; var k = nodes[i].getAttribute("data-k");
      nodes.forEach(function (n, j) { n.classList.toggle("is-act", j === i); n.setAttribute("aria-pressed", String(j === i)); });
      parts.forEach(function (p) {
        var on = p.getAttribute("data-k") === k || p.getAttribute("data-a") === k || p.getAttribute("data-b") === k;
        p.classList.toggle("is-act", on);
      });
      if (cap) cap.textContent = nodes[i].getAttribute("data-cap");
    };
    nodes.forEach(function (n, i) {
      n.addEventListener("click", function () { setNode(i); });
      n.addEventListener("pointerenter", function () { hold = true; setNode(i); });
      n.addEventListener("pointerleave", function () { hold = false; });
      n.addEventListener("focus", function () { hold = true; setNode(i); });
      n.addEventListener("blur", function () { hold = false; });
      n.addEventListener("keydown", function (e) {
        var d = e.key === "ArrowRight" || e.key === "ArrowDown" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowUp" ? -1 : 0;
        if (d) { e.preventDefault(); nodes[(i + d + nodes.length) % nodes.length].focus(); }
      });
    });
    setNode(0);
    if ("IntersectionObserver" in window) new IntersectionObserver(function (en) { netVisible = en[0].isIntersecting; net.classList.toggle("is-live", netVisible); }, { threshold: 0.2 }).observe(net);
    if (!reduce) setInterval(function () { if (netVisible && !hold && !document.hidden) setNode((cur + 1) % nodes.length); }, 3400);
  }

  /* ---------- Manuscript: live highlights while visible ---------- */
  var paper = page.querySelector("[data-ivp]");
  if (paper && "IntersectionObserver" in window) new IntersectionObserver(function (en) { paper.classList.toggle("is-live", en[0].isIntersecting); }, { threshold: 0.25 }).observe(paper);

  /* ---------- Research collaboration 02: compare models (works without GSAP) ---------- */
  var ivr = page.querySelector("[data-ivr-vis]");
  if (ivr) {
    var tabs = [].slice.call(ivr.querySelectorAll(".ivr__tab")), bars = ivr.querySelectorAll(".ivr__shap i");
    var mi = 0, ivrHold = false, ivrVisible = false;
    var setModel = function (i) {
      mi = i; var m = tabs[i].getAttribute("data-model"); ivr.setAttribute("data-model", m);
      tabs.forEach(function (t, j) { t.classList.toggle("is-on", j === i); t.setAttribute("aria-pressed", String(j === i)); });
      bars.forEach(function (b) { var v = parseFloat(b.getAttribute("data-" + m)) || 0; b.style.transform = "scaleX(" + v + ")"; b.classList.toggle("is-neg", v < 0); });
    };
    tabs.forEach(function (t, i) { t.addEventListener("click", function () { setModel(i); ivrHold = true; }); });
    ivr.addEventListener("pointerenter", function () { ivrHold = true; });
    ivr.addEventListener("pointerleave", function () { ivrHold = false; });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (en) { ivrVisible = en[0].isIntersecting; }, { threshold: 0.3 }).observe(ivr);
    if (!reduce) setInterval(function () { if (ivrVisible && !ivrHold && !document.hidden) setModel((mi + 1) % tabs.length); }, 3600);
  }

  /* ---------- Lazy WebGL hero ---------- */
  var heroApi = null;
  function loadHero() {
    var host = page.querySelector("[data-inv-hero]"); if (!host || reduce) return;
    var canvas = host.querySelector("canvas"), ok = false;
    try { var t = document.createElement("canvas"); ok = !!(window.WebGLRenderingContext && (t.getContext("webgl2") || t.getContext("webgl"))); } catch (e) {}
    if (!ok || (navigator.connection && navigator.connection.saveData)) return;
    var started = false;
    var io = new IntersectionObserver(function (en) {
      if (!en[0].isIntersecting || started) return; started = true; io.disconnect();
      var s = document.createElement("script"); s.src = "assets/js/inv-hero.min.js"; s.async = true;
      s.onload = function () {
        if (!window.CXInvHero) return;
        try { heroApi = window.CXInvHero.init(canvas, { mobile: mobile, onLost: function () { host.classList.remove("is-3d"); } }); } catch (e) { heroApi = null; }
        if (!heroApi) return;
        host.classList.add("is-3d");
        if (hasG) ST.create({ trigger: ".ivh", start: "top top", end: "bottom top", scrub: true, onUpdate: function (self) { heroApi.setScroll(self.progress); } });
      };
      document.head.appendChild(s);
    }, { rootMargin: "200px" });
    io.observe(host);
  }

  /* ---------- Cursor follower, labels and magnetic CTAs (desktop only) ---------- */
  function cursor() {
    if (!fine || reduce || !hasG) return;
    var c = document.createElement("div"); c.className = "ivcur"; c.setAttribute("aria-hidden", "true");
    c.innerHTML = '<span class="ivcur__ring"></span><span class="ivcur__t"></span>'; body.appendChild(c);
    var tx = c.querySelector(".ivcur__t");
    var xTo = gsap.quickTo(c, "x", { duration: 0.45, ease: "power3" }), yTo = gsap.quickTo(c, "y", { duration: 0.45, ease: "power3" });
    window.addEventListener("pointermove", function (e) {
      xTo(e.clientX); yTo(e.clientY); c.classList.add("is-on");
      var t = e.target.closest && e.target.closest("a,button,[data-cursor-label]");
      var lbl = t && t.closest(".inv") ? t.getAttribute("data-cursor-label") || "" : "";
      c.classList.toggle("is-big", !!t); c.classList.toggle("has-t", !!lbl); if (lbl && tx.textContent !== lbl) tx.textContent = lbl;
    }, { passive: true });
    document.addEventListener("pointerleave", function () { c.classList.remove("is-on"); });
    page.querySelectorAll("[data-magnetic]").forEach(function (b) {
      var bx = gsap.quickTo(b, "x", { duration: 0.5, ease: "power3" }), by = gsap.quickTo(b, "y", { duration: 0.5, ease: "power3" });
      b.addEventListener("pointermove", function (e) { var r = b.getBoundingClientRect(); bx((e.clientX - r.left - r.width / 2) * 0.22); by((e.clientY - r.top - r.height / 2) * 0.35); });
      b.addEventListener("pointerleave", function () { gsap.to(b, { x: 0, y: 0, duration: 0.8, ease: "elastic.out(1,0.45)", overwrite: true }); });
    });
  }

  /* ---------- Card tilt + light that follows the pointer ---------- */
  function cards() {
    var list = page.querySelectorAll("[data-ivc]");
    if (fine && !reduce && hasG) list.forEach(function (card) {
      var inn = card.querySelector(".ivc__in");
      gsap.set(inn, { transformPerspective: 900 });
      var rx = gsap.quickTo(inn, "rotationX", { duration: 0.6, ease: "power3" }), ry = gsap.quickTo(inn, "rotationY", { duration: 0.6, ease: "power3" });
      card.addEventListener("pointermove", function (e) {
        var r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        rx((0.5 - y) * 9); ry((x - 0.5) * 11);
        inn.style.setProperty("--mx", (x * 100).toFixed(1) + "%"); inn.style.setProperty("--my", (y * 100).toFixed(1) + "%");
      });
      card.addEventListener("pointerleave", function () { rx(0); ry(0); });
    });
  }

  /* ---------- Motion language (GSAP, only when motion is allowed) ---------- */
  function splitWords(el, extra) {
    if (!Split) return null;
    return new Split(el, Object.assign({ type: "lines,words", mask: "lines", linesClass: "ivw-l", wordsClass: "ivw" }, extra || {}));
  }
  function motion() {
    var mm = gsap.matchMedia();
    mm.add("(prefers-reduced-motion: no-preference)", function () {
      root.classList.add("inv-motion");
      var bg = page.querySelector(".inv-bg");

      // Labels: a gold line draws, then the characters arrive
      function labelTl(lab) {
        var tl = gsap.timeline();
        tl.from(lab.querySelector(".inv-line"), { scaleX: 0, transformOrigin: "left center", duration: 0.7, ease: "power3.inOut" });
        var span = lab.querySelector("[data-inv-chars]");
        if (Split && span) { var s = new Split(span, { type: "chars", charsClass: "ivch" }); tl.from(s.chars, { opacity: 0, y: 8, duration: 0.5, stagger: 0.022, ease: "power2.out" }, 0.25); }
        return tl;
      }

      // Hero sequence, played once the page is ready
      var hero = gsap.timeline({ paused: true });
      var hl = page.querySelector(".ivh [data-inv-label]"); if (hl) hero.add(labelTl(hl), 0);
      var h1 = page.querySelector("[data-inv-h1]"), sp = h1 && splitWords(h1);
      if (sp) hero.from(sp.words, { yPercent: 115, opacity: 0, filter: "blur(10px)", duration: 1.15, ease: "power4.out", stagger: 0.075 }, 0.1);
      hero.from(page.querySelectorAll(".ivh [data-inv-in]"), { y: 24, opacity: 0, duration: 0.9, ease: "power3.out", stagger: 0.1 }, 0.55);
      hero.from(".ivh__flow li", { opacity: 0, x: -10, duration: 0.5, stagger: 0.07, ease: "power2.out" }, 0.9);
      hero.from(".ivh__vis", { opacity: 0, scale: 0.94, duration: 1.4, ease: "power3.out" }, 0.2);
      hero.from(".ivh__c, .ivh__tag", { opacity: 0, duration: 0.8, stagger: 0.1 }, 1);
      whenReady(function () { hero.play(); });

      // Section labels and headings
      page.querySelectorAll("section:not(.ivh) [data-inv-label]").forEach(function (lab) {
        var tl = labelTl(lab); tl.pause();
        ST.create({ trigger: lab, start: "top 88%", once: true, onEnter: function () { tl.play(); } });
      });
      page.querySelectorAll("[data-inv-head]").forEach(function (h) {
        var s = splitWords(h); if (!s) return;
        gsap.from(s.words, { yPercent: 110, opacity: 0, filter: "blur(6px)", duration: 1, ease: "power4.out", stagger: 0.06,
          scrollTrigger: { trigger: h, start: "top 86%", once: true } });
      });
      // Supporting copy
      var fades = gsap.utils.toArray("[data-inv-fade]");
      gsap.set(fades, { y: 28, opacity: 0 });
      ST.batch(fades, { start: "top 90%", once: true, onEnter: function (b) { gsap.to(b, { y: 0, opacity: 1, duration: 0.9, ease: "power3.out", stagger: 0.1, overwrite: true }); } });

      // Statement: words light up as you read
      var st = page.querySelector("[data-inv-scrub]");
      if (st && Split) {
        var ss = new Split(st, { type: "words", wordsClass: "ivsw" });
        gsap.fromTo(ss.words, { opacity: 0.14 }, { opacity: 1, ease: "none", stagger: 0.05,
          scrollTrigger: { trigger: st, start: "top 80%", end: "bottom 45%", scrub: 0.6 } });
      }

      // Background tone follows the story
      page.querySelectorAll("[data-tone]").forEach(function (sec) {
        ST.create({ trigger: sec, start: "top 55%", end: "bottom 55%", onToggle: function (self) {
          if (self.isActive) gsap.to(bg, { backgroundColor: sec.getAttribute("data-tone"), duration: 1.2, ease: "power2.out", overwrite: "auto" });
        } });
      });
      gsap.to(".inv-bg__glow", { yPercent: 60, ease: "none", scrollTrigger: { trigger: page, start: "top top", end: "bottom bottom", scrub: true } });

      // Cards enter in sequence with depth
      var cardEls = gsap.utils.toArray("[data-ivc]");
      gsap.set(cardEls, { y: 60, opacity: 0, rotationX: 12, transformPerspective: 1000, transformOrigin: "50% 0%" });
      ST.batch(cardEls, { start: "top 90%", once: true, onEnter: function (b) {
        gsap.to(b, { y: 0, opacity: 1, rotationX: 0, duration: 1.1, ease: "power3.out", stagger: 0.09, overwrite: true });
        b.forEach(function (c) { c.classList.add("is-in"); });
      } });

      // Journey: the line draws with scroll, stages light up as it reaches them
      gsap.fromTo(".ivj__fill", { scaleY: 0 }, { scaleY: 1, ease: "none", scrollTrigger: { trigger: ".ivj__list", start: "top 62%", end: "bottom 62%", scrub: 0.4 } });
      gsap.utils.toArray(".ivj__st").forEach(function (s) {
        ST.create({ trigger: s, start: "top 62%", onEnter: function () { s.classList.add("is-on"); }, onLeaveBack: function () { s.classList.remove("is-on"); } });
        var art = s.querySelector(".ivj__art svg");
        gsap.fromTo(art, { rotation: -5, y: 26 }, { rotation: 4, y: -18, ease: "none", scrollTrigger: { trigger: s, start: "top bottom", end: "bottom top", scrub: true } });
      });

      // Network: frame opens, links draw, nodes appear; the far layer drifts slower
      if (net) {
        var frame = net.querySelector(".ivn__frame");
        var ntl = gsap.timeline({ scrollTrigger: { trigger: net, start: "top 78%", once: true } });
        ntl.fromTo(frame, { clipPath: "inset(16% 12% 16% 12%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 1.3, ease: "power3.inOut" })
           .fromTo(net.querySelectorAll(".ivn__e"), { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 1.2, stagger: 0.08, ease: "power2.out" }, 0.4)
           .from(net.querySelectorAll(".ivn__nd, .ivn__fd"), { opacity: 0, duration: 0.8, stagger: { each: 0.01, from: "random" } }, 0.4)
           .from(net.querySelectorAll(".ivn__n"), { opacity: 0, scale: 0.6, duration: 0.8, stagger: 0.1, ease: "back.out(1.6)" }, 0.7);
        gsap.fromTo(net.querySelector(".ivn__far"), { yPercent: -6 }, { yPercent: 6, ease: "none", scrollTrigger: { trigger: net, start: "top bottom", end: "bottom top", scrub: true } });
      }

      // Manuscript: clip reveal with a gentle scale, then the sheets fan apart as you scroll
      if (paper) {
        gsap.fromTo(paper, { clipPath: "inset(18% 14% 18% 14%)", scale: 1.08 }, { clipPath: "inset(0% 0% 0% 0%)", scale: 1, duration: 1.4, ease: "power3.inOut",
          scrollTrigger: { trigger: paper, start: "top 80%", once: true } });
        var sh = paper.querySelectorAll("[data-ivp-sheet]");
        var fan = gsap.timeline({ scrollTrigger: { trigger: ".ivp", start: "top 75%", end: "center 40%", scrub: 0.6 } });
        fan.fromTo(sh[1], { x: 0, y: 0, rotation: 0 }, { x: mobile ? -22 : -54, y: mobile ? -16 : -34, rotation: -5, ease: "none" }, 0)
           .fromTo(sh[2], { x: 0, y: 0, rotation: 0 }, { x: mobile ? -40 : -100, y: mobile ? -30 : -64, rotation: -9, ease: "none" }, 0);
        gsap.from(paper.querySelectorAll(".ivp__sheet--1 .ivp__ln"), { scaleX: 0, transformOrigin: "left center", duration: 0.9, stagger: 0.06, ease: "power2.out",
          scrollTrigger: { trigger: paper, start: "top 65%", once: true } });
      }

      // Research collaboration 02: the panel rises in, points populate the plot, impact bars grow
      if (ivr) {
        var rtl = gsap.timeline({ scrollTrigger: { trigger: ivr, start: "top 80%", once: true } });
        rtl.fromTo(ivr, { clipPath: "inset(0% 0% 100% 0%)", y: 40 }, { clipPath: "inset(0% 0% 0% 0%)", y: 0, duration: 1.2, ease: "power3.inOut", clearProps: "clipPath,transform" })
           .from(ivr.querySelectorAll(".ivr__pt"), { scale: 0, opacity: 0, duration: 0.5, stagger: { each: 0.012, from: "random" }, ease: "back.out(2)" }, 0.6)
           .from(ivr.querySelectorAll(".ivr__shap b"), { scaleX: 0, transformOrigin: "50% 50%", duration: 0.8, stagger: 0.06, ease: "power3.out" }, 0.8)
           .from(ivr.querySelectorAll(".ivr__tab"), { opacity: 0, y: 8, duration: 0.5, stagger: 0.06 }, 0.5);
        gsap.from(page.querySelectorAll(".ivr__hl li"), { opacity: 0, x: -14, duration: 0.6, stagger: 0.07, ease: "power2.out", scrollTrigger: { trigger: ".ivr__hl", start: "top 88%", once: true } });
      }

      // Final CTA: rings open around the heading
      gsap.fromTo(".ivend__rings span", { scale: 0.55, opacity: 0 }, { scale: 1, opacity: 1, stagger: 0.12, ease: "none",
        scrollTrigger: { trigger: ".ivend", start: "top 85%", end: "center 55%", scrub: 0.8 } });

      return function () { root.classList.remove("inv-motion"); };
    });
  }

  // Start-up
  if (hasG && !reduce) motion();
  whenReady(loadHero);
  cursor();
  cards();
  if (hasG) window.addEventListener("load", function () { ST.refresh(); });
})();
