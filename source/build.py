"""CHAMSX static site generator (v2, Armory-inspired). Usage: python3 build.py <site_dir> [<cms_dir>]"""
import os, sys, json, html, csv, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *
from iso import SERVICE_ART, small as iso_small

OUT = sys.argv[1]
E = html.escape

def ic(name): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'
CHEV = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3l5 5-5 5"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DCHEV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l6 6-6 6M12 6l6 6-6 6"/></svg>'
EXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'
LI = '<svg viewBox="0 0 24 24" aria-hidden="true" style="width:14px;height:14px;fill:currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4V21H3V9.5Zm6.5 0h3.8v1.6h.06c.53-1 1.830-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.1c0-1.22-.02-2.79-1.7-2.79-1.7 0-1.96 1.33-1.96 2.7V21h-4V9.5Z"/></svg>'
def FX(cls="", label=None):
    a = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return (f'<svg class="fx {cls}" viewBox="0 0 100 100"{a}>'
            '<g class="fx__a"><polygon fill="#0066FF" points="4,16 16,4 47,35 35,47"/><polygon fill="#0066FF" points="65,53 96,84 84,96 53,65"/></g>'
            '<g class="fx__b"><polygon fill="#258BFF" points="4,84 16,96 80,32 68,20"/><polygon fill="#258BFF" points="52,8 92,8 92,48"/></g></svg>')
def fx_divider(t):
    return f'<div class="container"><div class="fx-div" data-fx><span class="fx-div__l"></span>{FX("fx--sm")}<span class="fx-div__t">{E(t)}</span><span class="fx-div__l"></span></div></div>'
XPOLY = '<polygon fill="#0066FF" points="4,16 16,4 47,35 35,47"/><polygon fill="#0066FF" points="65,53 96,84 84,96 53,65"/><polygon fill="#258BFF" points="4,84 16,96 80,32 68,20"/><polygon fill="#258BFF" points="52,8 92,8 92,48"/>'

def btn(label, href, kind="", extra=""):
    cls = "btn" + (f" btn--{kind}" if kind else "")
    return f'<a class="{cls}" href="{href}"{extra}><span class="btn__icon">{CHEV}{CHEV}</span><span class="btn__label">{E(label)}</span></a>'
def label(t): return f'<p class="label">{E(t)}</p>'

NAV = [("Home","index.html"),("Services","services.html"),("Industries","industries.html"),("Our Work","work.html"),("About Us","about.html"),("Let's Build Your Idea","build-your-idea.html"),("Contact","contact.html")]
SEARCH = '<meta name="claude:search" content="A dark, premium multi-page company website for CHAMSX, an AI-first software development company. Visitors browse services, industries, demo projects, a founder profile and a project enquiry form. Isometric block-field hero, ASCII art animations, mono labels and electric-blue Forward X logo, similar to a modern AI agency template.">\n'

def head(title, desc, path, lds=None, og_type="website"):
    url = SITE_URL + "/" + ("" if path == "index.html" else path)
    full = title if title.startswith("CHAMSX") else f"{title} | CHAMSX"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>\n' for b in (lds or []))
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full)}</title>
{SEARCH if path == "index.html" else ""}<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#080A10">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="CHAMSX">
<meta property="og:title" content="{E(full)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE_URL}/assets/brand/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="CHAMSX: Build. Automate. Grow.">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(full)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{SITE_URL}/assets/brand/og-image.png">
<link rel="icon" href="assets/brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png"><link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/inter-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/geist-mono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<script>try{{if(sessionStorage.getItem("cx-l")||matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("no-loader")}}catch(e){{}}</script>
{ld}<script src="assets/js/config.js"></script>
<script src="assets/vendor/lenis.min.js" defer></script>
<script src="assets/js/main.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<div class="loader" aria-hidden="true">{FX("loader__x")}<span class="loader__brand">CHAMSX / BUILD. AUTOMATE. GROW.</span><span class="loader__count">000</span><span class="loader__bar"></span></div>
<div class="wipe" aria-hidden="true"></div>
<div class="grain" aria-hidden="true"></div>
<div class="guides" aria-hidden="true"><div class="container"><span></span><span></span><span></span><span></span></div></div>
'''

def header(current):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{E(t)}</a>' for t, h in NAV)
    mlinks = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}><small>0{n+1}</small><span>{E(t)}</span></a>' for n, (t, h) in enumerate(NAV))
    return f'''<header class="header">
  <div class="container header__inner">
    <a href="index.html" class="logo" aria-label="CHAMSX home"><img src="assets/brand/chamsx-logo-primary.svg" alt="CHAMSX" width="150" height="23"></a>
    <nav class="nav" aria-label="Main">{links}</nav>
    <div class="header__right">{btn("Let's Talk","contact.html","blue")}<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></div>
  </div>
</header>
<div class="menu" id="menu" inert>
  <div class="menu__left"><canvas data-ascii="x" data-when="menu" aria-hidden="true"></canvas>
    <div class="menu__info">
      <div><b>Studio</b>{"<br>".join(E(l) for l in ADDRESS_LINES)}</div>
      <div><b>Local time</b><span data-clock></span></div>
      <div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div><b>Founder</b><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></div>
    </div>
  </div>
  <div class="menu__right"><nav class="menu__links" aria-label="Menu">{mlinks}</nav>
    <div class="menu__foot">{btn("Start a Project","contact.html","blue")}<a class="btn btn--ghost" href="#" data-whatsapp hidden><span class="btn__icon">{CHEV}{CHEV}</span><span class="btn__label">WhatsApp</span></a></div>
  </div>
</div>
'''

def footer():
    svc = "".join(f'<li><a href="service-{s["slug"]}.html">{E(s["title"])}</a></li>' for s in SERVICES)
    quick = "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in [("Home","index.html"),("Services","services.html"),("Industries","industries.html"),("Our Work","work.html"),("About","about.html"),("Let's Build Your Idea","build-your-idea.html"),("Contact","contact.html")])
    assoc = ""
    if SHOW_ASSOCIATED:
        assoc = '<div class="footer__assoc"><span>Associated companies</span>' + "".join(f'<a href="{u}" target="_blank" rel="noopener">{E(n)} {EXT}</a>' for n, u in ASSOCIATED) + '</div>'
    return f'''<footer class="footer">
  <div class="container">
    <div class="footer__grid">
      <div class="footer__brand"><img src="assets/brand/chamsx-logo-primary.svg" alt="CHAMSX" width="160" height="25" style="height:22px;width:auto">
        <p class="tag">BUILD<b>.</b> AUTOMATE<b>.</b> GROW<b>.</b></p>
        <a class="footer__fx" href="#main" data-fx aria-label="Back to top">{FX()}</a>
        <p>An AI-first software development and digital technology company. We build software, intelligent systems and digital products that move businesses forward.</p></div>
      <div><h4>Quick links</h4><ul>{quick}</ul></div>
      <div><h4>Services</h4><ul>{svc}</ul></div>
      <div><h4>Contact</h4><ul>
        <li><address>{"<br>".join(E(l) for l in ADDRESS_LINES)}</address></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="#" data-whatsapp hidden>WhatsApp</a></li>
        <li><a href="{LINKEDIN}" target="_blank" rel="noopener" style="display:inline-flex;gap:8px;align-items:center">{LI} Founder on LinkedIn</a></li>
      </ul></div>
    </div>
    {assoc}
    <div class="footer__bottom"><p>© <span data-year>2026</span> CHAMSX. All Rights Reserved.</p><nav aria-label="Legal"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a></nav></div>
    <div class="footer__mark" aria-hidden="true" data-fx><img src="assets/brand/chamsx-logo-primary.svg" alt="" width="1320" height="215"></div>
  </div>
</footer>
</body>
</html>
'''

def page(path, title, desc, current, body, lds=None, og_type="website"):
    open(os.path.join(OUT, path), "w").write(head(title, desc, path, lds, og_type) + header(current) + f'<main id="main">\n{body}\n</main>\n' + footer())

def crumbs(items):
    return '<ol class="crumbs">' + "".join(f'<li><a href="{h}">{E(t)}</a></li>' if h else f'<li aria-current="page">{E(t)}</li>' for t, h in items) + '</ol>'
def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"item":SITE_URL+"/"+(h or "")} for i,(t,h) in enumerate(items)]}

def phero(eyebrow, title_html, lead, crumb_items, buttons="", visual="blocks", short=False, meta=""):
    canvas = {"blocks": '<canvas data-blocks="calm" aria-hidden="true"></canvas>', "wave": '<canvas data-ascii="wave" aria-hidden="true"></canvas>',
              "x": '<canvas data-ascii="x" aria-hidden="true"></canvas>', "reel": '<canvas data-ascii="reel" aria-hidden="true"></canvas>', "none": ""}[visual]
    return f'''<section class="phero{" phero--short" if short else ""}{" section--dots" if visual == "none" else ""}">{canvas}<div class="phero__shade"></div>
  <div class="container"><div class="phero__grid"><div class="phero__main">{crumbs(crumb_items)}{label(eyebrow)}
    <h1 class="h1" data-split>{title_html}</h1>
    <p class="lead fade-up d1">{lead}</p>{f'<div class="btn-row fade-up d2">{buttons}</div>' if buttons else ""}</div>
    <div class="hero__meta fade-up d3">{meta}</div></div></div>
</section>'''

# ---------- Visual helpers ----------
def art(i):
    rnd = random.Random(i * 7 + 3)
    H, W = "#258BFF", "#C9D2E3"
    s = ['<svg viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true">',
         f'<defs><radialGradient id="ag{i}" cx="{rnd.randint(40,80)}%" cy="{rnd.randint(10,50)}%" r="75%"><stop offset="0" stop-color="{W}" stop-opacity=".55"/><stop offset=".5" stop-color="{W}" stop-opacity=".12"/><stop offset="1" stop-color="{W}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="400" height="200" fill="url(#ag{i})"/>']
    k = i % 8
    if k == 0:
        for n in range(7): s.append(f'<path d="M{40+n*48} 170 l30 -40 l30 40" fill="none" stroke="{H if n==4 else W}" stroke-opacity="{1 if n==4 else .5}" stroke-width="{3 if n==4 else 2}" transform="translate(0 {-n*12})"/>')
    elif k == 1:
        s.append(f'<path d="M0 120 H120 l16 -50 l22 90 l18 -70 l12 30 H400" fill="none" stroke="{W}" stroke-width="3"/><circle cx="158" cy="160" r="6" fill="{H}"/>')
    elif k == 2:
        for r in range(30, 260, 22): s.append(f'<circle cx="320" cy="200" r="{r}" fill="none" stroke="{H if r==162 else W}" stroke-opacity="{1 if r==162 else .45}" stroke-width="{3 if r==162 else 2}"/>')
    elif k == 3:
        x = 10
        while x < 400:
            w = rnd.randint(24, 44); h = rnd.randint(50, 160)
            s.append(f'<rect x="{x}" y="{200-h}" width="{w}" height="{h}" fill="{W}" fill-opacity="{rnd.uniform(.15,.5):.2f}"/>')
            if rnd.random() < .2: s.append(f'<rect x="{x}" y="{200-h}" width="{w}" height="4" fill="{H}"/>')
            x += w + 6
    elif k == 4:
        for n in range(6):
            x = 30 + (n % 3) * 120; y = 26 + (n // 3) * 84
            s.append(f'<rect x="{x}" y="{y}" width="100" height="64" fill="{W}" fill-opacity="{.12 if n!=2 else .05}" stroke="{H if n==2 else W}" stroke-opacity="{1 if n==2 else .5}" stroke-width="2"/>')
    elif k == 5:
        for n in range(9): s.append(f'<path d="M{40+n*40} 200 L{100+n*40} 0" stroke="{W}" stroke-opacity=".35" stroke-width="2"/>')
        for n in range(6): s.append(f'<path d="M0 {30+n*32} L400 {10+n*32}" stroke="{W}" stroke-opacity=".25" stroke-width="2"/>')
        s.append(f'<path d="M220 200 L270 30 L330 30" fill="none" stroke="{H}" stroke-width="4"/>')
    elif k == 6:
        for n in range(9): s.append(f'<path d="M0 {50+n*15} C100 {10+n*15} 200 {110+n*15} 400 {40+n*15}" fill="none" stroke="{H if n==3 else W}" stroke-opacity="{1 if n==3 else .4}" stroke-width="{3 if n==3 else 2}"/>')
    else:
        pts = [(40,150),(120,70),(200,130),(280,50),(360,110)]
        s.append('<path d="M' + " L".join(f"{x} {y}" for x,y in pts) + f'" fill="none" stroke="{W}" stroke-width="3" stroke-dasharray="10 8"/>')
        for n,(x,y) in enumerate(pts): s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{H if n==3 else "#05060A"}" stroke="{W}" stroke-width="2.5"/>')
    s.append('</svg>')
    return "".join(s)

def mock(kind):
    bar = '<div class="mock__bar"><i></i><i></i><i></i></div>'
    if kind == "news":
        cards = "".join(f'<div class="mk mk--soft" style="padding:8px;display:grid;gap:5px;grid-template-rows:1fr auto auto"><div class="mk {"mk--blue" if n==0 else ""}"></div><div class="mk mk--line" style="width:90%"></div><div class="mk mk--line" style="width:60%"></div></div>' for n in range(3))
        body = f'<div class="mock__body" style="grid-template-rows:auto 1fr"><div style="display:flex;gap:6px"><div class="mk mk--line" style="width:18%;background:#258BFF"></div><div class="mk mk--line" style="width:12%"></div><div class="mk mk--line" style="width:14%"></div></div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px">{cards}</div></div>'
    elif kind == "map":
        body = '<div class="mock__body" style="grid-template-columns:2fr 1fr"><div class="mk mk--soft" style="position:relative;overflow:hidden"><svg viewBox="0 0 200 120" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%"><path d="M0 80 C40 70 60 30 100 40 S160 90 200 60" stroke="#273247" stroke-width="6" fill="none"/><path d="M30 0 C40 40 70 70 60 120" stroke="#273247" stroke-width="5" fill="none"/><path d="M140 0 C130 50 150 80 170 120" stroke="#273247" stroke-width="4" fill="none"/><circle cx="100" cy="40" r="14" fill="#0066FF" opacity=".35"/><circle cx="100" cy="40" r="5" fill="#258BFF"/><circle cx="58" cy="78" r="9" fill="#0066FF" opacity=".25"/><circle cx="58" cy="78" r="3.5" fill="#258BFF"/></svg></div><div style="display:grid;gap:6px;align-content:start"><div class="mk mk--blue" style="height:32px"></div><div class="mk mk--line"></div><div class="mk mk--line" style="width:70%"></div><div class="mk mk--soft" style="height:40px"></div></div></div>'
    elif kind == "dashboard":
        kpis = "".join(f'<div class="mk mk--soft" style="padding:6px;display:grid;gap:4px"><div class="mk mk--line" style="width:50%"></div><div class="mk {"mk--blue" if n==0 else ""}" style="height:10px;width:70%"></div></div>' for n in range(4))
        body = f'<div class="mock__body" style="grid-template-columns:36px 1fr"><div class="mk mk--soft"></div><div style="display:grid;gap:8px;grid-template-rows:auto 1fr"><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">{kpis}</div><div style="display:grid;grid-template-columns:2fr 1fr;gap:6px"><div class="mk mk--soft" style="position:relative"><svg viewBox="0 0 200 90" preserveAspectRatio="none" style="position:absolute;inset:8px;width:calc(100% - 16px);height:calc(100% - 16px)"><path d="M0 70 L25 60 L50 64 L75 40 L100 46 L125 28 L150 34 L175 14 L200 20" fill="none" stroke="#258BFF" stroke-width="2.5"/><path d="M0 70 L25 60 L50 64 L75 40 L100 46 L125 28 L150 34 L175 14 L200 20 V90 H0Z" fill="#0066FF" opacity=".15"/></svg></div><div class="mk mk--soft" style="display:grid;place-items:center"><svg viewBox="0 0 40 40" style="width:60%"><circle cx="20" cy="20" r="14" fill="none" stroke="#273247" stroke-width="6"/><circle cx="20" cy="20" r="14" fill="none" stroke="#0066FF" stroke-width="6" stroke-dasharray="60 88" transform="rotate(-90 20 20)"/></svg></div></div></div></div>'
    elif kind == "chat":
        body = '<div class="mock__body" style="grid-template-rows:1fr auto;max-width:380px;margin:0 auto;width:100%"><div style="display:flex;flex-direction:column;gap:8px;justify-content:flex-end"><div class="mk mk--soft" style="height:24px;width:62%;border-radius:10px 10px 10px 3px"></div><div class="mk mk--blue" style="height:24px;width:50%;align-self:flex-end;border-radius:10px 10px 3px 10px"></div><div class="mk mk--soft" style="height:38px;width:74%;border-radius:10px 10px 10px 3px"></div><div class="mk mk--blue" style="height:20px;width:38%;align-self:flex-end;border-radius:10px 10px 3px 10px"></div></div><div class="mk mk--soft" style="height:26px;border-radius:999px;border:1px solid #273247"></div></div>'
    else:
        cells = "".join(f'<div class="mk {"mk--blue" if n == 9 else ("mk--soft" if n % 5 else "")}" style="aspect-ratio:1"></div>' for n in range(28))
        body = f'<div class="mock__body" style="grid-template-columns:1.4fr 1fr"><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:4px;align-content:start">{cells}</div><div style="display:grid;gap:6px;align-content:start"><div class="mk mk--line" style="width:60%"></div><div class="mk mk--soft" style="height:22px"></div><div class="mk mk--soft" style="height:22px;border:1px solid #258BFF"></div><div class="mk mk--soft" style="height:22px"></div><div class="mk mk--blue" style="height:24px;border-radius:999px"></div></div></div>'
    return f'<div class="mock" aria-hidden="true"><div class="mock__win">{bar}{body}</div></div>'

# ---------- Shared sections ----------
def services_grid():
    out = []
    for s in SERVICES:
        tags = "".join(f"<li>{E(c[0])}</li>" for c in s["caps"][:4])
        out.append(f'''<article class="svc">
  <div class="svc__art">{SERVICE_ART[s["icon"]]()}</div>
  <p class="svc__n">// {s["num"]}</p><h3>{E(s["title"])}</h3><p>{E(s["short"])}</p>
  <ul class="tags">{tags}</ul>
  <a class="link" href="service-{s["slug"]}.html" aria-label="Explore {E(s["title"])}">Explore Service {ARROW}</a>
</article>''')
    return f'<div class="svc-grid rv-st">{"".join(out)}</div>'

def industries_grid():
    out = []
    for i, ind in enumerate(INDUSTRIES):
        out.append(f'''<article class="ind" id="{ind["slug"]}">
  <div class="ind__art"><div class="art">{art(i)}</div><span class="ico">{ic(ind["icon"])}</span></div>
  <div class="ind__body"><span class="ind__n">// 0{i+1}</span><h3>{E(ind["title"])}</h3><p>{E(ind["short"])}</p></div>
</article>''')
    return f'<div class="ind-grid rv-st">{"".join(out)}</div>'

def work_rows(projects):
    out = []
    for p in projects:
        out.append(f'''<article class="row" data-cat="{p["cats"]}">
  <div class="row__thumb">{mock(p["mock"])}</div>
  <div class="row__tag"><b>//{E(p["status"]).upper()}</b>{E(p["category"])}</div>
  <div><h3>{E(p["name"])}</h3><p>{E(p["short"])}</p></div>
  <span class="row__chev">{DCHEV}</span>
  <a class="cover" href="work-{p["slug"]}.html" aria-label="View project: {E(p["name"])}"></a>
</article>''')
    return "".join(out)

NODE_POS = [(9, 30), (27, 30), (45, 30), (63, 30), (82, 30), (82, 62)]
def node_flow():
    nodes = "".join(f'<button class="node" type="button" style="left:{x}%;top:{y}%" data-title="{E(t)}" data-text="{E(d)}" aria-pressed="false"><span class="node__box">{ic(i)}</span><span class="node__label">{E(t)}</span><span class="node__sub">step 0{n+1}</span></button>' for n, ((i, t, d), (x, y)) in enumerate(zip(JOURNEY, NODE_POS)))
    side = "".join(f"<span>{E(x)}</span>" for x in IDEA_LIST)
    return f'''<div class="canvas-ui rv">
  <div class="canvas-ui__bar"><span class="pill on">Idea mode</span><span class="pill">Build plan</span><span class="sp"></span><span class="pill"><span class="dot"></span> Live</span><span class="pill">chamsx / your-idea</span></div>
  <div class="canvas-ui__body">
    <div class="canvas-ui__side"><b>What we build</b>{side}</div>
    <div class="flow" data-flow><svg class="wires" aria-hidden="true"></svg>{nodes}
      <div class="flow__panel" aria-live="polite"><span class="avatar"><img src="assets/brand/chamsx-symbol.svg" alt="" width="16" height="16"></span><div><b data-ftitle>{JOURNEY[0][1]}</b><p data-ftext>{E(JOURNEY[0][2])}</p></div></div>
    </div>
  </div>
</div>'''

def tabs_block():
    first = TAB_DATA[0]
    tabs = "".join(f'<button class="tab{" is-active" if n == 0 else ""}" type="button" role="tab" aria-selected="{"true" if n == 0 else "false"}"><b>0{n+1}</b>{E(t)}</button>' for n, (t, _) in enumerate(STEPS))
    bars = "".join(f'<div class="bar"><em style="font-style:normal">{E(b[0])}</em><span><i style="--w:{b[1]}"></i></span></div>' for b in first["bars"])
    chips = "".join(f'<span class="{"on" if k == first["on"] else ""}">{E(c)}</span>' for k, c in enumerate(first["chips"]))
    data = json.dumps([dict(title=d["title"], text=d["text"], card=d["card"], bars=d["bars"], chips=d["chips"], on=d["on"], foot=d["foot"]) for d in TAB_DATA])
    return f'''<div class="rv" data-tabs><script type="application/json">{data}</script>
  <div class="journey" aria-hidden="true"><div class="journey__rail"><i></i></div><div class="journey__steps">{"".join(f'<span>{E(t)}</span>' for t, _ in STEPS)}</div></div>
  <div class="tabs" role="tablist" aria-label="Development approach">{tabs}</div>
  <div class="tabpanel">
    <div class="tabpanel__art"><canvas data-ascii="wave" aria-hidden="true"></canvas>
      <div class="tabpanel__card tabpanel__swap" aria-hidden="true"><div class="t"><span data-t-card>{E(first["card"])}</span><span>●●●</span></div><div class="bars">{bars}</div><div class="row2">{chips}</div></div></div>
    <div class="tabpanel__text"><div class="tabpanel__swap"><span class="step-n" data-t-n>Step 01 / 06</span><p class="big-text" data-t-title>{E(first["title"])}</p><p class="muted" style="margin-top:20px;max-width:520px" data-t-text>{E(first["text"])}</p></div>
      <p class="tabpanel__swap" style="font-family:var(--f-mono);font-size:12.5px;color:var(--text-2)" data-t-foot>{E(first["foot"])}</p></div>
  </div>
</div>'''

def why_split(heading_tag="h2"):
    items = "".join(f'<div><span class="iso-ico">{iso_small(i)}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, t, d in WHY)
    return f'''<section class="split-band" aria-labelledby="why-h">
  <div class="split-band__art clip-in"><canvas data-ascii="x" aria-hidden="true"></canvas></div>
  <div class="split-band__body">{label("Why CHAMSX")}<{heading_tag} id="why-h" class="h2" data-split>Beyond Development. We Engineer Possibilities.</{heading_tag}>
    <p class="lead rv">We focus on outcomes, not just output. Every decision is guided by what will move your business forward.</p>
    <div class="why rv-st">{items}</div></div>
</section>'''

def founder_block():
    return f'''<div class="founder">
  <div class="founder__photo clip-in" role="img" aria-label="Founder photograph placeholder"><canvas data-ascii="x" aria-hidden="true"></canvas><small>Founder photograph</small></div>
  <div class="founder__body rv">{label("About the founder")}
    <h2 class="h2" data-split>Driven by Technology. Focused on Possibility.</h2>
    <p class="founder__name">Koushik</p><p class="founder__role">Founder &amp; Technology Lead</p>
    <blockquote>Koushik leads the technology vision at CHAMSX, focusing on software engineering, artificial intelligence, digital products and scalable technology solutions.</blockquote>
    <div class="btn-row">{btn("Connect on LinkedIn", LINKEDIN, "dark", ' target="_blank" rel="noopener"')}</div>
  </div>
</div>'''

def faq_block():
    items = "".join(f'<details><summary>{E(q)}<i aria-hidden="true"></i></summary><div class="ans"><p>{E(a)}</p></div></details>' for q, a in FAQ)
    return f'''<section class="section section--light" aria-labelledby="faq-h"><div class="container">
  <div class="head"><div class="head__inner">{label("FAQ")}<h2 id="faq-h" class="h2" data-split>Common questions</h2><p class="lead rv">Everything you need to know about starting a project with CHAMSX. Can't find an answer?</p></div><div class="head__aside rv">{btn("Contact Us","contact.html","dark")}</div></div>
  <div class="faq-grid"><div class="faq rv">{items}</div></div>
</div></section>'''

def final_cta():
    return fx_divider("Next / Start a conversation") + f'''<section class="cta" aria-labelledby="cta-h"><canvas data-blocks="calm" aria-hidden="true"></canvas><div class="cta__shade"></div>
  <div class="container">{label("Start a conversation")}
    <h2 id="cta-h" class="display" data-split>Let's Build What's Next.</h2>
    <p class="lead rv">Have a business challenge, a product idea or an ambitious technology vision? Let's discuss how CHAMSX can bring it to life.</p>
    <div class="btn-row rv">{btn("Start a Project","contact.html","blue")}{btn("Discuss Your Idea","build-your-idea.html","ghost")}</div>
  </div>
</section>'''

ORG_LD = {"@context":"https://schema.org","@type":"Organization","name":"CHAMSX","url":SITE_URL,"logo":SITE_URL+"/assets/brand/chamsx-app-icon.png","email":EMAIL,
  "slogan":"BUILD. AUTOMATE. GROW.","description":"AI-first software development and digital technology company.",
  "founder":{"@type":"Person","name":"Koushik","jobTitle":"Founder & Technology Lead","sameAs":[LINKEDIN]},
  "address":{"@type":"PostalAddress","streetAddress":"24-79-43, Sanath Nagar, Old Gajuwaka","addressLocality":"Visakhapatnam","addressRegion":"Andhra Pradesh","addressCountry":"IN"}}

# ---------- Pages ----------
def build_home():
    svc_links = "".join(f'<a href="service-{s["slug"]}.html">{E(s["title"])}</a>' for s in SERVICES[:4])
    mq = "".join(f"<span>{E(x)}</span>" for x in ["Web & Mobile","Generative AI","AI Agents","Custom Software","SaaS","Automation","Cloud & DevOps","Data Intelligence"])
    nums = "".join(f'<div><p class="num"><span data-count="{n}">{n:02d}</span></p><p>{E(t)}</p></div>' for n, t in NUMBERS)
    body = f'''<section class="hero" aria-labelledby="hero-h">
  <canvas class="hero__canvas" data-blocks="hero" aria-hidden="true"></canvas><div class="hero__shade"></div><div class="hero__glow" aria-hidden="true"></div>
  <div class="hero__top"><div class="container"><nav class="hero__services fade-up d1" aria-label="Core services">{svc_links}</nav><div class="hero__marquee fade-up d2" aria-hidden="true"><div class="marquee">{mq}{mq}</div></div></div></div>
  <div class="hero__content"><div class="container">
    <div class="hero__text">
      <h1 id="hero-h" class="display"><span class="l"><span>Engineering the</span></span><span class="l"><span>Future of <span class="accent">Business.</span></span></span></h1>
      <p class="hero__tag" aria-label="Build. Automate. Grow.">{FX("fx--tag")}<span><i>Build.</i></span><span><i>Automate.</i></span><span><i>Grow.</i></span></p>
      <p class="lead fade-up d1">We design, engineer and deliver intelligent digital solutions that help businesses innovate, automate operations and grow without limits.</p>
      <div class="btn-row fade-up d2">{btn("Start a Project","contact.html","blue")}{btn("Explore Our Services","services.html","ghost")}</div>
    </div>
    <div class="hero__meta fade-up d3"><b>CHAMSX</b><br>AI-first software studio<br>Visakhapatnam, India</div>
  </div></div>
</section>

<section class="intro" aria-labelledby="intro-h"><div class="container">
  <div class="intro__grid"><div class="intro__inner">
    <div class="chips-ico rv" aria-hidden="true"><span>{ic("code")}</span><span>{ic("ai")}</span><span>{ic("automation")}</span><span>{ic("cloud")}</span></div>
    {label("Who we are")}
    <h2 id="intro-h" class="big-text reveal-words">Technology Built Around Possibility. At CHAMSX, we transform business challenges and ambitious ideas into practical digital solutions.</h2>
    <p class="lead rv">From software engineering and artificial intelligence to automation and scalable digital platforms, we help turn technology into measurable business opportunities.</p>
  </div></div>
  <div class="pillars rv-st">
    <div class="pillar"><span class="pillar__n">// 01</span><h3>Intelligent Innovation</h3><p>Applying AI and modern engineering where they create real, practical value.</p></div>
    <div class="pillar"><span class="pillar__n">// 02</span><h3>Engineering Excellence</h3><p>Clean architecture, careful testing and code that is built to be maintained.</p></div>
    <div class="pillar"><span class="pillar__n">// 03</span><h3>Scalable Solutions</h3><p>Products designed to grow with your users, your data and your ambitions.</p></div>
  </div>
</div></section>

{fx_divider("01 / What we do")}
<section class="section section--dots" aria-labelledby="svc-h" style="padding-top:0"><div class="container">
  <div class="head"><div class="head__inner">{label("What we do")}<h2 id="svc-h" class="h2" data-split>Technology That Moves You Forward.</h2><p class="lead rv">Six connected capabilities, one partner. We combine software engineering, AI, automation, cloud and data to build solutions that work together.</p></div><div class="head__aside rv">{btn("All Services","services.html")}</div></div>
  {services_grid()}
  <div class="numbers rv-st" style="margin-top:clamp(80px,9vw,130px)">{nums}</div>
</div></section>

<section class="reel" aria-label="Build. Automate. Grow.">
  <canvas data-ascii="reel" aria-hidden="true"></canvas>
  <div class="reel__ui"><div class="reel__top"><span>CHAMSX / Forward X</span><span>Rendered live in your browser</span></div><div class="reel__bottom"><span>Software</span><span>Intelligent systems</span><span>Digital products</span></div></div>
  <div class="reel__center"><h2 data-split>Build<b>.</b> Automate<b>.</b> Grow<b>.</b></h2></div>
</section>

{why_split()}

<section class="section" aria-labelledby="ind-h"><div class="container">
  <div class="head"><div class="head__inner">{label("Industries we serve")}<h2 id="ind-h" class="h2" data-split>Technology for Every Ambition.</h2><p class="lead rv">Every industry has its own challenges. We bring flexible engineering and AI to the problems that matter most in each.</p></div><div class="head__aside rv">{btn("Explore Industries","industries.html")}</div></div>
  {industries_grid()}
</div></section>

<section class="section section--light" aria-labelledby="work-h"><div class="container">
  <div class="head"><div class="head__inner">{label("Our work")}<h2 id="work-h" class="h2" data-split>Ideas Engineered Into Reality.</h2><p class="lead rv">Products and demonstrations that show how we approach AI, data and software engineering. Each one is clearly labelled.</p></div></div>
  <div class="rows rv-st">{work_rows(PROJECTS)}</div>
  <div class="rows-foot rv"><span>Demonstrations are concept builds, not client deployments.</span>{btn("View All Work","work.html","dark")}</div>
</div></section>

<section class="section section--dots" aria-labelledby="idea-h"><div class="container">
  <div class="head"><div class="head__inner">{label("Have an idea?")}<h2 id="idea-h" class="h2" data-split>Have an Idea? Let's Build Something Extraordinary.</h2><p class="lead rv">Every great product begins with an idea. Whether you are an entrepreneur with a new concept, a startup looking to develop an MVP or a business exploring an innovative digital solution, CHAMSX can help turn your vision into a real product.</p></div><div class="head__aside rv">{btn("Discuss Your Idea","build-your-idea.html","blue")}</div></div>
  {node_flow()}
</div></section>

<section class="section" aria-labelledby="proc-h" style="padding-top:0"><div class="container">
  <div class="head"><div class="head__inner">{label("Our development approach")}<h2 id="proc-h" class="h2" data-split>From Concept to Creation.</h2><p class="lead rv">A clear, collaborative process that keeps you informed and in control, from the first conversation to launch and beyond.</p></div></div>
  {tabs_block()}
</div></section>

<section class="section section--light" aria-label="About the founder" style="padding-bottom:clamp(40px,5vw,80px)"><div class="container">{founder_block()}</div></section>
{faq_block()}
{final_cta()}'''
    page("index.html", "CHAMSX | AI-First Software Development & Digital Technology",
         "CHAMSX designs, engineers and delivers intelligent software, AI solutions, automation and digital products that help businesses innovate and grow.",
         "index.html", body, [ORG_LD, {"@context":"https://schema.org","@type":"WebSite","name":"CHAMSX","url":SITE_URL},
         {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}])

def build_services():
    body = phero("Services", "Technology That Moves You <span class='accent'>Forward.</span>",
        "From websites and mobile apps to AI systems, automation, cloud and data, CHAMSX brings every capability you need to build, automate and grow.",
        [("Home","index.html"),("Services",None)], btn("Start a Project","contact.html","blue"), "blocks", meta="<b>06</b> service lines<br>One delivery team")
    body += f'<section class="section section--dots"><div class="container">{services_grid()}</div></section>'
    body += f'<section class="section" style="padding-top:0"><div class="container"><div class="head"><div class="head__inner">{label("How we work")}<h2 class="h2" data-split>From Concept to Creation.</h2></div></div>{tabs_block()}</div></section>'
    body += faq_block() + final_cta()
    ld = {"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE_URL}/service-{s['slug']}.html","name":s["title"]} for i,s in enumerate(SERVICES)]}
    page("services.html","Services","Explore CHAMSX services: web and mobile development, AI and machine learning, custom software and SaaS, automation, cloud and DevOps, and data intelligence.","services.html",body,[ld, crumbs_ld([("Home",""),("Services","services.html")])])
    enq_map = {"web":"Website or Application Development","ai":"AI Solution","software":"Custom Software","automation":"Automation","cloud":"Other","data":"Other"}
    for i, s in enumerate(SERVICES):
        caps = "".join(f'<div class="cap"><span class="n">0{k+1}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for k, (t, d) in enumerate(s["caps"]))
        outs = "".join(f'<div><span class="iso-ico">{iso_small(["spark","partner","scale"][k])}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for k, (t, d) in enumerate(s["outcomes"]))
        nxt = SERVICES[(i + 1) % len(SERVICES)]
        href = f'contact.html?service={s["slug"]}&amp;type={enq_map[s["icon"]].replace(" ","%20")}'
        body = phero(f"Service {s['num']}", E(s["title"]), E(s["intro"]), [("Home","index.html"),("Services","services.html"),(s["title"],None)],
                     btn("Start a Project", href, "blue") + btn("All Services","services.html","ghost"), "blocks", meta=f"<b>// {s['num']}</b><br>{len(s['caps'])} capabilities")
        body += f'''<section class="section section--dots"><div class="container">
  <div class="grid4" style="align-items:start"><div class="rv" style="padding-right:24px;margin-bottom:40px">{label("Key capabilities")}<div style="max-width:260px;color:rgba(255,255,255,.85)">{SERVICE_ART[s["icon"]]()}</div></div>
  <div class="caps rv-st">{caps}</div></div>
</div></section>
<section class="section section--light"><div class="container">
  <div class="head"><div class="head__inner">{label("What you can expect")}<h2 class="h2" data-split>Built for outcomes.</h2><p class="lead rv">{E(s["short"])}</p></div></div>
  <div class="feat3 rv-st">{outs}</div>
</div></section>
<section class="section"><div class="container"><div class="head"><div class="head__inner">{label("Our approach")}<h2 class="h2" data-split>From Concept to Creation.</h2></div></div>{tabs_block()}</div></section>
<section class="section--tight"><div class="container"><a class="next" href="service-{nxt["slug"]}.html"><div><small>Next service / {nxt["num"]}</small><b>{E(nxt["title"])}</b></div>{ARROW}</a></div></section>
{final_cta()}'''
        ld = {"@context":"https://schema.org","@type":"Service","name":s["title"],"description":s["short"],"provider":{"@type":"Organization","name":"CHAMSX","url":SITE_URL},"hasOfferCatalog":{"@type":"OfferCatalog","name":s["title"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":t}} for t,_ in s["caps"]]}}
        page(f"service-{s['slug']}.html", s["title"], s["short"], "services.html", body, [ld, crumbs_ld([("Home",""),("Services","services.html"),(s["title"],f"service-{s['slug']}.html")])])

def build_industries():
    body = phero("Industries", "Technology for Every <span class='accent'>Ambition.</span>",
        "We bring software engineering, AI and automation to the challenges that matter in each industry, adapting our approach to how your sector really works.",
        [("Home","index.html"),("Industries",None)], btn("Start a Project","contact.html","blue"), "wave", meta="<b>08</b> industries")
    body += f'<section class="section"><div class="container">{industries_grid()}</div></section>'
    rows = ""
    for i, ind in enumerate(INDUSTRIES):
        sol = "".join(f'<div class="cap" style="grid-template-columns:60px 1fr"><span class="n">0{k+1}</span><h3>{E(x)}</h3></div>' for k, x in enumerate(ind["solutions"]))
        rows += f'''<div class="grid4 rv" style="padding:44px 0;border-top:1px solid var(--light-line)"><div style="padding-right:24px;margin-bottom:20px"><span class="ind__n" style="color:var(--ink-2)">// 0{i+1}</span><h3 class="h3" style="margin-top:10px">{E(ind["title"])}</h3><p style="margin-top:12px;color:var(--ink-2);font-size:14.5px">{E(ind["short"])}</p></div><div class="caps" style="border-top:0">{sol}</div></div>'''
    body += f'<section class="section section--light"><div class="container"><div class="head"><div class="head__inner">{label("Solutions by industry")}<h2 class="h2" data-split>What we can build for you.</h2><p class="lead rv">Examples of solutions CHAMSX can design and develop for each sector.</p></div></div>{rows}</div></section>'
    body += final_cta()
    page("industries.html","Industries","CHAMSX builds software, AI and automation solutions for startups, healthcare, education, real estate, retail, construction, hospitality and logistics.","industries.html",body,[crumbs_ld([("Home",""),("Industries","industries.html")])])

def build_work():
    filters = [("all","All"),("ai","AI"),("data","Data"),("software","Software"),("web","Web"),("automation","Automation")]
    fb = "".join(f'<button type="button" class="filter{" is-active" if k == "all" else ""}" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in filters)
    body = phero("Our Work", "Ideas Engineered Into <span class='accent'>Reality.</span>",
        "Products and demonstrations that show how CHAMSX approaches AI, data and software engineering. Each project is clearly labelled as client work or a demonstration.",
        [("Home","index.html"),("Our Work",None)], "", "reel", meta=f"<b>0{len(PROJECTS)}</b> projects")
    body += f'''<section class="section section--light"><div class="container">
  <div class="filters rv" data-filters="#work-rows" role="group" aria-label="Filter projects">{fb}</div>
  <div class="rows rv-st" id="work-rows">{work_rows(PROJECTS)}</div>
  <div class="note rv" style="margin-top:40px">Projects marked DEMONSTRATION are concept builds created to showcase our capabilities. They are not client deployments.</div>
</div></section>{final_cta()}'''
    page("work.html","Our Work","Explore CHAMSX projects and demonstrations across AI, predictive analytics, custom software and web applications.","work.html",body,[crumbs_ld([("Home",""),("Our Work","work.html")])])
    for i, p in enumerate(PROJECTS):
        feats = "".join(f'<div class="cap" style="grid-template-columns:60px 1fr"><span class="n">0{k+1}</span><h3>{E(f)}</h3></div>' for k, f in enumerate(p["features"]))
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        body = phero(p["category"], E(p["name"]), E(p["short"]), [("Home","index.html"),("Our Work","work.html"),(p["name"],None)], "", "reel", meta=f"<b>//{E(p['status']).upper()}</b>")
        body += f'''<section class="section section--tight"><div class="container">
  <div class="case-media clip-in">{mock(p["mock"])}</div>
  <dl class="facts rv"><div><dt>Type</dt><dd>{E(p["status"])}</dd></div><div><dt>Category</dt><dd>{E(p["category"])}</dd></div><div><dt>Technology</dt><dd>{E(", ".join(p["stack"]))}</dd></div><div><dt>Built by</dt><dd>CHAMSX</dd></div></dl>
</div></section>
<section class="section section--light"><div class="container"><div class="grid4">
  <div style="padding-right:24px;margin-bottom:30px">{label("Overview")}</div>
  <div class="caps" style="border:0"><div class="prose rv"><h3>The challenge</h3><p>{E(p["problem"])}</p><h3>Our approach</h3><p>{E(p["approach"])}</p><h3>Key features</h3></div>
  <div class="caps rv-st" style="margin-top:10px">{feats}</div>
  <div class="note rv" style="margin-top:32px">This is a demonstration project built to showcase CHAMSX capabilities. It is not a client deployment.</div></div>
</div></div></section>
<section class="section--tight"><div class="container"><a class="next" href="work-{nxt["slug"]}.html"><div><small>Next project</small><b>{E(nxt["name"])}</b></div>{ARROW}</a></div></section>
{final_cta()}'''
        ld = {"@context":"https://schema.org","@type":"CreativeWork","name":p["name"],"description":p["short"],"creator":{"@type":"Organization","name":"CHAMSX"},"keywords":", ".join(p["stack"])}
        page(f"work-{p['slug']}.html", p["name"], p["short"], "work.html", body, [ld, crumbs_ld([("Home",""),("Our Work","work.html"),(p["name"],f"work-{p['slug']}.html")])], "article")

def ecosystem_block():
    cards = ""
    for c in ECOSYSTEM:
        host = c["url"].split("//")[1]
        cards += f'''<a class="eco" href="{c["url"]}" target="_blank" rel="noopener" aria-label="{E(c["name"])}, visit {host} (opens in a new tab)">
  <div class="eco__logo"><picture><source srcset="assets/brand/associated/{c["logo"]}.webp" type="image/webp"><img src="assets/brand/associated/{c["logo"]}.png" alt="{E(c["name"])} logo" width="{c["w"]}" height="{c["h"]}" decoding="async"></picture></div>
  <div class="eco__body"><small>Associated company</small><h3>{E(c["name"])}</h3><p>{c["industry"]}</p><span class="eco__link">{host} {EXT}</span></div>
</a>'''
    cards += f'''<a class="eco eco--x" href="services.html">
  <div class="eco__logo"><img src="assets/brand/chamsx-logo-primary.svg" alt="CHAMSX logo" width="498" height="81" decoding="async"></div>
  <div class="eco__body"><small>Technology brand</small><h3>CHAMSX</h3><p>Software, Artificial Intelligence &amp; Digital Innovation</p><span class="eco__link">Explore our services {ARROW}</span></div>
</a>'''
    return f'''<section class="section section--dots" id="ecosystem"><div class="container">
<div class="head"><div class="head__inner">{label("Associated companies")}<h2 class="h2" data-split>Part of the CHAMS Ecosystem.</h2><p class="lead rv">An expanding business ecosystem with interests across construction, offshore engineering and digital technology.</p></div></div>
<div class="eco-grid rv-st">{cards}</div></div></section>'''

def build_about():
    body = phero("About CHAMSX", "Software, Intelligence &amp; <span class='accent'>Possibility.</span>",
        "CHAMSX is an AI-first software development and digital technology company. We build software, intelligent systems and digital products that move businesses forward.",
        [("Home","index.html"),("About Us",None)], btn("Start a Project","contact.html","blue"), "x", meta="<b>Founder-led</b><br>Visakhapatnam, India")
    feats = "".join(f'<div><span class="iso-ico" style="color:#fff">{iso_small(k)}</span><h3>{t}</h3><p>{d}</p></div>' for k, t, d in [("spark","Build","We engineer reliable software, applications and digital products with care and craft."),("partner","Automate","We apply AI and automation to remove friction and free people for meaningful work."),("scale","Grow","We build foundations that scale, so technology accelerates growth rather than limiting it.")])
    body += f'''<section class="intro"><div class="container"><div class="intro__grid"><div class="intro__inner">{label("Our story")}
  <p class="big-text reveal-words">At CHAMSX, we transform business challenges and ambitious ideas into practical digital solutions. From software engineering and artificial intelligence to automation and scalable digital platforms, we help turn technology into measurable business opportunities.</p>
  <p class="lead rv">CHAMSX is a founder-led company. That means direct access to the person responsible for your technology, clear communication and a genuine commitment to every project we take on.</p>
</div></div></div></section>
<section class="section section--dots" style="padding-top:0"><div class="container"><div class="head"><div class="head__inner">{label("What drives us")}<h2 class="h2" data-split>Build. Automate. Grow.</h2></div></div><div class="feat3 rv-st">{feats}</div></div></section>
{why_split()}
<section class="section section--light"><div class="container">{founder_block()}</div></section>'''
    if SHOW_ASSOCIATED:
        body += ecosystem_block()
    body += final_cta()
    person = {"@context":"https://schema.org","@type":"Person","name":"Koushik","jobTitle":"Founder & Technology Lead","worksFor":{"@type":"Organization","name":"CHAMSX"},"sameAs":[LINKEDIN]}
    page("about.html","About Us","Learn about CHAMSX, a founder-led, AI-first software development and digital technology company based in Visakhapatnam, India.","about.html",body,[ORG_LD, person, crumbs_ld([("Home",""),("About Us","about.html")])])

def build_idea():
    body = phero("Let's build your idea", "Have an Idea? Let's Build Something <span class='accent'>Extraordinary.</span>",
        "Every great product begins with an idea. Whether you are an entrepreneur with a new concept, a startup looking to develop an MVP or a business exploring an innovative digital solution, CHAMSX can help turn your vision into a real product.",
        [("Home","index.html"),("Let's Build Your Idea",None)], btn("Discuss Your Idea","contact.html?type=SaaS%20or%20Startup%20Product","blue"), "blocks", meta="<b>Idea</b> → Growth")
    offers = [("rocket","Startup product development","From concept to a working product your first customers can use."),("ai","AI product development","Products with intelligence at their core, built on modern AI models."),
              ("software","SaaS platform development","Subscription products with accounts, billing, roles and analytics."),("code","MVP engineering","A focused first version that validates your idea quickly."),
              ("spark","Business innovation","New digital offerings and internal tools for established businesses."),("design","Custom digital solutions","Whatever your idea needs, designed and engineered to fit."),
              ("research","Technical feasibility","Clear answers on what is possible, what it takes and the risks involved."),("growth","Launch & growth","Deployment, analytics and iteration once your product is live.")]
    cards = "".join(f'<div><span class="ico">{ic(i)}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, t, d in offers)
    body += f'''<section class="section section--dots"><div class="container">
  <div class="head"><div class="head__inner">{label("The journey")}<h2 class="h2" data-split>From idea to growth.</h2><p class="lead rv">Explore each stage of how we take an idea from a first conversation to a product in the market. Hover or tap a step.</p></div></div>
  {node_flow()}
  <div class="offer rv-st">{cards}</div>
</div></section>
<section class="section section--light"><div class="container"><div class="grid4">
  <div style="padding-right:24px;margin-bottom:24px">{label("Before you start")}</div>
  <div class="caps" style="border:0"><h2 class="h2" data-split>Your idea is safe with us.</h2><div class="prose rv" style="margin-top:28px"><p>We treat every idea shared with us as confidential. If you would like a formal non-disclosure agreement before discussing details, just ask and we will arrange one before the conversation.</p><p>You do not need a technical specification to get started. Tell us what you want to achieve, who it is for and any constraints you have. We will help shape the rest.</p></div>
  <div class="btn-row rv" style="margin-top:32px">{btn("Discuss Your Idea","contact.html?type=SaaS%20or%20Startup%20Product","dark")}</div></div>
</div></div></section>
{final_cta()}'''
    page("build-your-idea.html","Let's Build Your Idea","Have a product idea? CHAMSX helps entrepreneurs, startups and businesses turn ideas into MVPs, SaaS platforms and AI products.","build-your-idea.html",body,[crumbs_ld([("Home",""),("Let's Build Your Idea","build-your-idea.html")])])

def opts(items, values=None):
    return '<option value="" disabled selected>Select an option</option>' + "".join(f'<option value="{E(v)}">{E(t)}</option>' for t, v in zip(items, values or items))

def build_contact():
    body = phero("Contact", "Let's Build What's <span class='accent'>Next.</span>",
        "Tell us about your project, product idea or business challenge. We will review your enquiry and get back to you to discuss the next steps.",
        [("Home","index.html"),("Contact",None)], "", "wave", short=True, meta=f'<b>Email</b><br><a href="mailto:{EMAIL}">{EMAIL}</a>')
    svc_opts = opts([s["title"] for s in SERVICES] + ["Not sure yet"], [s["slug"] for s in SERVICES] + ["not-sure"])
    def field(name, lab, kind="input", type_="text", req=True, full=False, extra="", options=""):
        r = '<span class="req" aria-hidden="true">*</span>' if req else ""
        rq = " required" if req else ""; fid = f"f-{name}"
        if kind == "select": ctl = f'<select id="{fid}" name="{name}"{rq} aria-describedby="{fid}-e">{options}</select>'
        elif kind == "textarea": ctl = f'<textarea id="{fid}" name="{name}"{rq} aria-describedby="{fid}-e" {extra}></textarea>'
        else: ctl = f'<input id="{fid}" name="{name}" type="{type_}"{rq} aria-describedby="{fid}-e" {extra}>'
        return f'<div class="field{" field--full" if full else ""}"><label for="{fid}">{lab}{r}</label>{ctl}<span class="field__error" id="{fid}-e"></span></div>'
    form = f'''<form class="form rv" data-enquiry novalidate aria-label="Project enquiry">
  <div class="form__grid">
    {field("name","Full Name",extra='autocomplete="name" placeholder="Your full name" maxlength="100"')}
    {field("company","Company Name",req=False,extra='autocomplete="organization" placeholder="Company or organisation" maxlength="120"')}
    {field("email","Business Email",type_="email",extra='autocomplete="email" placeholder="you@company.com" maxlength="160"')}
    {field("phone","Phone Number",type_="tel",extra='autocomplete="tel" placeholder="+91" maxlength="20"')}
    {field("enquiry_type","Enquiry Type","select",options=opts(ENQUIRY_TYPES))}
    {field("service","Service Required","select",options=svc_opts)}
    {field("budget","Project Budget","select",options=opts(BUDGETS))}
    {field("timeline","Project Timeline","select",options=opts(TIMELINES))}
    {field("description","Project Description","textarea",full=True,extra='placeholder="Tell us about your project, goals and any requirements." maxlength="4000"')}
    <div class="hp" aria-hidden="true"><label for="f-honey">Leave this field empty</label><input id="f-honey" name="_honey" type="text" tabindex="-1" autocomplete="off"></div>
  </div>
  <div class="form__foot"><small>Fields marked <span style="color:var(--blue)">*</span> are required. By submitting, you agree to our <a href="privacy.html">Privacy Policy</a>. We only use your details to respond to your enquiry.</small>
    <button type="submit" class="btn btn--dark"><span class="btn__icon">{CHEV}{CHEV}<span class="spinner"></span></span><span class="btn__label">Send Enquiry</span></button></div>
  <div class="form__status" aria-live="polite"></div>
</form>'''
    aside = f'''<div class="contact-aside rv-st">
  <div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  <div><b>Office</b><address>{"<br>".join(E(l) for l in ADDRESS_LINES)}</address></div>
  <div><b>WhatsApp</b><a href="#" data-whatsapp hidden>Chat with us</a><span data-wa-pending>Coming soon</span></div>
  <div><b>Founder</b><a href="{LINKEDIN}" target="_blank" rel="noopener">Koushik on LinkedIn ↗</a></div>
</div>'''
    body += f'<section class="section section--light"><div class="container"><div class="head"><div class="head__inner">{label("Project enquiry")}<h2 class="h2" data-split>Start a Project</h2><p class="lead rv">Share as much or as little as you like. We will follow up to understand your goals in more detail.</p></div></div><div class="contact-grid">{aside}{form}</div></div></section>'
    ld = {"@context":"https://schema.org","@type":"ContactPage","name":"Contact CHAMSX","url":SITE_URL+"/contact.html","about":ORG_LD}
    page("contact.html","Contact","Start a project with CHAMSX. Send an enquiry about web and mobile development, AI solutions, custom software, automation, cloud or data.","contact.html",body,[ld, crumbs_ld([("Home",""),("Contact","contact.html")])])

def build_legal():
    privacy = f'''<p><em>Last updated: 16 December 2026. This policy is a starting template and should be reviewed by a qualified legal professional before publication.</em></p>
<h2>1. Who we are</h2><p>CHAMSX ("we", "us", "our") is a software development and digital technology company located at {E(", ".join(ADDRESS_LINES))}. You can contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>. This policy explains how we collect, use and protect personal information when you use this website.</p>
<h2>2. Information we collect</h2><ul><li><b>Information you provide:</b> when you submit our enquiry form, we collect your name, company name, email address, phone number, project details, budget range and timeline.</li><li><b>Usage information:</b> our hosting provider may automatically record technical information such as browser type, device and pages visited, to keep the website secure and working.</li></ul>
<h2>3. How we use your information</h2><ul><li>To respond to your enquiry and discuss your project.</li><li>To prepare proposals and provide our services.</li><li>To maintain the security and performance of our website.</li><li>To comply with legal obligations.</li></ul><p>We do not sell your personal information.</p>
<h2>4. Legal basis</h2><p>We process your information with your consent, to take steps at your request before entering into a contract, and for our legitimate interests in operating our business, in accordance with applicable law including India's Digital Personal Data Protection Act, 2023.</p>
<h2>5. Sharing</h2><p>We share information only with service providers who help us operate this website and process enquiries (for example, hosting and form-processing providers that deliver enquiries to our inbox), and only as needed for those purposes, or where required by law.</p>
<h2>6. Retention</h2><p>We keep enquiry information only for as long as needed to respond to you, provide our services, or meet legal requirements.</p>
<h2>7. Your rights</h2><p>You may request access to, correction of, or deletion of your personal information, and you may withdraw consent at any time, by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>8. Security</h2><p>We use reasonable technical and organisational measures to protect your information, including encrypted (HTTPS) transmission of form submissions.</p>
<h2>9. Third-party links</h2><p>Our website links to other websites, such as LinkedIn and associated companies. We are not responsible for the privacy practices of those websites.</p>
<h2>10. Changes</h2><p>We may update this policy from time to time. The latest version will always be available on this page.</p>'''
    terms = f'''<p><em>Last updated: 16 December 2026. These terms are a starting template and should be reviewed by a qualified legal professional before publication.</em></p>
<h2>1. Acceptance</h2><p>By accessing or using the CHAMSX website, you agree to these Terms of Service. If you do not agree, please do not use the website.</p>
<h2>2. Use of the website</h2><p>You agree to use this website lawfully and not to attempt to disrupt, damage or gain unauthorised access to it or its related systems.</p>
<h2>3. Information on this website</h2><p>Content on this website is provided for general information about CHAMSX and its services. It does not constitute a binding offer. Any services are provided under a separate written agreement.</p>
<h2>4. Demonstration projects</h2><p>Projects labelled as demonstrations are concept builds created to showcase capabilities and are not client deployments.</p>
<h2>5. Intellectual property</h2><p>The CHAMSX name, logo, Forward X symbol, website design and content are the property of CHAMSX unless otherwise stated. You may not reproduce them without permission.</p>
<h2>6. Enquiries</h2><p>Submitting an enquiry does not create a contract or obligation for either party. Information you share is handled in line with our <a href="privacy.html">Privacy Policy</a>.</p>
<h2>7. Third-party links</h2><p>Links to third-party websites are provided for convenience. CHAMSX is not responsible for their content or practices.</p>
<h2>8. Limitation of liability</h2><p>To the extent permitted by law, CHAMSX is not liable for any indirect or consequential loss arising from use of this website.</p>
<h2>9. Governing law</h2><p>These terms are governed by the laws of India. Courts in Visakhapatnam, Andhra Pradesh shall have jurisdiction, subject to applicable law.</p>
<h2>10. Contact</h2><p>Questions about these terms can be sent to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''
    for path, title, desc, content in [("privacy.html","Privacy Policy","How CHAMSX collects, uses and protects your personal information.",privacy),("terms.html","Terms of Service","The terms that apply to your use of the CHAMSX website.",terms)]:
        body = phero("Legal", title, desc, [("Home","index.html"),(title,None)], "", "none", short=True)
        body += f'<section class="section section--light"><div class="container"><div class="grid4"><div style="margin-bottom:20px">{label("Document")}</div><article class="prose caps" style="border:0">{content}</article></div></div></section>'
        page(path, title, desc, "", body, [crumbs_ld([("Home",""),(title,path)])])

def build_404():
    body = phero("404", "This page has moved <span class='accent'>forward.</span>", "The page you are looking for does not exist or has been moved.", [("Home","index.html"),("Not found",None)], btn("Back to Home","index.html","blue") + btn("Contact","contact.html","ghost"), "blocks")
    doc = head("Page not found", "The page you are looking for could not be found.", "404.html").replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"') + header("") + f'<main id="main">{body}</main>' + footer()
    open(os.path.join(OUT, "404.html"), "w").write(doc)

def build_meta():
    pages = ["","services.html"] + [f"service-{s['slug']}.html" for s in SERVICES] + ["industries.html","work.html"] + [f"work-{p['slug']}.html" for p in PROJECTS] + ["about.html","build-your-idea.html","contact.html","privacy.html","terms.html"]
    open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE_URL}/{p}</loc><lastmod>2026-12-16</lastmod></url>\n" for p in pages) + "</urlset>\n")
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT,"site.webmanifest"),"w").write(json.dumps({"name":"CHAMSX","short_name":"CHAMSX","start_url":"index.html","display":"standalone","background_color":"#080A10","theme_color":"#080A10","icons":[{"src":"assets/brand/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"assets/brand/icon-512.png","sizes":"512x512","type":"image/png"}]}, indent=2))
    open(os.path.join(OUT,"assets/js/config.js"),"w").write(f'''/* CHAMSX site settings. Use VERIFIED details only. */
window.CHAMSX_CONFIG = {{
  email: "{EMAIL}",       // verified business email
  whatsappNumber: "",     // verified WhatsApp number with country code, digits only, e.g. 919XXXXXXXXX
  whatsappMessage: "Hello CHAMSX, I would like to discuss a project.",
  // Form delivery. Leave formEndpoint empty to use FormSubmit (formsubmit.co), which emails each enquiry to the address above.
  // The FIRST submission sends an activation email to that inbox: open it and click "Activate Form" once.
  // Alternative: Web3Forms. Set formEndpoint to "https://api.web3forms.com/submit" and paste the access key below.
  formEndpoint: "",
  formAccessKey: ""
}};
''')

def build_cms(cms_dir):
    os.makedirs(cms_dir, exist_ok=True)
    def w(name, header, rows):
        with open(os.path.join(cms_dir, name), "w", newline="") as f:
            cw = csv.writer(f); cw.writerow(header); cw.writerows(rows)
    w("services.csv",["Title","Slug","Number","Short Description","Introduction","Capabilities","Icon","SEO Title","SEO Description"],
      [[s["title"],s["slug"],s["num"],s["short"],s["intro"],"; ".join(c[0] for c in s["caps"]),s["icon"],f'{s["title"]} | CHAMSX',s["short"]] for s in SERVICES])
    w("industries.csv",["Title","Slug","Short Description","Solutions","Icon","SEO Title","SEO Description"],
      [[i["title"],i["slug"],i["short"],"; ".join(i["solutions"]),i["icon"],f'{i["title"]} Solutions | CHAMSX',i["short"]] for i in INDUSTRIES])
    w("projects.csv",["Name","Slug","Category","Status","Short Description","Challenge","Approach","Key Features","Technology Stack","Thumbnail","Project URL","Featured","SEO Title","SEO Description"],
      [[p["name"],p["slug"],p["category"],p["status"],p["short"],p["problem"],p["approach"],"; ".join(p["features"]),", ".join(p["stack"]),"","","yes" if n < 3 else "no",f'{p["name"]} | CHAMSX',p["short"]] for n,p in enumerate(PROJECTS)])
    w("insights.csv",["Title","Slug","Category","Excerpt","Body","Cover Image","Author","Published Date","SEO Title","SEO Description"],[])
    w("faq.csv",["Question","Answer","Order"],[[q,a,n+1] for n,(q,a) in enumerate(FAQ)])

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_home(); build_services(); build_industries(); build_work(); build_about(); build_idea(); build_contact(); build_legal(); build_404(); build_meta()
    if len(sys.argv) > 2: build_cms(sys.argv[2])
    print("ok", len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")
