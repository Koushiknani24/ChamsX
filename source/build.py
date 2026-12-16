"""CHAMSX static site generator (v2, Armory-inspired). Usage: python3 build.py <site_dir> [<cms_dir>]"""
import os, sys, json, html, csv, random, math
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

NAV = [("Home","index.html"),("About Us","about.html"),("Services","services.html"),("Our Work","work.html"),("Innovation","innovation.html"),("Contact","contact.html")]
SEARCH = '<meta name="claude:search" content="A dark, premium multi-page company website for CHAMSX, an AI-first software development company. Visitors browse six services, business types served, genuine projects with screenshots, a founder profile, a research partner and a project enquiry form. Isometric block-field hero, ASCII art animations, mono labels and electric-blue Forward X logo, similar to a modern AI agency template.">\n'

def head(title, desc, path, lds=None, og_type="website", scripts=""):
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
<link rel="icon" href="assets/brand/favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="assets/brand/icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png"><link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/inter-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/geist-mono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<script>try{{if(sessionStorage.getItem("cx-l")||matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("no-loader")}}catch(e){{}}</script>
{ld}<script src="assets/js/config.js"></script>
<script src="assets/vendor/lenis.min.js" defer></script>
<script src="assets/js/main.js" defer></script>
{scripts}</head>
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
    <a href="index.html" class="logo" aria-label="CHAMSX home"><img src="assets/brand/chamsx-logo-sm.webp" alt="CHAMSX" width="480" height="107"></a>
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
    quick = "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in [("Home","index.html"),("About","about.html"),("Services","services.html"),("Our Work","work.html"),("Innovation","innovation.html"),("Contact","contact.html")])
    assoc = f'<div class="footer__assoc"><span>Research partner</span><a href="{GARRF["url"]}" target="_blank" rel="noopener">{E(GARRF["name"])} ({GARRF["short"]}) {EXT}</a></div>'
    return f'''<footer class="footer">
  <div class="container">
    <div class="footer__grid">
      <div class="footer__brand"><img class="footer__logo" src="assets/brand/chamsx-logo-sm.webp" alt="CHAMSX" width="480" height="107" loading="lazy" decoding="async">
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
    <div class="footer__mark" aria-hidden="true" data-fx><img src="assets/brand/chamsx-logo.webp" alt="" width="1600" height="356" loading="lazy" decoding="async"></div>
  </div>
</footer>
</body>
</html>
'''

def page(path, title, desc, current, body, lds=None, og_type="website", scripts=""):
    open(os.path.join(OUT, path), "w").write(head(title, desc, path, lds, og_type, scripts) + header(current) + f'<main id="main">\n{body}\n</main>\n' + footer())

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

def work_rows(projects):
    out = []
    for p in projects:
        out.append(f'''<article class="row" data-cat="{p["cats"]}">
  <div class="row__thumb row__thumb--shot"><img src="assets/work/{p["shots"][0][0]}.webp" alt="" width="{p["shots"][0][2]}" height="{p["shots"][0][3]}" loading="lazy" decoding="async"></div>
  <div class="row__tag"><b>//{E(p["status"]).upper()}</b>{E(p["category"])}</div>
  <div><h3>{E(p["name"])}</h3><p>{E(p["short"])}</p></div>
  <span class="row__chev">{DCHEV}</span>
  <a class="cover" href="work-{p["slug"]}.html" aria-label="View project: {E(p["name"])}"></a>
</article>''')
    return "".join(out)

NODE_POS = [(8, 30), (23, 30), (38, 30), (53, 30), (68, 30), (84, 30), (84, 62)]
def node_flow():
    nodes = "".join(f'<button class="node" type="button" style="left:{x}%;top:{y}%" data-title="{E(t)}" data-text="{E(d)}" aria-pressed="false"><span class="node__box">{ic(i)}</span><span class="node__label">{E(t)}</span><span class="node__sub">step 0{n+1}</span></button>' for n, ((i, t, d), (x, y)) in enumerate(zip(JOURNEY, NODE_POS)))
    side = "".join(f"<span>{E(x)}</span>" for x in IDEA_LIST)
    return f'''<div class="canvas-ui rv">
  <div class="canvas-ui__bar"><span class="pill on">Idea mode</span><span class="pill">Build plan</span><span class="sp"></span><span class="pill"><span class="dot"></span> Live</span><span class="pill">chamsx / your-idea</span></div>
  <div class="canvas-ui__body">
    <div class="canvas-ui__side"><b>What we build</b>{side}</div>
    <div class="flow" data-flow><svg class="wires" aria-hidden="true"></svg>{nodes}
      <div class="flow__panel" aria-live="polite"><span class="avatar"><img src="assets/brand/chamsx-symbol.png" alt="" width="16" height="16"></span><div><b data-ftitle>{JOURNEY[0][1]}</b><p data-ftext>{E(JOURNEY[0][2])}</p></div></div>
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
    <div class="btn-row rv">{btn("Start a Project","contact.html","blue")}{btn("Discuss Your Idea","innovation.html","ghost")}</div>
  </div>
</section>'''

ORG_LD = {"@context":"https://schema.org","@type":"Organization","name":"CHAMSX","url":SITE_URL,"logo":SITE_URL+"/assets/brand/chamsx-app-icon.png","email":EMAIL,
  "slogan":"BUILD. AUTOMATE. GROW.","description":"AI-first software development and digital technology company.",
  "founder":{"@type":"Person","name":"Koushik Vulli","sameAs":[LINKEDIN]},
  "address":{"@type":"PostalAddress","streetAddress":"24-79-43, Gajuwaka","addressLocality":"Visakhapatnam","addressRegion":"Andhra Pradesh","addressCountry":"IN"}}

# ---------- Pages ----------
def build_home():
    svc_links = "".join(f'<a href="service-{s["slug"]}.html">{E(s["title"])}</a>' for s in SERVICES[:4])
    mq = "".join(f"<span>{E(x)}</span>" for x in ["Web & Mobile","Generative AI","AI Agents","Custom Software","SaaS","Automation","Cloud & DevOps","Data Intelligence"])
    nums = "".join(f'<div><p class="num"><span data-count="{n}">{n:02d}</span></p><p>{E(t)}</p></div>' for n, t in NUMBERS)
    body = f'''<section class="hero" aria-labelledby="hero-h">
  <canvas class="hero__canvas" data-blocks="hero" aria-hidden="true"></canvas><div class="hero__shade"></div><div class="hero__glow" aria-hidden="true"></div>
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
<div class="ticker" aria-label="Core services"><div class="container ticker__in"><nav class="ticker__svc">{svc_links}</nav><div class="hero__marquee" aria-hidden="true"><div class="marquee">{mq}{mq}</div></div></div></div>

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

<section class="section section--light" aria-labelledby="work-h"><div class="container">
  <div class="head"><div class="head__inner">{label("Our work")}<h2 id="work-h" class="h2" data-split>Ideas Engineered Into Reality.</h2><p class="lead rv">Real software, AI and data products, shown with real screenshots. Each one is labelled with its status.</p></div></div>
  <div class="rows rv-st">{work_rows(PROJECTS)}</div>
  <div class="rows-foot rv"><span>Genuine projects only. No invented clients or results.</span>{btn("View All Work","work.html","dark")}</div>
</div></section>

<section class="section section--dots" aria-labelledby="idea-h"><div class="container">
  <div class="head"><div class="head__inner">{label("Have an idea?")}<h2 id="idea-h" class="h2" data-split>Have an Idea? Let's Build Something Extraordinary.</h2><p class="lead rv">Every great product begins with an idea. Whether you are an entrepreneur with a new concept, a startup looking to develop an MVP or a business exploring an innovative digital solution, CHAMSX can help turn your vision into a real product.</p></div><div class="head__aside rv">{btn("Discuss Your Idea","innovation.html","blue")}</div></div>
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

SVC_BY_SLUG = {s["slug"]: s for s in SERVICES}
AUD_BY_KEY = {a["key"]: a for a in AUDIENCES}
SVC_ENQ = {"web-mobile-development":"web","ai-machine-learning":"ai","custom-software-saas":"software","automation-integration":"automation","cloud-devops":"cloud","data-digital-intelligence":"data"}

def contact_href(service=None, etype=None):
    q = []
    if etype: q.append("type=" + etype.replace(" ", "%20").replace("/", "%2F"))
    if service: q.append("service=" + service)
    return "contact.html" + ("?" + "&amp;".join(q) if q else "")

def status_badge(st):
    return f'<span class="badge badge--{st.split()[0].lower()}">{E(st)}</span>'

def arch_diagram():
    """Animated service architecture: the Forward X hub with six services in orbit."""
    pts = [(50, 9), (88, 30), (88, 70), (50, 91), (12, 70), (12, 30)]
    wires = "".join(f'<path class="arch__wire" d="M105 50 L{x*2.1:.1f} {y}" pathLength="1"/>' for x, y in pts)
    pulses = "".join(f'<circle class="arch__pulse" r="1.1"><animateMotion dur="2.7s" begin="{k*0.45}s" repeatCount="indefinite" path="M105 50 L{x*2.1:.1f} {y}"/></circle>' for k, (x, y) in enumerate(pts))
    nodes = "".join(f'''<a class="arch__node" href="#svc-{s["slug"]}" style="left:{x}%;top:{y}%"><span class="arch__ico">{ic(s["icon"])}</span><span class="arch__t"><small>{s["num"]}</small>{E(s["title"])}</span></a>''' for s, (x, y) in zip(SERVICES, pts))
    return f'''<div class="arch" data-arch>
  <svg class="arch__svg" viewBox="0 0 210 100" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><circle class="arch__ring" cx="105" cy="50" r="30"/><circle class="arch__ring arch__ring--2" cx="105" cy="50" r="44"/>{wires}{pulses}</svg>
  <div class="arch__hub" data-fx>{FX("fx--hub")}<small>CHAMSX</small></div>
  {nodes}
</div>'''

def audience_block(heading_tag="h2", hid="stage-h"):
    tabs = "".join(f'<button class="aud__tab{" is-active" if n == 0 else ""}" type="button" role="tab" id="aud-t-{a["key"]}" aria-controls="aud-p-{a["key"]}" aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}"><span class="aud__ico">{ic(a["icon"])}</span><span>{E(a["title"])}</span></button>' for n, a in enumerate(AUDIENCES))
    panels = ""
    for n, a in enumerate(AUDIENCES):
        types = "".join(f"<li>{E(t)}</li>" for t in a["types"])
        builds = "".join(f'<li><span class="aud__k">0{k+1}</span>{E(b)}</li>' for k, b in enumerate(a["builds"]))
        links = "".join(f'<a class="aud__svc" href="service-{sl}.html"><small>{SVC_BY_SLUG[sl]["num"]}</small>{E(SVC_BY_SLUG[sl]["title"])} {ARROW}</a>' for sl in a["svc"])
        panels += f'''<div class="aud__panel" role="tabpanel" id="aud-p-{a["key"]}" aria-labelledby="aud-t-{a["key"]}"{"" if n == 0 else " hidden"}>
  <div class="aud__who"><small>Who</small><ul class="aud__types">{types}</ul></div>
  <div class="aud__what"><small>What CHAMSX can build</small><ul class="aud__builds">{builds}</ul></div>
  <div class="aud__links"><small>Relevant services</small>{links}</div>
</div>'''
    return f'''<section class="section section--light" id="every-stage" aria-labelledby="{hid}"><div class="container">
  <div class="head"><div class="head__inner">{label("Businesses we serve")}<{heading_tag} id="{hid}" class="h2" data-split>Technology for Every Stage of Business.</{heading_tag}><p class="lead rv">From a freelancer's first website to an enterprise platform, CHAMSX isn't limited to one industry or company size. Choose where you are today to see what we can build.</p></div></div>
  <div class="aud rv" data-aud><div class="aud__tabs" role="tablist" aria-label="Business types">{tabs}</div><div class="aud__panels">{panels}</div></div>
</div></section>'''

# ---------- Services page (premium, v4) ----------
SVC_COPY = {
 "web-mobile-development": ("Digital experiences designed to look exceptional, work seamlessly and grow with your ambitions.",
    ["Business & corporate websites","Web applications","E-commerce","Android & iOS apps","UI/UX experiences"]),
 "ai-machine-learning": ("Intelligent systems that understand, automate and help solve real-world problems.",
    ["Generative AI apps","AI agents","Intelligent assistants","Chatbots","Machine learning","NLP & computer vision"]),
 "custom-software-saas": ("Purpose-built software and scalable products engineered around the way your business works.",
    ["Custom business software","SaaS platforms","ERP & CRM systems","Management applications","MVP development","Product engineering"]),
 "automation-integration": ("Connected workflows that reduce repetitive work and make everyday operations smarter.",
    ["Workflow automation","Business process automation","WhatsApp & email automation","API integrations","AI-powered workflows"]),
 "cloud-devops": ("Reliable cloud infrastructure and deployment systems built for performance and growth.",
    ["Cloud architecture","AWS solutions","Cloud deployment","Server management","CI/CD","Infrastructure optimization"]),
 "data-digital-intelligence": ("Transforming complex information into meaningful insights and better decisions.",
    ["Business intelligence","Data analytics","Interactive dashboards","Predictive analytics","Reporting & visualization"]),
}
SVC_SHORT = ["Web & Mobile","AI & ML","Software & SaaS","Automation","Cloud & DevOps","Data & Intelligence"]
QUALITY = [("Understanding","We begin by understanding your goals and requirements."),
           ("Thoughtful design","We focus on clarity, usability and purposeful experiences."),
           ("Engineering quality","We prioritize clean implementation, reliability and performance."),
           ("Continuous improvement","We refine, test and evolve solutions as needs change.")]
SVC_STEPS = [("Discover","Understand the problem and goals."),("Strategize","Identify the right direction."),("Design","Shape the experience."),
             ("Engineer","Build the solution."),("Validate","Test and refine."),("Launch & Evolve","Deploy and improve.")]
IDEA_THEMES = [("New ideas","Have a concept for a website, application, platform or digital product?","Let's explore it."),
               ("Research & experimentation","Exploring AI, machine learning, IoT, intelligent systems or another emerging technology?","Let's investigate what's possible."),
               ("Innovation & development","Have a unique problem or an unconventional idea that needs engineering?","Let's work towards a practical solution.")]
SVC_FAQ = [("What does CHAMSX develop?","CHAMSX develops websites, applications, AI solutions, custom software, automation systems, cloud infrastructure and data-driven products."),
  ("Can I approach CHAMSX with just an idea?","Absolutely. You can approach us with an early concept, a business challenge or an initial research idea. We can discuss the possibilities and suitable next steps."),
  ("Do you work with startups?","Yes. We can explore digital product ideas, MVPs and software solutions for startups and growing businesses."),
  ("Can you help with research and emerging technologies?","Yes. We welcome conversations around research-driven ideas, experimentation and emerging technology applications."),
  ("How does a project begin?","Start with an enquiry. We will understand your requirements, discuss the scope and propose an appropriate approach."),
  ("How do I get an estimate?","Project estimates depend on the requirements, complexity and expected scope. Share your idea with us to begin the discussion.")]

def vis_web():
    page = lambda m: f'''<div class="vweb__page{m}"><div class="vweb__nav vc" style="--d:1;--tx:-60px;--ty:-30px"><b></b><span></span><span></span><span></span></div>
      <div class="vweb__hero vc" style="--d:2;--tx:40px;--ty:-50px"><span class="t1"></span><span class="t2"></span><span class="bt"></span></div>
      <div class="vweb__cards"><div class="vc" style="--d:3;--tx:-50px;--ty:60px"></div><div class="vc" style="--d:4;--tx:0;--ty:80px"></div><div class="vc" style="--d:5;--tx:60px;--ty:50px"></div></div>
      <div class="vweb__split vc" style="--d:6;--tx:-40px;--ty:70px"><div class="vweb__img"></div><div class="vweb__txt"><span></span><span></span><span></span></div></div>
      <div class="vweb__foot vc" style="--d:7;--tx:30px;--ty:60px"></div></div>'''
    return f'''<div class="vis vweb" data-observe data-cycle="3800" aria-hidden="true">
  <div class="vweb__browser vc" style="--d:0;--tx:0;--ty:30px"><div class="vweb__bar"><i></i><i></i><i></i><span></span></div>{page("")}</div>
  <div class="vweb__phone"><div class="vweb__notch"></div>{page(" vweb__page--m")}</div>
  <div class="vweb__chip vweb__chip--a">Responsive</div><div class="vweb__chip vweb__chip--b"><i></i><i></i></div>
</div>'''

def vis_ai():
    ins = [(40,60),(40,120),(40,180),(40,240)]; h1 = [(130,90),(130,150),(130,210)]; core = (220,150); h2 = [(300,100),(300,200)]; outs = [(370,150)]
    edges = [(a,b) for a in ins for b in h1] + [(a,core) for a in h1] + [(core,b) for b in h2] + [(a,outs[0]) for a in h2]
    paths = "".join(f'<path id="vai-e{k}" class="vai__e" d="M{a[0]} {a[1]}L{b[0]} {b[1]}" pathLength="1" style="--d:{0.04*k:.2f}s"/>' for k,(a,b) in enumerate(edges))
    pul = "".join(f'<circle r="0" class="vai__p"><set attributeName="r" to="2.6" begin="{1.2+k*0.37:.2f}s"/><animateMotion dur="{1.6+(k%4)*0.3:.1f}s" begin="{1.2+k*0.37:.2f}s" repeatCount="indefinite"><mpath href="#vai-e{k}"/></animateMotion></circle>' for k in range(0,len(edges),2))
    nodes = "".join(f'<circle class="vai__n" cx="{x}" cy="{y}" r="7" style="--d:{0.3+k*0.06:.2f}s"/>' for k,(x,y) in enumerate(ins+h1+h2+outs))
    return f'''<div class="vis vai" data-observe data-pointer aria-hidden="true"><svg viewBox="0 0 410 300">{paths}{pul}{nodes}
  <g class="vai__core" style="--d:.9s"><circle cx="{core[0]}" cy="{core[1]}" r="34" class="vai__halo"/><circle cx="{core[0]}" cy="{core[1]}" r="22" class="vai__c"/>
  <circle cx="{core[0]}" cy="{core[1]}" r="22" class="vai__ring"/><circle cx="{core[0]}" cy="{core[1]}" r="22" class="vai__ring vai__ring--2"/></g>
  <text x="40" y="285" class="vai__t">INPUT</text><text x="220" y="285" class="vai__t" text-anchor="middle">PROCESS</text><text x="370" y="285" class="vai__t" text-anchor="end">OUTPUT</text></svg></div>'''

def vis_software():
    mods = ["Auth","API","Data","Billing","Admin","Reports"]
    off = [(-80,-60,-12),(0,-90,8),(90,-50,14),(-90,50,10),(10,80,-10),(80,60,-14)]
    m = "".join(f'<div class="vsw__m" style="--d:{k*0.12:.2f}s;--tx:{x}px;--ty:{y}px;--r:{r}deg"><i></i><span>{t}</span><b></b><b></b></div>' for k,(t,(x,y,r)) in enumerate(zip(mods,off)))
    return f'''<div class="vis vsw" data-observe aria-hidden="true"><div class="vsw__grid">{m}</div>
  <div class="vsw__core"><span>Unified platform</span><i></i></div><div class="vsw__links"><i></i><i></i><i></i></div></div>'''

def vis_auto():
    cols = ["Trigger","Process","AI step","Action","Output"]
    lanes = ""
    for L in range(3):
        y = 60 + L*80
        lanes += f'<path class="vau__path" d="M40 {y}H360" style="--l:{L}"/><path class="vau__flow" d="M40 {y}H360" style="--l:{L}"/>'
        lanes += "".join(f'<g class="vau__n" style="--k:{k};--l:{L}" transform="translate({40+k*80} {y})"><rect x="-13" y="-13" width="26" height="26" rx="{13 if k in (0,4) else 3}"/>{"<path d=\"M-5 0l4 4 7-8\" class=\"vau__ok\"/>" if k==4 else ""}</g>' for k in range(5))
    heads = "".join(f'<text x="{40+k*80}" y="18" text-anchor="middle" class="vau__t">{t.upper()}</text>' for k,t in enumerate(cols))
    return f'<div class="vis vau" data-observe aria-hidden="true"><svg viewBox="0 0 400 260">{heads}{lanes}</svg></div>'

def vis_cloud():
    servers = lambda n: "".join(f'<div class="vcl__s" style="--i:{i}"><i></i></div>' for i in range(n))
    return f'''<div class="vis vcl" data-observe aria-hidden="true">
  <div class="vcl__scene"><div class="vcl__stack">
    <div class="vcl__layer" style="--z:0"><span>Infrastructure</span>{servers(4)}</div>
    <div class="vcl__layer" style="--z:1"><span>Services</span>{servers(3)}</div>
    <div class="vcl__layer" style="--z:2"><span>Edge</span>{servers(2)}</div>
    <i class="vcl__beam" style="--b:0"></i><i class="vcl__beam" style="--b:1"></i><i class="vcl__beam" style="--b:2"></i>
  </div></div>
  <div class="vcl__deploy"><small>Deployment</small>{"".join(f'<div class="vcl__step" style="--k:{k}"><span>{t}</span><i><b></b></i></div>' for k,t in enumerate(["Build","Test","Deploy"]))}</div>
</div>'''

def vis_data():
    bars = "".join(f'<rect class="vda__bar" x="{14+k*22}" y="5" width="12" height="100" style="--h:{h};--d:{k*0.08:.2f}s"/>' for k,h in enumerate([.35,.55,.42,.7,.5,.82,.64,.9]))
    return f'''<div class="vis vda" data-observe data-update aria-hidden="true">
  <div class="vda__stream">{"".join(f'<i style="--k:{k}"></i>' for k in range(9))}</div>
  <div class="vda__dash">
    <div class="vda__kpis">{"".join(f'<div class="vda__kpi" style="--d:{k*0.12:.2f}s"><small></small><b></b><svg viewBox="0 0 60 18"><path d="M0 14L10 11L20 12L30 7L40 9L50 4L60 2" pathLength="1"/></svg></div>' for k in range(3))}</div>
    <div class="vda__charts">
      <div class="vda__panel"><svg viewBox="0 0 190 110" preserveAspectRatio="none">{bars}</svg></div>
      <div class="vda__panel vda__panel--line"><svg viewBox="0 0 160 110"><path class="vda__area" d="M0 90L25 70L50 78L75 46L100 54L125 26L160 14V110H0Z"/><path class="vda__line" d="M0 90L25 70L50 78L75 46L100 54L125 26L160 14" pathLength="1"/><circle class="vda__dot" cx="160" cy="14" r="4"/></svg></div>
      <div class="vda__panel vda__panel--ring"><svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="28" class="vda__track"/><circle cx="40" cy="40" r="28" class="vda__arc" pathLength="1"/></svg></div>
    </div>
  </div>
</div>'''

SVC_VIS = [vis_web, vis_ai, vis_software, vis_auto, vis_cloud, vis_data]

def svc_hero_vis():
    n = 6; pts = [(50 + 40*math.cos(math.radians(-90 + k*60)), 50 + 40*math.sin(math.radians(-90 + k*60))) for k in range(n)]
    lines = "".join(f'<line class="svh__l" data-k="{k}" x1="50" y1="50" x2="{x:.2f}" y2="{y:.2f}" pathLength="1" style="--k:{k}"/>' for k,(x,y) in enumerate(pts))
    hexa = '<polygon class="svh__hex" points="' + " ".join(f"{x:.2f},{y:.2f}" for x,y in pts) + '" pathLength="1"/>'
    nodes = "".join(f'<a class="svh__n" href="#svc-{s["slug"]}" data-k="{k}" style="left:{x:.2f}%;top:{y:.2f}%;--k:{k}"><span class="svh__cube"><i></i><i></i><i></i></span><small>{s["num"]}</small><b>{E(SVC_SHORT[k])}</b></a>' for k,((x,y),s) in enumerate(zip(pts,SERVICES)))
    return f'''<div class="svh" data-svh><svg class="svh__svg" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="40" class="svh__ring"/>{hexa}{lines}</svg>
  <div class="svh__core" data-ox-tilt>{ox3d("ox3d--svh", 10, "s")}</div>{nodes}</div>'''

def quality_vis():
    return '''<svg class="sq__svg" viewBox="0 0 320 320" aria-hidden="true">
  <g class="sq__g" data-k="0"><rect x="70" y="70" width="180" height="180" class="gd"/><circle cx="160" cy="160" r="6" class="gb"/><path d="M160 70v-20M160 270v-20M70 160H50M270 160h-20" class="g"/></g>
  <g class="sq__g" data-k="1"><rect x="70" y="70" width="180" height="180" class="g"/><path d="M70 104h180M128 104v146" class="g"/><rect x="146" y="124" width="84" height="38" class="gd"/><rect x="146" y="176" width="38" height="56" class="gd"/><rect x="192" y="176" width="38" height="56" class="gd"/><rect x="86" y="124" width="28" height="108" class="gd"/></g>
  <g class="sq__g" data-k="2"><path d="M160 44L268 106V230L160 292L52 230V106Z" class="g"/><path d="M52 106L160 168L268 106M160 168V292" class="g"/><path d="M106 137L160 168L214 137" class="gd"/><path d="M160 106L214 137L160 168L106 137Z" class="gbf"/></g>
  <g class="sq__g" data-k="3"><path d="M160 44L268 106V230L160 292L52 230V106Z" class="sq__fill"/><path d="M52 106L160 168L268 106M160 168V292" class="sq__edge"/><path d="M128 170l22 22 44-48" class="sq__check"/></g>
</svg>'''

def ideas_vis():
    s = 0.27; tx, ty = 200 - 956*s/2, 200 - 810*s/2
    xpts = [(int(a),int(b)) for poly in OX_DARK + [OX_LIGHT] for a,b in (p.split(",") for p in poly.split())]
    xp = [(tx + x*s, ty + y*s) for x,y in xpts]
    seen=set(); xp=[p for p in xp if not (round(p[0]),round(p[1])) in seen and not seen.add((round(p[0]),round(p[1])))]
    branches = "".join(f'<path class="sid__br" d="M200 200L{x:.1f} {y:.1f}" pathLength="1" style="--k:{k}"/>' for k,(x,y) in enumerate(xp))
    nodes = "".join(f'<circle class="sid__node" cx="{x:.1f}" cy="{y:.1f}" r="4" style="--k:{k}"/>' for k,(x,y) in enumerate(xp))
    mesh = "".join(f'<path class="sid__mesh" d="M{xp[k][0]:.1f} {xp[k][1]:.1f}L{xp[(k+3)%len(xp)][0]:.1f} {xp[(k+3)%len(xp)][1]:.1f}" pathLength="1"/>' for k in range(len(xp)))
    xs = f'<g transform="translate({tx:.1f} {ty:.1f}) scale({s})">' + "".join(f'<polygon class="sid__x sid__x--d" points="{p}"/>' for p in OX_DARK) + f'<polygon class="sid__x sid__x--l" points="{OX_LIGHT}"/></g>'
    return f'''<svg class="sid__svg" viewBox="0 0 400 400" aria-hidden="true">
  <g class="sid__g" data-k="0"><circle cx="200" cy="200" r="7" class="sid__seed"/></g>
  <g class="sid__g" data-k="1"><circle cx="200" cy="200" r="40" class="sid__wave"/><circle cx="200" cy="200" r="80" class="sid__wave sid__wave--2"/></g>
  <g class="sid__g" data-k="2">{branches}</g>
  <g class="sid__g" data-k="3">{mesh}{nodes}</g>
  <g class="sid__g" data-k="4">{xs}</g>
</svg>'''

def build_services():
    hero = f'''<section class="svhero" aria-labelledby="sh-h" data-cursor-page>
  <div class="abh__bg" aria-hidden="true"></div><span class="abh__trail" aria-hidden="true"></span>
  <div class="container svhero__grid">
    <div class="svhero__copy">{crumbs([("Home","index.html"),("Services",None)])}
      <p class="label abh__label">What we do</p>
      <h1 id="sh-h" class="abh__title svhero__title">{mline("Technology That")}{mline("Moves You Forward.", "Forward.")}</h1>
      <p class="lead abh__lead">From ambitious ideas to intelligent digital products, we engineer technology that helps businesses build, automate and grow.</p>
      <div class="btn-row abh__cta">{btn("Start a Project","contact.html","blue")}{btn("Explore Our Capabilities","#capabilities","ghost")}</div>
      <p class="svhero__meta abh__cta"><b>06</b> Core capabilities <span></span> One technology vision</p>
    </div>
    <div class="svhero__vis">{svc_hero_vis()}</div>
  </div>
  <a class="abh__scroll" href="#capabilities" aria-label="Scroll to capabilities"><span>Scroll</span><i aria-hidden="true"></i></a>
</section>'''
    rail = "".join(f'<a href="#svc-{s["slug"]}" data-k="{k}"><span>{s["num"]}</span><b>{E(SVC_SHORT[k])}</b></a>' for k,s in enumerate(SERVICES))
    rows = ""
    for k, s in enumerate(SERVICES):
        desc, caps = SVC_COPY[s["slug"]]
        chips = "".join(f"<li>{E(c)}</li>" for c in caps)
        rows += f'''<article class="sv{" sv--flip" if k % 2 else ""}" id="svc-{s["slug"]}" aria-labelledby="svc-{s["slug"]}-h">
  <div class="sv__vis clip-in" data-par="{-0.05 if k % 2 else 0.05}">{SVC_VIS[k]()}</div>
  <div class="sv__body"><p class="sv__num"><b>{s["num"]}</b> / 06</p>
    <h3 id="svc-{s["slug"]}-h" class="sv__title" data-split>{E(s["title"])}</h3>
    <p class="sv__desc rv">{E(desc)}</p><ul class="sv__caps rv-st">{chips}</ul>
    <a class="sv__go rv" href="service-{s["slug"]}.html">Explore service {ARROW}</a></div>
</article>'''
    services = f'''<section class="svs" id="capabilities" aria-labelledby="svs-h"><div class="container">
  <div class="svs__head">{label("Six core capabilities")}<h2 id="svs-h" class="h2" data-split>Everything You Need to Build What's Next.</h2>
    <p class="lead rv">Six connected capabilities. One team focused on engineering better digital solutions.</p></div>
  <div class="svs__wrap" data-svrail><nav class="svs__rail" aria-label="Services on this page"><i class="svs__line" aria-hidden="true"><i></i></i>{rail}</nav>
    <div class="svs__list">{rows}</div></div>
</div></section>'''
    qitems = "".join(f'<li class="sq__it" data-k="{k}"><span>{k+1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for k,(t,d) in enumerate(QUALITY))
    quality = f'''<section class="sq" aria-labelledby="sq-h" data-scrolly="4"><div class="sq__sticky"><div class="container sq__grid">
  <div class="sq__copy">{label("The quality behind our work")}<h2 id="sq-h" class="h2" data-split>Not Just Built. Thoughtfully Engineered.</h2>
    <p class="lead rv">Every solution begins with understanding the problem and ends with a focus on quality, reliability and real-world usability.</p>
    <ol class="sq__list">{qitems}</ol></div>
  <div class="sq__vis"><div class="sq__frame">{quality_vis()}<p class="sq__cap"><span>Concept</span><span>Product</span><i><i></i></i></p></div></div>
</div></div></section>'''
    process = journey(SVC_STEPS, "From idea to launch", "From First Thought to What's Next.", "sp-h", "abp--svc")
    themes = "".join(f'<li class="sid__th" tabindex="0"><span>{k+1:02d}</span><div><h3>{E(t)}</h3><p>{E(q)} <b>{E(a)}</b></p></div></li>' for k,(t,q,a) in enumerate(IDEA_THEMES))
    ideas = f'''<section class="sid" id="ideas" aria-labelledby="sid-h" data-scrolly="5"><div class="container sid__grid">
  <div class="sid__copy">{label("Ideas, research & innovation")}<h2 id="sid-h" class="h2" data-split>Have an Idea Beyond the Ordinary?</h2>
    <p class="sid__statement reveal-words">An idea. A challenge. An unexplored possibility. CHAMSX is ready to explore what's possible with you.</p>
    <p class="lead rv">Whether you're developing a new product, exploring an emerging technology, experimenting with AI or looking to turn a research concept into a practical solution, we are open to exploring innovative possibilities.</p>
    <ol class="sid__themes rv-st">{themes}</ol>
    <p class="sid__close rv">Your idea doesn't need to be fully developed. It just needs a starting point.</p>
    <div class="btn-row rv">{btn("Discuss Your Idea","innovation.html","blue")}{btn("Start a Project","contact.html","ghost")}</div></div>
  <div class="sid__vis"><div class="sid__stick">{ideas_vis()}<p class="sid__cap"><span data-sid-cap>An idea</span></p></div></div>
</div></section>'''
    faqs = "".join(f'''<div class="acc__it"><h3><button type="button" class="acc__q" id="acc-q{k}" aria-expanded="false" aria-controls="acc-a{k}"><span class="acc__n">{k+1:02d}</span><span class="acc__t">{E(q)}</span><i aria-hidden="true"></i></button></h3>
  <div class="acc__a" id="acc-a{k}" role="region" aria-labelledby="acc-q{k}"><div><p>{E(a)}</p></div></div></div>''' for k,(q,a) in enumerate(SVC_FAQ))
    faq = f'''<section class="sfaq" aria-labelledby="sfaq-h"><div class="container sfaq__grid">
  <div>{label("FAQ")}<h2 id="sfaq-h" class="h2" data-split>Questions Before We Build?</h2></div>
  <div class="acc rv" data-acc>{faqs}</div>
</div></section>'''
    cta = f'''<section class="abend" aria-labelledby="send-h"><div class="abend__geo" aria-hidden="true"><span></span><span></span><span></span></div><div class="abend__glow" aria-hidden="true"></div>
  <div class="container abend__in"><div class="abend__x" data-ox-tilt>{ox3d("ox3d--end", 12, "se")}</div>
    <h2 id="send-h" class="display abend__title" data-observe>{mline("Have Something")}{mline("in Mind?", "in Mind?")}</h2>
    <p class="lead rv">From a business challenge to an entirely new innovation, let's explore what technology can make possible.</p>
    <div class="btn-row rv">{btn("Let's Build Your Idea","innovation.html","blue")}{btn("Talk to CHAMSX","contact.html","ghost")}</div></div>
</section>'''
    body = hero + services + quality + process + ideas + faq + cta
    ld = {"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE_URL}/service-{s['slug']}.html","name":s["title"]} for i,s in enumerate(SERVICES)]}
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in SVC_FAQ]}
    page("services.html","Services","CHAMSX services: web and mobile development, AI and machine learning, custom software and SaaS, automation and integration, cloud and DevOps, and data and digital intelligence.","services.html",body,[ld, faq_ld, crumbs_ld([("Home",""),("Services","services.html")])])

def build_service_pages():
    for i, s in enumerate(SERVICES):
        caps = "".join(f'<div class="cap"><span class="n">{k+1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for k, (t, d) in enumerate(s["caps"]))
        outs = "".join(f'<div><span class="iso-ico">{iso_small(["spark","partner","scale"][k])}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for k, (t, d) in enumerate(s["outcomes"]))
        uses = "".join(f'<li><span>{k+1:02d}</span>{E(u)}</li>' for k, u in enumerate(s["uses"]))
        aud_cards = "".join(f'<div class="who"><span class="who__ico">{ic(AUD_BY_KEY[k]["icon"])}</span><h3>{E(AUD_BY_KEY[k]["title"])}</h3><p>{E(", ".join(AUD_BY_KEY[k]["builds"]))}.</p></div>' for k in s["aud"])
        projs = [p for p in PROJECTS if s["slug"] in p["svc"]]
        proj_html = ""
        if projs:
            proj_html = f'<section class="section section--light"><div class="container"><div class="head"><div class="head__inner">{label("Related work")}<h2 class="h2" data-split>Built with this service.</h2></div></div><div class="rows rv-st">{work_rows(projs)}</div></div></section>'
        nxt = SERVICES[(i + 1) % len(SERVICES)]
        body = phero(f"Service {s['num']}", E(s["title"]), E(s["intro"]), [("Home","index.html"),("Services","services.html"),(s["title"],None)],
                     btn("Start a Project", contact_href(s["slug"]), "blue") + btn("All Services","services.html","ghost"), "blocks", meta=f"<b>// {s['num']}</b><br>{len(s['caps'])} capabilities")
        body += f'''<section class="section section--dots"><div class="container">
  <div class="grid4" style="align-items:start"><div class="rv sx__side">{label("Capabilities")}<div class="sx__art sx__art--side" data-art>{SERVICE_ART[s["icon"]]()}</div></div>
  <div class="caps caps--2 rv-st">{caps}</div></div>
  <p class="support-note rv">{ic("check")}<span>{E(SUPPORT_NOTE)}</span></p>
</div></section>
<section class="section section--light"><div class="container">
  <div class="head"><div class="head__inner">{label("Who it's for")}<h2 class="h2" data-split>Practical, at every size.</h2><p class="lead rv">{E(s["short"])}</p></div></div>
  <div class="who-grid rv-st">{aud_cards}</div>
  <div class="uses rv"><small>Practical examples</small><ol>{uses}</ol></div>
</div></section>
<section class="section"><div class="container"><div class="head"><div class="head__inner">{label("What you can expect")}<h2 class="h2" data-split>Built for outcomes.</h2></div></div><div class="feat3 rv-st">{outs}</div></div></section>
{proj_html}
<section class="section"><div class="container"><div class="head"><div class="head__inner">{label("Our approach")}<h2 class="h2" data-split>From Concept to Creation.</h2></div></div>{tabs_block()}</div></section>
<section class="section--tight"><div class="container"><a class="next" href="service-{nxt["slug"]}.html"><div><small>Next service / {nxt["num"]}</small><b>{E(nxt["title"])}</b></div>{ARROW}</a></div></section>
{final_cta()}'''
        ld = {"@context":"https://schema.org","@type":"Service","name":s["title"],"description":s["short"],"provider":{"@type":"Organization","name":"CHAMSX","url":SITE_URL},"hasOfferCatalog":{"@type":"OfferCatalog","name":s["title"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":t}} for t,_ in s["caps"]]}}
        page(f"service-{s['slug']}.html", s["title"], s["short"], "services.html", body, [ld, crumbs_ld([("Home",""),("Services","services.html"),(s["title"],f"service-{s['slug']}.html")])])

def build_work():
    used = [st for st in STATUSES if any(p["status"] == st for p in PROJECTS)]
    fb = '<button type="button" class="filter is-active" data-cat="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" class="filter" data-cat="{st.split()[0].lower()}" aria-pressed="false">{E(st)}s</button>' for st in used)
    cards = ""
    for n, p in enumerate(PROJECTS):
        shot = p["shots"][0]
        stack = "".join(f"<li>{E(t)}</li>" for t in p["stack"][:5])
        cards += f'''<article class="pcard{" pcard--flag" if p["flagship"] else ""}" data-cat="{p["status"].split()[0].lower()}">
  <a class="pcard__media clip-in" href="work-{p["slug"]}.html" aria-label="View case study: {E(p["name"])}"><img src="assets/work/{shot[0]}.webp" alt="{E(shot[1])}" width="{shot[2]}" height="{shot[3]}" loading="{"eager" if n == 0 else "lazy"}" decoding="async"></a>
  <div class="pcard__body">
    <div class="pcard__meta">{status_badge(p["status"])}<span>{E(p["category"])}</span>{'<span class="pcard__flag">Flagship</span>' if p["flagship"] else ""}</div>
    <h2 class="pcard__title"><a href="work-{p["slug"]}.html">{E(p["name"])}</a></h2>
    <p>{E(p["short"])}</p>
    <ul class="tags">{stack}</ul>
    <a class="link" href="work-{p["slug"]}.html">Read the case study {ARROW}</a>
  </div>
</article>'''
    legend = "".join(f"<li>{status_badge(st)}</li>" for st in STATUSES)
    body = phero("Our Work", "Ideas Engineered Into <span class='accent'>Reality.</span>",
        "Software, AI and data products built by CHAMSX, shown with real screenshots and labelled with their true status.",
        [("Home","index.html"),("Our Work",None)], "", "reel", meta=f"<b>{len(PROJECTS):02d}</b> projects<br>Genuine work only")
    body += f'''<section class="section"><div class="container">
  <div class="filters rv" data-filters="#work-grid" role="group" aria-label="Filter projects by status">{fb}</div>
  <div class="pgrid" id="work-grid">{cards}</div>
  <div class="legend rv"><small>How we label work</small><ul>{legend}</ul><p>We only show projects with real information and real screenshots. More projects are added as their details are confirmed.</p></div>
</div></section>{final_cta()}'''
    page("work.html","Our Work","Genuine CHAMSX projects across AI, data and custom software, shown with real screenshots and clear status labels.","work.html",body,[crumbs_ld([("Home",""),("Our Work","work.html")])])
    for i, p in enumerate(PROJECTS):
        feats = "".join(f'<div class="cap" style="grid-template-columns:60px 1fr"><span class="n">{k+1:02d}</span><h3>{E(f)}</h3></div>' for k, f in enumerate(p["features"]))
        gal = "".join(f'<figure class="shot{" shot--phone" if w < 600 else ""} clip-in"><img src="assets/work/{f}.webp" alt="{E(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption>{E(alt)}</figcaption></figure>' for f, alt, w, h in p["shots"][1:])
        svcs = "".join(f'<a href="service-{sl}.html">{E(SVC_BY_SLUG[sl]["title"])}</a>' for sl in p["svc"])
        links = ""
        if p.get("live"): links += btn("View live project", p["live"], "blue", ' target="_blank" rel="noopener"')
        if p.get("repo"): links += btn("Source on GitHub", p["repo"], "ghost", ' target="_blank" rel="noopener"')
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        shot = p["shots"][0]
        body = phero(p["category"], E(p["name"]), E(p["short"]), [("Home","index.html"),("Our Work","work.html"),(p["name"],None)], links, "reel", meta=status_badge(p["status"]))
        body += f'''<section class="section section--tight"><div class="container">
  <figure class="case-shot clip-in"><img src="assets/work/{shot[0]}.webp" alt="{E(shot[1])}" width="{shot[2]}" height="{shot[3]}" decoding="async"></figure>
  <dl class="facts rv"><div><dt>Status</dt><dd>{E(p["status"])}</dd></div><div><dt>Category</dt><dd>{E(p["category"])}</dd></div><div><dt>Technology</dt><dd>{E(", ".join(p["stack"]))}</dd></div><div><dt>Services</dt><dd class="facts__links">{svcs}</dd></div></dl>
</div></section>
<section class="section section--light"><div class="container"><div class="grid4">
  <div style="padding-right:24px;margin-bottom:30px">{label("Case study")}</div>
  <div class="caps" style="border:0"><div class="prose rv"><h3>The challenge</h3><p>{E(p["problem"])}</p><h3>How it works</h3><p>{E(p["approach"])}</p><h3>Key features</h3></div>
  <div class="caps rv-st" style="margin-top:10px">{feats}</div></div>
</div></div></section>
{f'<section class="section"><div class="container"><div class="head"><div class="head__inner">{label("Screens")}<h2 class="h2" data-split>Inside the product.</h2></div></div><div class="gallery">{gal}</div></div></section>' if gal else ""}
<section class="section--tight"><div class="container"><a class="next" href="work-{nxt["slug"]}.html"><div><small>Next project</small><b>{E(nxt["name"])}</b></div>{ARROW}</a></div></section>
{final_cta()}'''
        ld = {"@context":"https://schema.org","@type":"CreativeWork","name":p["name"],"description":p["short"],"creator":{"@type":"Organization","name":"CHAMSX"},"keywords":", ".join(p["stack"]),"url":p.get("live","")}
        page(f"work-{p['slug']}.html", p["name"], p["short"], "work.html", body, [ld, crumbs_ld([("Home",""),("Our Work","work.html"),(p["name"],f"work-{p['slug']}.html")])], "article")

def garrf_block():
    themes = "".join(f'<li style="--i:{k}"><span>{k+1:02d}</span>{E(t)}</li>' for k, t in enumerate(GARRF["themes"]))
    mark = (f'<img src="{GARRF["logo"]}" alt="{E(GARRF["name"])} logo" loading="lazy">' if GARRF["logo"]
            else f'<span class="garrf__word">{GARRF["short"]}</span>')
    return f'''<section class="garrf" id="research" aria-labelledby="garrf-h"><canvas data-ascii="wave" aria-hidden="true"></canvas><div class="container">
  <div class="garrf__grid">
    <div class="garrf__intro">{label("Research partner")}<h2 id="garrf-h" class="h2" data-split>Research. Innovation. Technology.</h2>
      <p class="lead rv">CHAMSX values research-driven innovation and the practical application of emerging technologies. Through its research partnership with GopalKrishna Advanced Rural Research Foundation (GARRF), we aim to connect software engineering, artificial intelligence and emerging technologies with research, experimentation and meaningful innovation.</p></div>
    <a class="garrf__card rv" href="{GARRF["url"]}" target="_blank" rel="noopener" aria-label="Visit {E(GARRF["name"])} (opens in a new tab)">
      <div class="garrf__mark">{mark}</div>
      <div><small>Research partner</small><b>{E(GARRF["name"])}</b><span class="eco__link">garrf.in {EXT}</span></div>
    </a>
  </div>
  <div class="garrf__themes"><small>Research themes</small><ul class="rv-st">{themes}</ul></div>
</div></section>'''

# ---------- About page (premium, v4) ----------
OX_DARK = ["526,547 640,437 955,767 736,767", "215,0 465,270 343,364 100,110"]
OX_LIGHT = "0,808 207,809 780,236 915,371 936,0 544,1 663,120"
def ox_flat(cls="", label_txt=None):
    a = f' role="img" aria-label="{label_txt}"' if label_txt else ' aria-hidden="true"'
    return (f'<svg class="ox {cls}" viewBox="0 0 956 810"{a}>' + "".join(f'<polygon fill="#0050FF" points="{p}"/>' for p in OX_DARK)
            + f'<polygon fill="#03A3FF" points="{OX_LIGHT}"/></svg>')
def ox3d(cls="", layers=14, gid="a"):
    """The official CHAMSX X, extruded in CSS 3D: stacked copies of the exact logo geometry, with a lit front face."""
    back = []
    for k in range(layers, 0, -1):
        t = k / layers
        dk = f"hsl(222 100% {14 + 22*(1-t):.0f}%)"; lt = f"hsl(200 100% {18 + 26*(1-t):.0f}%)"
        back.append(f'<svg class="ox3d__l" viewBox="0 0 956 810" style="--z:{k}" aria-hidden="true">'
                    + "".join(f'<polygon fill="{dk}" points="{p}"/>' for p in OX_DARK) + f'<polygon fill="{lt}" points="{OX_LIGHT}"/></svg>')
    front = (f'<svg class="ox3d__f" viewBox="0 0 956 810" aria-hidden="true"><defs>'
             f'<linearGradient id="oxd-{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3D7BFF"/><stop offset=".45" stop-color="#0050FF"/><stop offset="1" stop-color="#0036B8"/></linearGradient>'
             f'<linearGradient id="oxl-{gid}" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0077D6"/><stop offset=".55" stop-color="#03A3FF"/><stop offset="1" stop-color="#7FD6FF"/></linearGradient>'
             f'<linearGradient id="oxs-{gid}" x1="0" y1="0" x2="1" y2="0" gradientUnits="userSpaceOnUse" gradientTransform="rotate(35)"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
             f'<clipPath id="oxc-{gid}">' + "".join(f'<polygon points="{p}"/>' for p in OX_DARK) + f'<polygon points="{OX_LIGHT}"/></clipPath></defs>'
             + "".join(f'<polygon fill="url(#oxd-{gid})" points="{p}"/>' for p in OX_DARK) + f'<polygon fill="url(#oxl-{gid})" points="{OX_LIGHT}"/>'
             + f'<g clip-path="url(#oxc-{gid})"><rect class="ox3d__sheen" x="-700" y="-200" width="420" height="1400" fill="url(#oxs-{gid})" transform="rotate(25)"/></g>'
             + "".join(f'<polygon class="ox3d__edge" points="{p}"/>' for p in OX_DARK) + f'<polygon class="ox3d__edge" points="{OX_LIGHT}"/></svg>')
    return f'<div class="ox3d {cls}" aria-hidden="true"><div class="ox3d__obj">{"".join(back)}{front}</div><div class="ox3d__floor"></div></div>'

def mline(txt, accent=None):
    inner = E(txt) if not accent else E(txt).replace(E(accent), f'<em>{E(accent)}</em>')
    return f'<span class="ml"><span>{inner}</span> </span>'

CHAMS_P = [("C","Conceptualize","Transforming ideas, challenges and opportunities into clear concepts and meaningful directions."),
           ("H","Harness","Harnessing technology, artificial intelligence, data and innovation to solve real-world problems."),
           ("A","Architect","Designing intelligent systems, scalable platforms and well-engineered digital solutions."),
           ("M","Modernize","Transforming traditional processes into smarter, more connected digital experiences."),
           ("S","Scale","Building adaptable and reliable technology that evolves alongside changing ambitions.")]
X_P = [("PLORE","Discover new technologies, opportunities and possibilities."),
       ("PERIMENT","Challenge conventional thinking through research, creativity and testing."),
       ("ECUTE","Transform ideas and concepts into practical solutions."),
       ("PAND","Unlock new capabilities, opportunities and growth."),
       ("CEL","Pursue engineering excellence, quality and continuous improvement."),
       ("PERIENCE","Create meaningful digital experiences for people and businesses.")]
VALUES = [("Innovation with purpose","Technology should solve meaningful problems and create practical value."),
          ("Intelligence in everything","Artificial intelligence and intelligent automation can create better ways of working."),
          ("Engineering without compromise","Quality, reliability, thoughtful architecture and performance matter."),
          ("Growth through technology","The right technology can transform how individuals and businesses operate."),
          ("Possibilities without limits","We encourage experimentation, continuous learning and ambitious thinking.")]
ABOUT_SVC = {"web-mobile-development":"Corporate websites, business websites, portfolios, e-commerce platforms, web applications, mobile applications and digital experiences.",
  "ai-machine-learning":"Generative AI applications, AI agents, chatbots, machine learning, NLP, computer vision and predictive intelligence.",
  "custom-software-saas":"Business software, SaaS platforms, ERP and CRM solutions, management systems, MVP development and product engineering.",
  "automation-integration":"Workflow automation, WhatsApp and email automation, API integrations, business process automation and AI-powered workflows.",
  "cloud-devops":"Cloud architecture, AWS services, deployment, infrastructure, CI/CD, migration, monitoring and optimization.",
  "data-digital-intelligence":"Business intelligence, analytics, dashboards, predictive analytics, reporting, data processing and visualization."}
ABOUT_AUD = ["Individuals and personal brands","Freelancers and professionals","Entrepreneurs and first-time founders","Startups and growing businesses",
  "Small and medium-sized enterprises","Family and local businesses","E-commerce businesses","Established companies","Educational institutions","Research teams and organizations"]
ABOUT_STEPS = [("Discover","Understand the problem, requirements and opportunity."),("Strategize","Identify the right solution and technical direction."),
  ("Design","Create intuitive and effective digital experiences."),("Engineer","Develop the solution using suitable technologies and architecture."),
  ("Validate","Test, refine and improve reliability and quality."),("Launch & Evolve","Deploy, monitor and continuously improve the solution.")]
RESEARCH_AREAS = ["Artificial Intelligence","Machine Learning","Natural Language Processing","Intelligent Systems","AI-powered Applications","Digital Intelligence","Emerging Technologies"]
PAPER = dict(title="AI News Hub: A Modular Real-Time System for Multi-Source News Aggregation, Clustering, Summarization, and Credibility Analysis",
  conf="14th International Conference on Intelligent Systems and Embedded Design (ISED 2026)", inst="National Institute of Technology Warangal",
  status="Accepted for presentation at ISED 2026", pid="2102", url="https://cms.nitw.ac.in/conference/ised2026/",
  note="The conference proceedings are intended for IEEE publication, subject to applicable publication requirements.")

def chams_art(k):
    # one small geometric illustration per principle (drawn in a 120x120 box)
    arts = [
      '<circle cx="60" cy="60" r="34" class="g"/><circle cx="60" cy="60" r="6" class="gb"/><path d="M60 26v-14M60 108v-14M26 60h-14M108 60h-14" class="g"/><circle cx="60" cy="60" r="20" class="gd"/>',
      '<path d="M20 92L60 28L100 92Z" class="g"/><path d="M60 28v64M40 60h40" class="gd"/><circle cx="60" cy="28" r="6" class="gb"/><circle cx="20" cy="92" r="4" class="g"/><circle cx="100" cy="92" r="4" class="g"/>',
      '<rect x="22" y="22" width="76" height="76" class="g"/><rect x="40" y="40" width="40" height="40" class="gd"/><path d="M22 22l18 18M98 22L80 40M22 98l18-18M98 98L80 80" class="g"/><rect x="54" y="54" width="12" height="12" class="gb"/>',
      '<rect x="16" y="70" width="22" height="30" class="g"/><rect x="49" y="50" width="22" height="50" class="g"/><rect x="82" y="26" width="22" height="74" class="gbf"/><path d="M27 62L60 42L93 18" class="gd"/>',
      '<rect x="48" y="48" width="24" height="24" class="gbf"/><rect x="34" y="34" width="52" height="52" class="g"/><rect x="18" y="18" width="84" height="84" class="gd"/>'
    ]
    return f'<svg viewBox="0 0 120 120" class="abc__svg" aria-hidden="true">{arts[k]}</svg>'

PGFX = ['<circle cx="60" cy="60" r="30" class="g"/><path d="M81 81l18 18" class="gb2"/><circle cx="60" cy="60" r="12" class="gd"/>',
        '<path d="M20 100L60 20L100 100Z" class="g"/><circle cx="60" cy="20" r="7" class="gb"/><path d="M40 60h40" class="gd"/>',
        '<rect x="18" y="26" width="84" height="68" rx="4" class="g"/><path d="M18 42h84" class="g"/><rect x="28" y="52" width="30" height="32" class="gbf"/><path d="M66 56h26M66 66h20M66 76h24" class="gd"/>',
        '<path d="M40 34L18 60L40 86M80 34L102 60L80 86" class="g"/><path d="M68 26L52 94" class="gb2"/>',
        '<circle cx="60" cy="60" r="40" class="g"/><path d="M40 62L54 76L82 46" class="gb2"/>',
        '<path d="M60 100V36" class="g"/><path d="M60 18L82 46H38Z" class="gbf"/><path d="M30 100h60" class="gd"/><path d="M44 82l-14 18M76 82l14 18" class="g"/>']
def journey(steps, lbl, heading, hid, cls=""):
    pitems = "".join(f'''<li class="abp__st" data-k="{k}"><span class="abp__dot" aria-hidden="true"></span><span class="abp__n">{k+1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>''' for k,(t,d) in enumerate(steps))
    pg = "".join(f'<svg viewBox="0 0 120 120" class="abp__g" data-k="{k}" aria-hidden="true">{g}</svg>' for k,g in enumerate(PGFX))
    return f'''<section class="abp {cls}" aria-labelledby="{hid}" data-scrolly="6"><div class="abp__sticky"><div class="container">
  <div class="abp__head"><div>{label(lbl)}<h2 id="{hid}" class="h2" data-split>{E(heading)}</h2></div><div class="abp__gfx" aria-hidden="true">{pg}</div></div>
  <div class="abp__track"><i class="abp__rail" aria-hidden="true"><i></i><b class="abp__pt"></b></i><ol class="abp__list">{pitems}</ol></div>
</div></div></section>'''

def build_about():
    # 1. Hero
    hero = f'''<section class="abh" aria-labelledby="ah-h" data-cursor-page>
  <div class="abh__bg" aria-hidden="true"></div><span class="abh__trail" aria-hidden="true"></span>
  <div class="container abh__grid">
    <div class="abh__copy">{crumbs([("Home","index.html"),("About Us",None)])}
      <p class="label abh__label">About CHAMSX</p>
      <h1 id="ah-h" class="abh__title">{mline("Engineering Possibilities.")}{mline("Creating What Comes Next.", "Comes Next.")}</h1>
      <p class="lead abh__lead">CHAMSX is an AI-first software and technology company building intelligent digital solutions that help transform ideas, simplify operations and create new possibilities through technology.</p>
      <div class="btn-row abh__cta">{btn("Explore Our Story","#story","blue")}{btn("Let's Build Your Idea","innovation.html","ghost")}</div>
    </div>
    <div class="abh__vis" data-ox-tilt>{ox3d("ox3d--hero", 16, "h")}</div>
  </div>
  <a class="abh__scroll" href="#story" aria-label="Scroll to our story"><span>Scroll</span><i aria-hidden="true"></i></a>
</section>'''
    # 2. Who we are
    nodes = [(70,60),(190,40),(300,110),(120,190),(250,230),(350,250),(170,320),(300,350)]
    links = [(0,1),(1,2),(0,3),(3,4),(2,4),(4,5),(3,6),(6,7),(5,7),(2,5)]
    cubes = "".join(f'<g class="abw__cube" style="--d:{k*0.7:.1f}s" transform="translate({x} {y})"><path d="M0 -16L14 -8L14 8L0 16L-14 8L-14 -8Z" class="g"/><path d="M-14 -8L0 0L14 -8M0 0V16" class="gd"/></g>' for k,(x,y) in enumerate(nodes))
    wires = "".join(f'<path id="abw-w{k}" class="abw__wire" d="M{nodes[a][0]} {nodes[a][1]}L{nodes[b][0]} {nodes[b][1]}"/>' for k,(a,b) in enumerate(links))
    pulses = "".join(f'<circle r="0" class="abw__pulse"><set attributeName="r" to="3" begin="{k*0.45:.2f}s"/><animateMotion dur="{3+k%3}s" begin="{k*0.45:.2f}s" repeatCount="indefinite"><mpath href="#abw-w{k}"/></animateMotion></circle>' for k in range(len(links)))
    who = f'''<section class="abw" id="story" aria-labelledby="abw-h"><div class="container abw__grid">
  <div class="abw__copy">{label("Who we are")}
    <h2 id="abw-h" class="h2" data-split>Technology With Purpose. <span class="accent">Innovation Without Boundaries.</span></h2>
    <div class="abw__text rv"><p class="abw__first">CHAMSX is built around a simple belief: technology should create meaningful possibilities.</p>
    <p>We bring together software engineering, artificial intelligence, automation and modern digital technologies to develop solutions that address real challenges.</p>
    <p>From transforming an early-stage idea into a digital product to helping businesses modernize their operations, we focus on building technology that is practical, adaptable and ready for what comes next.</p>
    <p>Our approach combines creative thinking, intelligent engineering and continuous innovation.</p></div>
    <p class="abw__statement rv" aria-label="Build. Automate. Grow."><span aria-hidden="true">We</span> <span class="abw__rot" aria-hidden="true"><b>Build.</b><b>Automate.</b><b>Grow.</b></span></p>
  </div>
  <div class="abw__vis clip-in" data-par="-0.08"><svg viewBox="0 0 420 400" class="abw__svg" aria-hidden="true"><g class="abw__grid-lines">{"".join(f'<path d="M0 {y}H420" />' for y in range(20,400,40))}</g>{wires}{pulses}{cubes}
    <g transform="translate(300 350)"><path d="M0 -22L19 -11L19 11L0 22L-19 11L-19 -11Z" class="gbf"/></g></svg>
    <p class="abw__cap">Ideas <i></i> Technology</p></div>
</div></section>'''
    # 3. CHAMS
    letters = "".join(f'<span data-k="{k}">{l}</span>' for k,(l,_,_) in enumerate(CHAMS_P))
    items = "".join(f'''<li class="abc__item" data-k="{k}"><div class="abc__art">{chams_art(k)}</div>
      <div class="abc__body"><span class="abc__n">{k+1:02d} / 05</span><h3><b>{l}</b><span class="ml"><span>{w[1:]}</span></span></h3><p>{E(d)}</p></div></li>''' for k,(l,w,d) in enumerate(CHAMS_P))
    chams = f'''<section class="abc" id="chams" aria-labelledby="abc-h" data-scrolly="5"><div class="abc__sticky"><div class="container">
  <div class="abc__head"><div>{label("The meaning behind CHAMS")}<h2 id="abc-h" class="h2" data-split>More Than a Name. A Way of Building.</h2></div>
    <p class="lead rv">Every letter in CHAMS represents a principle that shapes how we approach technology, engineering and innovation.</p></div>
  <div class="abc__letters" aria-hidden="true">{letters}<i class="abc__line"><i></i></i></div>
  <ol class="abc__list">{items}</ol>
</div></div></section>'''
    # 4. X philosophy
    pts = []
    for k in range(6):
        ang = math.radians(-90 + k*60)
        pts.append((50 + 41*math.cos(ang), 50 + 41*math.sin(ang)))
    xlines = "".join(f'<line class="abx__ray" data-k="{k}" x1="50" y1="50" x2="{x:.2f}" y2="{y:.2f}"/>' for k,(x,y) in enumerate(pts))
    ring = '<circle cx="50" cy="50" r="41" class="abx__ring"/><circle cx="50" cy="50" r="28" class="abx__ring abx__ring--in"/>'
    xbtns = "".join(f'<button type="button" class="abx__pt" data-k="{k}" style="left:{x:.2f}%;top:{y:.2f}%" aria-pressed="{"true" if k==0 else "false"}" aria-controls="abx-panel"><i aria-hidden="true"></i><span>e<b>X</b>{w}</span></button>' for k,((x,y),(w,_)) in enumerate(zip(pts,X_P)))
    xpanels = "".join(f'<div class="abx__item{" is-on" if k==0 else ""}" data-k="{k}"><span class="abx__n">{k+1:02d} / 06</span><h3><span class="ml"><span>e<b>X</b>{w}</span></span></h3><p>{E(d)}</p></div>' for k,(w,d) in enumerate(X_P))
    xph = f'''<section class="abx" id="x" aria-labelledby="abx-h"><div class="abx__amb" aria-hidden="true"><span></span><span></span><span></span></div><div class="container">
  <div class="abx__head">{label("The X philosophy")}<h2 id="abx-h" class="h2" data-split>X Represents What's Beyond.</h2>
    <p class="lead rv">X represents the possibilities beyond conventional boundaries. It reflects our belief in exploration, experimentation, execution and the continuous pursuit of what technology can achieve.</p></div>
  <div class="abx__grid" data-xphil>
    <div class="abx__stage"><svg class="abx__svg" viewBox="0 0 100 100" aria-hidden="true">{ring}{xlines}</svg>
      <div class="abx__core">{ox3d("ox3d--core", 10, "x")}</div>{xbtns}</div>
    <div class="abx__panel" id="abx-panel" aria-live="polite">{xpanels}</div>
  </div>
  <p class="abx__close reveal-words">X is not just where our name ends. It represents where possibilities begin.</p>
</div></section>'''
    # 5. Vision & mission
    rings = "".join(f'<circle cx="200" cy="200" r="{r}" class="abvm__ring" style="--d:{k*0.5}s"/>' for k,r in enumerate([40,80,120,160,196]))
    rays = "".join(f'<line x1="200" y1="200" x2="{200+190*math.cos(math.radians(a)):.1f}" y2="{200+190*math.sin(math.radians(a)):.1f}" class="abvm__ray" style="--d:{k*0.15:.2f}s"/>' for k,a in enumerate(range(-90,270,30)))
    blocks = "".join(f'<rect x="{40+c*84}" y="{40+r*84}" width="64" height="64" class="abvm__blk{" is-b" if (r,c) in [(1,1),(0,3),(3,2)] else ""}" style="--d:{(r+c)*0.12:.2f}s"/>' for r in range(4) for c in range(4))
    joins = "".join(f'<path d="M{72+c*84} {104+r*84}v20" class="abvm__j"/>' for r in range(3) for c in range(4)) + "".join(f'<path d="M{104+c*84} {72+r*84}h20" class="abvm__j"/>' for r in range(4) for c in range(3))
    vm = f'''<section class="abvm" aria-label="Vision and mission"><div class="container">
  <div class="abvm__row abvm__row--vision">
    <div class="abvm__vis clip-in" data-par="-0.06"><svg viewBox="0 0 400 400" aria-hidden="true">{rays}{rings}<circle cx="200" cy="200" r="10" class="abvm__core"/></svg></div>
    <div class="abvm__txt">{label("Our vision")}<p class="abvm__big reveal-words">To become a technology-driven force that enables individuals and businesses to achieve more through intelligent innovation, meaningful engineering and limitless possibilities.</p></div>
  </div>
  <div class="abvm__row abvm__row--mission">
    <div class="abvm__txt">{label("Our mission")}<p class="abvm__mid rv">To make advanced technology practical and accessible by developing intelligent software, AI-powered solutions and digital products that solve real problems, simplify operations and create lasting value.</p>
      <ul class="abvm__tags rv-st"><li>Practical</li><li>Accessible</li><li>Intelligent</li><li>Lasting value</li></ul></div>
    <div class="abvm__vis abvm__vis--grid clip-in" data-par="0.06"><svg viewBox="0 0 400 400" aria-hidden="true">{joins}{blocks}</svg></div>
  </div>
</div></section>'''
    # 6. Values
    vicons = ["spark","compass","scale","partner","spark"]
    vals = "".join(f'''<li class="abv__row rv" style="--i:{k}"><span class="abv__n">{k+1:02d}</span><span class="abv__ico">{iso_small(vicons[k])}</span>
      <h3>{E(t)}</h3><p>{E(d)}</p><i class="abv__div" aria-hidden="true"></i></li>''' for k,(t,d) in enumerate(VALUES))
    values = f'''<section class="abv" aria-labelledby="abv-h"><div class="container">
  <div class="abv__head">{label("Our core values")}<h2 id="abv-h" class="h2" data-split>Principles Behind Everything We Build.</h2></div>
  <ol class="abv__list">{vals}</ol>
</div></section>'''
    # 7. Services
    cards = "".join(f'''<a class="abs__card abs__card--{k+1} rv" href="service-{s["slug"]}.html">
      <div class="abs__art">{SERVICE_ART[s["icon"]]()}</div>
      <div class="abs__body"><span class="abs__n">{s["num"]}</span><h3>{E(s["title"])}</h3><p>{E(ABOUT_SVC[s["slug"]])}</p><span class="abs__go">Explore service {ARROW}</span></div></a>''' for k,s in enumerate(SERVICES))
    svcs = f'''<section class="abs" aria-labelledby="abs-h"><div class="container">
  <div class="head"><div class="head__inner">{label("What we do")}<h2 id="abs-h" class="h2" data-split>Six Capabilities. One Technology Vision.</h2>
    <p class="lead rv">We bring together complementary technology capabilities to design, build and evolve digital solutions for different needs and ambitions.</p></div>
    <div class="head__aside rv">{btn("Explore All Services","services.html","ghost")}</div></div>
  <div class="abs__grid">{cards}</div>
</div></section>'''
    # 8. Who we build for
    n = len(ABOUT_AUD)
    apos = [(4 + k*(92/(n-1)), 84 - (k/(n-1))**1.15*66) for k in range(n)]
    apath = "M" + " L".join(f"{x:.2f} {y:.2f}" for x,y in apos)
    anodes = "".join(f'<li class="abaud__node" style="left:{x:.2f}%;top:{y:.2f}%;--s:{0.55+k*0.06:.2f};--k:{k}"><i aria-hidden="true"></i><span>{E(t)}</span></li>' for k,((x,y),t) in enumerate(zip(apos,ABOUT_AUD)))
    aud = f'''<section class="abaud" id="who-we-build-for" aria-labelledby="abaud-h" data-scrolly="1"><div class="container">
  <div class="head"><div class="head__inner">{label("Who we build for")}<h2 id="abaud-h" class="h2" data-split>Technology for Every Stage of Ambition.</h2>
    <p class="lead rv">Different ideas require different technology. CHAMSX works across a range of business stages and digital needs.</p></div></div>
  <div class="abaud__map"><svg class="abaud__svg" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="abaud__base" d="{apath}"/><defs><clipPath id="abaud-c"><rect class="abaud__clip" x="-2" y="-5" width="0" height="110"/></clipPath></defs><path class="abaud__glow" d="{apath}" clip-path="url(#abaud-c)"/></svg>
    <div class="abaud__ends" aria-hidden="true"><span>An individual idea</span><span>A growing digital organisation</span></div>
    <ol class="abaud__nodes">{anodes}</ol></div>
</div></section>'''
    # 9. How we work
    process = journey(ABOUT_STEPS, "How we work", "From Understanding to Engineering.", "abp-h")
    # 10. Research
    chips = "".join(f'<li>{E(a)}</li>' for a in RESEARCH_AREAS)
    research = f'''<section class="abr" aria-labelledby="abr-h"><canvas data-ascii="wave" aria-hidden="true"></canvas><div class="abr__shade" aria-hidden="true"></div><div class="container abr__grid">
  <div class="abr__copy">{label("Research & innovation")}<h2 id="abr-h" class="h2" data-split>Curiosity Beyond Development.</h2>
    <p class="lead rv">We believe meaningful innovation comes from continuous learning, research and experimentation. Exploring emerging technologies helps us discover new ways to solve real-world problems.</p>
    <p class="abr__sub rv">Research focus areas</p><ul class="abr__chips rv-st">{chips}</ul></div>
  <article class="abr__doc clip-in" data-par="-0.05" aria-labelledby="abr-paper">
    <div class="abr__docbar"><span>Featured research</span><span class="abr__status"><i aria-hidden="true"></i>Accepted</span></div>
    <p class="abr__kind">Research paper</p>
    <h3 id="abr-paper">{E(PAPER["title"])}</h3>
    <dl class="abr__meta"><div><dt>Paper ID</dt><dd>{E(PAPER["pid"])}</dd></div><div><dt>Conference</dt><dd>{E(PAPER["conf"])}</dd></div><div><dt>Institution</dt><dd>{E(PAPER["inst"])}</dd></div><div><dt>Status</dt><dd>{E(PAPER["status"])}</dd></div></dl>
    <p class="abr__note">{E(PAPER["note"])}</p>
    <a class="abr__link" href="{PAPER["url"]}" target="_blank" rel="noopener">Conference website {EXT}<span class="sr-only"> (opens in a new tab)</span></a>
    <div class="abr__lines" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  </article>
</div></section>'''
    # 11. GARRF
    gmark = (f'<img src="{GARRF["logo"]}" alt="{E(GARRF["name"])} logo" loading="lazy">' if GARRF["logo"]
             else f'<span class="abg__word">{GARRF["short"]}</span>')
    garrf = f'''<section class="abg" id="research" aria-labelledby="abg-h"><div class="container">
  <div class="abg__pair rv" aria-label="CHAMSX and GARRF">
    <div class="abg__logo"><img src="assets/brand/chamsx-logo-sm.webp" alt="CHAMSX" width="480" height="107" loading="lazy"></div>
    <div class="abg__link" aria-hidden="true"><i></i><b>×</b><i></i></div>
    <div class="abg__logo abg__logo--g">{gmark}</div>
  </div>
  <div class="abg__body">{label("Research partner")}<h2 id="abg-h" class="h2" data-split>Research. Discovery. Innovation.</h2>
    <div class="abg__text rv"><p>CHAMSX believes meaningful innovation grows through research, experimentation and collaboration.</p>
    <p>Our research partnership with {E(GARRF["name"])} reflects a shared interest in exploring emerging technologies and connecting research with practical applications.</p></div>
    <div class="btn-row rv">{btn("Visit GARRF", GARRF["url"], "ghost", ' target="_blank" rel="noopener"')}</div></div>
</div></section>'''
    # 12. Founder (name last)
    founder = f'''<section class="abf" aria-labelledby="abf-h"><div class="abf__light" aria-hidden="true"></div><div class="container abf__grid">
  <div>{label("Founder")}<h2 id="abf-h" class="h2" data-split>Driven by Curiosity. Built Around Possibility.</h2></div>
  <div class="abf__body"><p class="lead rv">CHAMSX is driven by a passion for software engineering, artificial intelligence, emerging technologies and research-led innovation. The vision is to turn ambitious ideas into meaningful technology and create possibilities through intelligent engineering.</p>
    <div class="btn-row rv">{btn("Connect on LinkedIn", LINKEDIN, "ghost", ' target="_blank" rel="noopener"')}</div>
    <p class="abf__name rv">Koushik Vulli</p></div>
</div></section>'''
    # 13. Final CTA
    cta = f'''<section class="abend" aria-labelledby="abend-h"><div class="abend__geo" aria-hidden="true"><span></span><span></span><span></span></div><div class="abend__glow" aria-hidden="true"></div>
  <div class="container abend__in"><div class="abend__x" data-ox-tilt>{ox3d("ox3d--end", 12, "e")}</div>
    <h2 id="abend-h" class="display abend__title" data-observe>{mline("Possibilities Don't")}{mline("Build Themselves.", "Themselves.")}</h2>
    <p class="lead rv">Have an idea, a challenge or a vision for something better? Let's turn it into technology that moves you forward.</p>
    <div class="btn-row rv">{btn("Let's Build Your Idea","innovation.html","blue")}{btn("Explore Our Services","services.html","ghost")}</div></div>
</section>'''
    body = hero + who + chams + xph + vm + values + svcs + aud + process + research + garrf + founder + cta
    person = {"@context":"https://schema.org","@type":"Person","name":"Koushik Vulli","worksFor":{"@type":"Organization","name":"CHAMSX"},"sameAs":[LINKEDIN]}
    paper_ld = {"@context":"https://schema.org","@type":"ScholarlyArticle","name":PAPER["title"],"about":"Multi-source news aggregation, clustering, summarization and credibility analysis",
                "creativeWorkStatus":"Accepted for presentation","identifier":"ISED 2026 Paper ID " + PAPER["pid"],"publisher":{"@type":"Organization","name":"CHAMSX"},"isPartOf":{"@type":"Event","name":"ISED 2026","url":PAPER["url"]}}
    page("about.html","About Us","About CHAMSX: an AI-first software and technology company. Our story, the meaning of CHAMS and X, vision, values, research and the GARRF research partnership.","about.html",body,[ORG_LD, person, paper_ld, crumbs_ld([("Home",""),("About Us","about.html")])])


# ---------- Innovation page (replaces Let's Build Your Idea) ----------
import math as _m

INV_STAGES = [
  ("Discover", "Understand the idea, the problem behind it and the people it serves.",
   ["Conversations about goals and constraints", "A clear problem statement", "An initial scope"]),
  ("Research", "Study existing work, technologies and approaches before choosing a direction.",
   ["Literature and technology review", "Feasibility checks", "Choosing the right methods"]),
  ("Validate", "Test assumptions early with prototypes, experiments and honest feedback.",
   ["Proofs of concept", "Experiments and measurements", "Feedback loops"]),
  ("Develop", "Engineer the solution with clean, reliable and scalable implementation.",
   ["Iterative development", "Testing and refinement", "Documentation"]),
  ("Present", "Share the outcome as a working product, a demonstration or a research paper.",
   ["Demos and walkthroughs", "Technical reports", "Support for papers and presentations"]),
]
INV_CARDS = [
  ("proto", "Idea to Prototype", "Turn an early concept into a working proof of concept you can test.", "For founders, students and teams"),
  ("ai", "AI Research & Experiments", "Explore machine learning, NLP, computer vision and intelligent systems.", "Models, data and evaluation"),
  ("mvp", "MVP Development", "Build a focused first version that real users can try.", "Scope, build and launch"),
  ("chip", "Emerging Technology", "Investigate IoT, smart devices and new interfaces with practical engineering.", "Prototypes and feasibility"),
  ("mentor", "Research Mentorship", "Guidance for turning curiosity into structured, well-documented research.", "Direction, methods and review"),
  ("paper", "Papers & Presentations", "Support for documenting results, preparing demonstrations and presenting your work.", "Reports, demos and papers"),
]
INV_NET = [  # key, label, caption, desktop x%, y%, mobile x%, y%
  ("ideas", "Research ideas", "Shaping a question worth answering.", 12, 40, 24, 10),
  ("mentor", "Academic mentorship", "Guidance on direction, methods and structure.", 38, 17, 72, 27),
  ("exp", "Experimentation", "Testing approaches and measuring what works.", 33, 76, 27, 48),
  ("dev", "Technical development", "Building the system behind the research.", 64, 62, 70, 68),
  ("out", "Innovation outcomes", "Prototypes, papers and products that last.", 88, 30, 36, 89),
]
INV_EDGES = [("ideas","mentor"),("ideas","exp"),("mentor","exp"),("mentor","dev"),("exp","dev"),("dev","out"),("mentor","out")]

INV_ICONS = {
  "proto": '<path d="M16 4a8 8 0 0 0-4.6 14.5V22h9.2v-3.5A8 8 0 0 0 16 4Z"/><path d="M12.5 26h7M14 29h4"/><path d="M13 13l3 3 3-3" class="ic-g"/>',
  "ai": '<circle cx="7" cy="9" r="2.4"/><circle cx="7" cy="23" r="2.4"/><circle cx="25" cy="16" r="2.6" class="ic-g"/><circle cx="16" cy="16" r="2.4"/><path d="M9.2 10.2l4.6 4.4M9.2 21.8l4.6-4.4M18.4 16h4"/>',
  "mvp": '<path d="M16 3l11 6v14l-11 6-11-6V9z"/><path d="M5 9l11 6 11-6M16 15v14"/><path d="M16 15l11-6" class="ic-g"/>',
  "chip": '<rect x="9" y="9" width="14" height="14"/><rect x="13" y="13" width="6" height="6" class="ic-g"/><path d="M13 4v5M19 4v5M13 23v5M19 23v5M4 13h5M4 19h5M23 13h5M23 19h5"/>',
  "mentor": '<circle cx="10" cy="10" r="3.4"/><circle cx="23" cy="21" r="3.4" class="ic-g"/><path d="M4 26c.8-4.2 3-6.4 6-6.4 1.6 0 3 .6 4 1.8"/><path d="M13 10c6 0 10 3 10 7.6" stroke-dasharray="2 2.5"/>',
  "paper": '<path d="M8 3h12l6 6v20H8z"/><path d="M20 3v6h6"/><path d="M12 15h10M12 19h10M12 23h6" /><path d="M12 15h6" class="ic-g"/>',
}
def inv_icon(k):
    return f'<svg viewBox="0 0 32 32" aria-hidden="true">{INV_ICONS[k]}</svg>'

def _iso(x, y, z, s=14, cx=60, cy=64):
    return (round(cx + (x - y) * s * 0.866, 1), round(cy + (x + y) * s * 0.5 - z * s, 1))
def _pts(ps): return " ".join(f"{a},{b}" for a, b in ps)
def _box(x, y, z, w, d, h, cls="g", top="gt"):
    P = lambda a, b, c: _iso(a, b, c)
    top_f = [P(x,y,z+h), P(x+w,y,z+h), P(x+w,y+d,z+h), P(x,y+d,z+h)]
    left = [P(x,y+d,z), P(x+w,y+d,z), P(x+w,y+d,z+h), P(x,y+d,z+h)]
    right = [P(x+w,y,z), P(x+w,y+d,z), P(x+w,y+d,z+h), P(x+w,y,z+h)]
    return (f'<polygon points="{_pts(left)}" class="{cls} gs1"/><polygon points="{_pts(right)}" class="{cls} gs2"/>'
            f'<polygon points="{_pts(top_f)}" class="{cls} {top}"/>')
def _plate(x, y, z, w, d, cls="g"):
    P = lambda a, b: _iso(a, b, z)
    return f'<polygon points="{_pts([P(x,y),P(x+w,y),P(x+w,y+d),P(x,y+d)])}" class="{cls}"/>'

def inv_stage_art(k):
    if k == 0:  # Discover: a scanning lens over a plane
        rings = "".join(f'<ellipse cx="{_iso(0,0,0)[0]}" cy="{_iso(0,0,0)[1]}" rx="{r*1.25}" ry="{r*0.72}" class="{"gg" if r == 26 else "gd"}"/>' for r in (14, 26, 38))
        return _plate(-2.6, -2.6, 0, 5.2, 5.2, "g gp") + rings + f'<circle cx="{_iso(0,0,0)[0]}" cy="{_iso(0,0,0)[1]}" r="3.6" class="gb"/><path d="M{_iso(0,0,0)[0]} {_iso(0,0,0)[1]}V22" class="gg"/><circle cx="{_iso(0,0,0)[0]}" cy="20" r="2.4" class="ggf"/>'
    if k == 1:  # Research: stacked layers of knowledge
        return "".join(_plate(-2, -2, z, 4, 4, "g gp" + (" gpg" if z == 2.2 else "")) for z in (0, 1.1, 2.2)) + "".join(f'<path d="M{_iso(a,b,0)[0]} {_iso(a,b,0)[1]}V{_iso(a,b,2.2)[1]}" class="gd"/>' for a, b in ((-2,-2),(2,-2),(-2,2),(2,2)))
    if k == 2:  # Validate: a cube with a confirmed check
        c = _iso(0.5, 0.5, 3)
        return _plate(-2.4, -2.4, 0, 5, 5, "gd") + _box(-1, -1, 0, 3, 3, 3) + f'<path d="M{c[0]-9} {c[1]+1}l6 5 11-11" class="gg gw"/>'
    if k == 3:  # Develop: blocks assembled into a structure
        return _plate(-2.6, -2.6, 0, 5.4, 5.4, "gd") + _box(-2, 0, 0, 2, 2, 2) + _box(0, 0, 0, 2, 2, 2) + _box(0, -2, 0, 2, 2, 2) + _box(0, 0, 2, 2, 2, 2, "g", "gt gtg")
    # Present: a standing panel with a rising line
    a, b, c, d = _iso(-2, 0, 0), _iso(2, 0, 0), _iso(2, 0, 4), _iso(-2, 0, 4)
    pts = [_iso(-1.5 + i * 0.75, 0, 0.8 + v) for i, v in enumerate((0.2, 0.9, 0.6, 1.6, 2.6))]
    return (_plate(-2.8, -1.6, 0, 5.6, 3.6, "gd") + f'<polygon points="{_pts([a,b,c,d])}" class="g gpanel"/>'
            + f'<polyline points="{_pts(pts)}" class="gg gw"/>' + "".join(f'<circle cx="{p[0]}" cy="{p[1]}" r="1.8" class="ggf"/>' for p in pts[-1:]))

def inv_hero_fallback():
    """Static drawing of the 3D structure: used before WebGL loads, without WebGL and with reduced motion."""
    phi = (1 + 5 ** 0.5) / 2
    V = [(-1,phi,0),(1,phi,0),(-1,-phi,0),(1,-phi,0),(0,-1,phi),(0,1,phi),(0,-1,-phi),(0,1,-phi),(phi,0,-1),(phi,0,1),(-phi,0,-1),(-phi,0,1)]
    def rot(p, ax=.42, ay=.6):
        x, y, z = p
        y, z = y*_m.cos(ax) - z*_m.sin(ax), y*_m.sin(ax) + z*_m.cos(ax)
        x, z = x*_m.cos(ay) + z*_m.sin(ay), -x*_m.sin(ay) + z*_m.cos(ay)
        return x, y, z
    def proj(p, r):
        n = (p[0]**2 + p[1]**2 + p[2]**2) ** .5; x, y, z = rot((p[0]/n*r, p[1]/n*r, p[2]/n*r)); f = 9 / (9 - z)
        return (round(250 + x * 70 * f, 1), round(250 - y * 70 * f, 1), z)
    ico = [proj(v, 1.75) for v in V]
    edges = [(i, j) for i in range(12) for j in range(i+1, 12) if abs(sum((V[i][k]-V[j][k])**2 for k in range(3)) - 4) < .01]
    gold = "".join(f'<line x1="{ico[i][0]}" y1="{ico[i][1]}" x2="{ico[j][0]}" y2="{ico[j][1]}" class="ivf__g" style="opacity:{.45 + .4*((ico[i][2]+ico[j][2])/7+.5):.2f}"/>' for i, j in edges)
    gnodes = "".join(f'<circle cx="{x}" cy="{y}" r="{3.2 if z > 0 else 2.2}" class="ivf__gn"/>' for x, y, z in ico)
    O = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    octa = [proj(v, .95) for v in O]
    oe = [(i, j) for i in range(6) for j in range(i+1, 6) if sum(abs(O[i][k]+O[j][k]) for k in range(3)) > 0]
    blue = "".join(f'<line x1="{octa[i][0]}" y1="{octa[i][1]}" x2="{octa[j][0]}" y2="{octa[j][1]}" class="ivf__b"/>' for i, j in oe)
    faces = "".join(f'<polygon points="{octa[a][0]},{octa[a][1]} {octa[b][0]},{octa[b][1]} {octa[c][0]},{octa[c][1]}" class="ivf__glass"/>' for a, b, c in ((0,2,4),(4,2,1),(0,4,3),(3,4,1)))
    rnd = random.Random(11); outer = []
    for k in range(34):
        th, ph = rnd.uniform(0, 6.283), _m.acos(rnd.uniform(-1, 1))
        outer.append(proj((_m.sin(ph)*_m.cos(th), _m.cos(ph), _m.sin(ph)*_m.sin(th)), 2.75))
    links = []
    for i, a in enumerate(outer):
        near = sorted(range(len(outer)), key=lambda j: (outer[j][0]-a[0])**2 + (outer[j][1]-a[1])**2)[1:3]
        links += [f'<line x1="{a[0]}" y1="{a[1]}" x2="{outer[j][0]}" y2="{outer[j][1]}" class="ivf__l"/>' for j in near if j > i]
    onodes = "".join(f'<circle cx="{x}" cy="{y}" r="{2.4 if z > 0 else 1.6}" class="ivf__n"/>' for x, y, z in outer)
    dust = "".join(f'<circle cx="{rnd.uniform(10,490):.0f}" cy="{rnd.uniform(10,490):.0f}" r="{rnd.uniform(.6,1.4):.1f}" class="ivf__d{" ivf__d--g" if rnd.random() < .3 else ""}"/>' for _ in range(60))
    return (f'<svg class="ivf" viewBox="0 0 500 500" aria-hidden="true"><defs><radialGradient id="ivf-core"><stop offset="0" stop-color="#cfe8ff"/><stop offset=".25" stop-color="#258BFF" stop-opacity=".55"/><stop offset="1" stop-color="#258BFF" stop-opacity="0"/></radialGradient></defs>'
            f'{dust}{"".join(links)}{onodes}<circle cx="250" cy="250" r="120" fill="url(#ivf-core)" opacity=".55"/>{faces}{blue}{gold}{gnodes}<circle cx="250" cy="250" r="9" fill="#e6f3ff"/></svg>')

def _inv_net_svg(W, H, mob, seed):
    rnd = random.Random(seed)
    pos = {n[0]: ((n[5] if mob else n[3]) * W / 100, (n[6] if mob else n[4]) * H / 100) for n in INV_NET}
    far, near = [], []
    for k in range(40 if mob else 54):
        p = (rnd.uniform(16, W - 16), rnd.uniform(16, H - 16)); (far if k % 2 else near).append(p)
    def lines(pts, cls, n=2):
        out = []
        for i, a in enumerate(pts):
            for j in sorted(range(len(pts)), key=lambda j: (pts[j][0]-a[0])**2 + (pts[j][1]-a[1])**2)[1:n+1]:
                if j > i: out.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{pts[j][0]:.0f}" y2="{pts[j][1]:.0f}" class="{cls}"/>')
        return "".join(out)
    farsvg = lines(far, "ivn__fl") + "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(1.4,2.4):.1f}" class="ivn__fd"/>' for x, y in far)
    nearsvg = ""
    for x, y in near:
        k = min(pos, key=lambda q: (pos[q][0]-x)**2 + (pos[q][1]-y)**2); px, py = pos[k]
        if (px-x)**2 + (py-y)**2 < (230 if mob else 260)**2: nearsvg += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{px:.0f}" y2="{py:.0f}" class="ivn__nl" data-k="{k}"/>'
        nearsvg += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(2.2,3.6):.1f}" class="ivn__nd" data-k="{k}"/>'
    edges = ""
    for n, (a, b) in enumerate(INV_EDGES):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        mx, my = (x1 + x2) / 2 + (y2 - y1) * .12, (y1 + y2) / 2 - (x2 - x1) * .12
        d = f"M{x1:.0f} {y1:.0f}Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}"
        edges += (f'<path d="{d}" pathLength="1" class="ivn__e" data-a="{a}" data-b="{b}"/>'
                  f'<path d="{d}" pathLength="1" class="ivn__p" data-a="{a}" data-b="{b}" style="animation-delay:{-n*0.7:.1f}s"/>')
    rings = "".join(f'<circle cx="{pos[k][0]:.0f}" cy="{pos[k][1]:.0f}" r="{30 if mob else 34}" class="ivn__ring" data-k="{k}"/>' for k in pos)
    v = "m" if mob else "d"
    return (f'<svg class="ivn__far ivn__v--{v}" viewBox="0 0 {W} {H}" preserveAspectRatio="none" aria-hidden="true">{farsvg}</svg>'
            f'<svg class="ivn__svg ivn__v--{v}" viewBox="0 0 {W} {H}" preserveAspectRatio="none" aria-hidden="true">{nearsvg}{edges}{rings}</svg>')

def inv_network():
    btns = "".join(f'<button type="button" class="ivn__n{" is-act" if i == 0 else ""}" style="--x:{x}%;--y:{y}%;--mx:{mx}%;--my:{my}%" data-k="{k}" data-cap="{E(c)}" aria-pressed="{"true" if i == 0 else "false"}" data-cursor-label="Explore"><i></i><span>{E(t)}</span></button>'
                   for i, (k, t, c, x, y, mx, my) in enumerate(INV_NET))
    return (f'<div class="ivn" data-ivn><div class="ivn__frame">{_inv_net_svg(1000, 620, False, 7)}{_inv_net_svg(600, 760, True, 9)}'
            f'<div class="ivn__nodes">{btns}</div></div>'
            f'<p class="ivn__cap" aria-live="polite"><span>Focus</span> <b data-ivn-cap>{E(INV_NET[0][2])}</b></p></div>')

def inv_paper():
    t = PAPER["title"]; main_t, _, sub_t = t.partition(":")
    lines = lambda n, cls="": "".join(f'<i class="ivp__ln {cls}" style="--w:{w}%;--d:{k*0.09:.2f}s"></i>' for k, w in enumerate([96, 88, 93, 72, 90, 84, 60][:n]))
    pipe = ["Sources", "Aggregate", "Cluster", "Summarize", "Credibility"]
    diagram = '<div class="ivp__dia">' + "".join(f'<span style="--d:{k*0.12:.2f}s">{s}</span>' for k, s in enumerate(pipe)) + '</div>'
    bars = "".join(f'<i style="--h:{h}%;--d:{k*0.07:.2f}s"></i>' for k, h in enumerate([38, 62, 48, 80, 66, 92, 74]))
    return f'''<div class="ivp__stage" data-ivp><div class="ivp__stack" data-ivp-stack>
  <div class="ivp__sheet ivp__sheet--3" data-ivp-sheet="2" aria-hidden="true"><b class="ivp__mono">References</b>{lines(7, "is-thin")}{lines(5, "is-thin")}</div>
  <div class="ivp__sheet ivp__sheet--2" data-ivp-sheet="1" aria-hidden="true"><b class="ivp__mono">Fig. 1</b><div class="ivp__chart">{bars}<svg viewBox="0 0 100 40" preserveAspectRatio="none"><polyline points="0,34 16,26 32,29 48,16 64,19 80,8 100,11" /></svg></div>{lines(4, "is-thin")}</div>
  <article class="ivp__sheet ivp__sheet--1" data-ivp-sheet="0">
    <div class="ivp__top"><span class="ivp__mono">ISED 2026</span><span class="ivp__pill">Accepted for presentation</span></div>
    <span class="ivp__mono ivp__pid">Paper ID {E(PAPER["pid"])}</span>
    <p class="ivp__title">{E(main_t)}<span>{E(sub_t.strip())}</span></p>
    <div class="ivp__auth" aria-hidden="true"><i></i><i></i><i></i></div>
    <b class="ivp__mono" aria-hidden="true">Abstract</b>
    <div class="ivp__abs" aria-hidden="true">{lines(6)}<span class="ivp__hl"></span></div>
    <div aria-hidden="true">{diagram}</div>
  </article>
</div></div>'''

PAPER2 = dict(
  title="Machine Learning-Based Student Performance Prediction: A Comparative Study Using Ensemble Methods and Explainable AI",
  conf="14th International Conference on Intelligent Systems and Embedded Design (ISED-2026)", venue="NIT Warangal, India", pid="1281",
  domain="Machine Learning · Educational Data Mining · Explainable AI", presenter="Jaggupalli Deepak Varaha Venkat Sai",
  desc="A collaborative research project exploring machine learning and ensemble-based approaches for predicting student academic performance. The study compares multiple classification methods and uses Explainable AI (SHAP) to understand the factors behind each prediction.",
  highlights=["Prediction across three categories: Low, Medium and High", "Random Forest, Logistic Regression and XGBoost compared",
              "Ensemble learning and regression-assisted ordinal thresholds", "Class imbalance handled with SMOTE",
              "Leakage-aware data preprocessing", "Explainable AI with SHAP"])
# Illustrative only: model names come from the study, the shapes and bar lengths do not show its results.
IVR_MODELS = [("rf", "Random Forest"), ("lr", "Logistic Regression"), ("xgb", "XGBoost"), ("ens", "Ensemble")]
IVR_SHAP = [  # per-row illustrative impact for each model
  {"rf": .92, "lr": .7, "xgb": .96, "ens": .9}, {"rf": .62, "lr": .55, "xgb": .58, "ens": .6},
  {"rf": -.48, "lr": -.62, "xgb": -.44, "ens": -.5}, {"rf": .34, "lr": .42, "xgb": .38, "ens": .36},
  {"rf": -.26, "lr": -.18, "xgb": -.3, "ens": -.24}, {"rf": .16, "lr": -.12, "xgb": .2, "ens": .14}]

def ivr_visual():
    W, H = 300, 210
    def bound(model, x0, x1, ph):
        pts = []
        for k in range(0, 22):
            y = H * k / 21; x = x0 + (x1 - x0) * y / H
            if model == "rf": x = round((x0 + (x1 - x0) * (round(y / 30) * 30) / H) / 24) * 24 + 6; y = y
            elif model == "xgb": x += 13 * _m.sin(y / H * _m.pi * 1.6 + ph)
            elif model == "ens": x += 6 * _m.sin(y / H * _m.pi + ph)
            pts.append((round(x, 1), round(y, 1)))
        if model == "rf":  # turn the samples into a staircase
            st = [pts[0]]
            for a, b in zip(pts, pts[1:]):
                st += [(b[0], a[1]), b]
            pts = st
        return pts
    groups = ""
    for m, _ in IVR_MODELS:
        b1, b2 = bound(m, 34, 150, .3), bound(m, 140, 268, 1.1)
        P = lambda ps: " ".join(f"{x},{y}" for x, y in ps)
        low = [(0, 0)] + b1 + [(0, H)]
        mid = b1 + b2[::-1]
        high = b2 + [(W, H), (W, 0)]
        groups += (f'<g class="ivr__m" data-m="{m}"><polygon points="{P(low)}" class="ivr__rg ivr__rg--l"/><polygon points="{P(mid)}" class="ivr__rg ivr__rg--m"/>'
                   f'<polygon points="{P(high)}" class="ivr__rg ivr__rg--h"/><polyline points="{P(b1)}" class="ivr__bd"/><polyline points="{P(b2)}" class="ivr__bd ivr__bd--g"/></g>')
    rnd = random.Random(1281); pts = ""
    for cls, (cx, cy) in (("l", (62, 150)), ("m", (150, 108)), ("h", (238, 62))):
        for _ in range(15):
            x, y = cx + rnd.gauss(0, 26), cy + rnd.gauss(0, 22)
            pts += f'<circle cx="{min(max(x,6),W-6):.0f}" cy="{min(max(y,6),H-6):.0f}" r="3.4" class="ivr__pt ivr__pt--{cls}"/>'
    rows = ""
    for n, vals in enumerate(IVR_SHAP):
        v = vals["rf"]; data = " ".join(f'data-{m}="{vals[m]}"' for m, _ in IVR_MODELS)
        rows += f'<li><span>F{n+1}</span><b><i {data} class="{"is-neg" if v < 0 else ""}" style="transform:scaleX({v})"></i></b></li>'
    tabs = "".join(f'<button type="button" class="ivr__tab{" is-on" if i == 0 else ""}" data-model="{m}" aria-pressed="{"true" if i == 0 else "false"}" data-cursor-label="Compare">{E(t)}</button>' for i, (m, t) in enumerate(IVR_MODELS))
    return f'''<div class="ivr__stage" data-ivr-vis data-model="rf">
  <div class="ivr__panel">
    <div class="ivr__top"><span class="ivp__mono">ISED-2026 · Paper ID {E(PAPER2["pid"])}</span><span class="ivr__tag">Illustration</span></div>
    <div class="ivr__tabs" role="group" aria-label="Compare the models in the study">{tabs}</div>
    <div class="ivr__plot" aria-hidden="true"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="none">{groups}<g class="ivr__pts">{pts}</g></svg>
      <span class="ivr__ax ivr__ax--y">Ordinal score</span><span class="ivr__lg"><i class="l"></i>Low<i class="m"></i>Medium<i class="h"></i>High</span></div>
    <div class="ivr__shap" aria-hidden="true"><span class="ivp__mono">SHAP · feature impact</span><ul>{rows}</ul></div>
  </div>
</div>'''

def inv_research2():
    main_t, _, sub_t = PAPER2["title"].partition(":")
    hl = "".join(f"<li>{E(x)}</li>" for x in PAPER2["highlights"])
    return f'''<article class="ivr" data-ivr aria-labelledby="ivr-h">
  <div class="ivr__grid">
    <div class="ivr__text">
      <p class="inv-label" data-inv-label><i class="inv-line"></i><span data-inv-chars>Research collaboration 02</span></p>
      <h3 id="ivr-h" class="ivr__h" data-inv-head>{E(main_t)}</h3>
      <p class="ivr__sub" data-inv-fade>{E(sub_t.strip())}</p>
      <p class="ivr__attr" data-inv-fade><i aria-hidden="true"></i>Research conducted in collaboration with CHAMSX.</p>
      <p class="ivr__lead" data-inv-fade>{E(PAPER2["desc"])}</p>
      <dl class="ivp__meta ivr__meta" data-inv-fade>
        <div><dt>Conference</dt><dd>{E(PAPER2["conf"])}</dd></div>
        <div><dt>Venue</dt><dd>{E(PAPER2["venue"])}</dd></div>
        <div><dt>Paper ID</dt><dd>{E(PAPER2["pid"])}</dd></div>
        <div><dt>Domain</dt><dd>{E(PAPER2["domain"])}</dd></div>
        <div><dt>Presenter</dt><dd>{E(PAPER2["presenter"])}, with the paper's co-authors</dd></div>
        <div><dt>CHAMSX role</dt><dd>Research collaboration</dd></div>
      </dl>
    </div>
    <div class="ivr__side">
      {ivr_visual()}
      <div class="ivr__hl" data-inv-fade><span class="ivp__mono">Research highlights</span><ul>{hl}</ul></div>
    </div>
  </div>
</article>'''

def build_innovation():
    stages = "".join(f'''<li class="ivj__st" data-k="{n}">
  <span class="ivj__dot" aria-hidden="true"><i></i></span>
  <div class="ivj__art" aria-hidden="true"><svg viewBox="0 0 120 120">{inv_stage_art(n)}</svg></div>
  <div class="ivj__body"><span class="ivj__n">{n+1:02d}</span><h3 class="ivj__t">{E(t)}</h3><p>{E(d)}</p>
    <button type="button" class="ivj__more" aria-expanded="false" aria-controls="ivj-d{n}" data-cursor-label="Open"><span>How it works</span><i aria-hidden="true"></i></button>
    <div class="ivj__d" id="ivj-d{n}" role="region" aria-label="{E(t)} details"><div><ul>{"".join(f"<li>{E(x)}</li>" for x in more)}</ul></div></div>
  </div>
</li>''' for n, (t, d, more) in enumerate(INV_STAGES))
    cards = "".join(f'''<article class="ivc__card" data-ivc><div class="ivc__in">
  <span class="ivc__glow" aria-hidden="true"></span><span class="ivc__edge" aria-hidden="true"></span>
  <span class="ivc__n">{n+1:02d}</span><span class="ivc__ico">{inv_icon(k)}</span>
  <h3>{E(t)}</h3><p>{E(d)}</p><p class="ivc__more"><i aria-hidden="true"></i>{E(more)}</p>
</div></article>''' for n, (k, t, d, more) in enumerate(INV_CARDS))
    net_list = "".join(f"<li><b>{E(n[1])}</b> {E(n[2])}</li>" for n in INV_NET)
    flow = "".join(f'<li><span>{n+1:02d}</span>{E(t)}</li>' for n, (t, _, _) in enumerate(INV_STAGES))
    areas = "".join(f"<li>{E(a)}</li>" for a in RESEARCH_AREAS)
    body = f'''<div class="inv" data-cursor-label-root>
<div class="inv-bg" aria-hidden="true"><span class="inv-bg__grid"></span><span class="inv-bg__glow"></span></div>
<script>try{{var d=document.documentElement;if(d.classList.contains("no-loader")&&!matchMedia("(prefers-reduced-motion: reduce)").matches&&!sessionStorage.getItem("cx-inv"))d.classList.add("inv-in")}}catch(e){{}}</script>
<div class="inv-intro" aria-hidden="true"><div class="inv-intro__in"><span class="inv-intro__logo"><img src="assets/brand/chamsx-logo-sm.webp" alt="" width="240" height="53"></span><span class="inv-intro__line"><i></i></span><span class="inv-intro__t">Innovation</span></div></div>

<section class="ivh" aria-labelledby="ivh-h" data-tone="#080A10"><div class="container"><div class="ivh__grid">
  <div class="ivh__main">
    {crumbs([("Home","index.html"),("Innovation",None)])}
    <p class="inv-label" data-inv-label><i class="inv-line"></i><span data-inv-chars>Innovation &amp; research</span></p>
    <h1 id="ivh-h" class="ivh__title" data-inv-h1>Where Ideas Become <em>Innovation.</em></h1>
    <p class="ivh__lead" data-inv-in>A space for new ideas, research and experimentation. We help turn questions into prototypes, papers and products that move things forward.</p>
    <div class="btn-row ivh__cta" data-inv-in>{btn("Share Your Idea","contact.html","blue",' data-magnetic data-cursor-label="Start"')}{btn("Explore the Journey","#journey","ghost",' data-magnetic data-cursor-label="Scroll"')}</div>
    <ol class="ivh__flow" data-inv-in aria-label="The innovation journey">{flow}</ol>
  </div>
  <div class="ivh__vis" data-inv-hero>
    <div class="ivh__fallback">{inv_hero_fallback()}</div>
    <canvas class="ivh__canvas" aria-hidden="true"></canvas>
    <span class="ivh__c ivh__c--tl" aria-hidden="true"></span><span class="ivh__c ivh__c--br" aria-hidden="true"></span>
    <span class="ivh__tag" aria-hidden="true"><i></i>Idea <b>→</b> Innovation</span>
  </div>
</div></div>
<a class="ivh__scroll" href="#ivs" aria-label="Scroll to the next section"><i></i></a>
</section>

<section class="ivs" id="ivs" aria-label="Our approach" data-tone="#0A0D16"><div class="container">
  <p class="ivs__text" data-inv-scrub>Every innovation begins as a question. Some arrive as a sketch, some as a problem, some as pure curiosity. We give them structure, evidence and engineering until they become something real.</p>
</div></section>

<section class="ivc" aria-labelledby="ivc-h" data-tone="#0B1020"><div class="container">
  <div class="ivc__head"><div><p class="inv-label" data-inv-label><i class="inv-line"></i><span data-inv-chars>What we explore</span></p>
    <h2 id="ivc-h" class="ivc__h" data-inv-head>Where Innovation Takes Shape.</h2></div>
    <p class="ivc__lead" data-inv-fade>Six ways we work with founders, students, researchers and teams on ideas that don't have a blueprint yet.</p></div>
  <div class="ivc__grid">{cards}</div>
</div></section>

<section class="ivj" id="journey" aria-labelledby="ivj-h" data-tone="#080A10"><div class="container"><div class="ivj__grid">
  <div class="ivj__side"><p class="inv-label" data-inv-label><i class="inv-line"></i><span data-inv-chars>The innovation journey</span></p>
    <h2 id="ivj-h" class="ivj__h" data-inv-head>From Question to Contribution.</h2>
    <p class="ivj__lead" data-inv-fade>Five stages that take an idea from its first spark to something you can show the world.</p></div>
  <ol class="ivj__list"><span class="ivj__rail" aria-hidden="true"><i class="ivj__fill"></i></span>{stages}</ol>
</div></div></section>

<section class="ivm" id="mentorship" aria-labelledby="ivm-h" data-tone="#0A0E1A"><div class="container">
  <div class="ivm__head"><div><p class="inv-label" data-inv-label><i class="inv-line"></i><span data-inv-chars>Research mentorship</span></p>
    <h2 id="ivm-h" class="ivm__h" data-inv-head>Mentorship That Turns Curiosity Into Research.</h2></div>
    <p class="ivm__lead" data-inv-fade>For students, researchers and early innovators, we offer guidance that connects an idea to structured technical work, from choosing the problem to presenting the result.</p></div>
  {inv_network()}
  <ul class="ivm__list sr-only">{net_list}</ul>
</div></section>

<section class="ivp" id="research" aria-labelledby="ivp-h" data-tone="#0C0F16"><div class="container"><div class="ivp__grid">
  <div class="ivp__vis">{inv_paper()}</div>
  <div class="ivp__text"><p class="inv-label" data-inv-label><i class="inv-line"></i><span data-inv-chars>Research paper</span></p>
    <h2 id="ivp-h" class="ivp__h" data-inv-head>Research in Practice.</h2>
    <p class="ivp__lead" data-inv-fade>Our work on AI News Hub became a research paper, accepted for presentation at ISED 2026.</p>
    <dl class="ivp__meta" data-inv-fade>
      <div><dt>Paper</dt><dd>{E(PAPER["title"])}</dd></div>
      <div><dt>Paper ID</dt><dd>{E(PAPER["pid"])}</dd></div>
      <div><dt>Conference</dt><dd>{E(PAPER["conf"])}</dd></div>
      <div><dt>Host</dt><dd>{E(PAPER["inst"])}</dd></div>
      <div><dt>Status</dt><dd class="ivp__st">{E(PAPER["status"])}</dd></div>
    </dl>
    <p class="ivp__note" data-inv-fade>{E(PAPER["note"])}</p>
    <ul class="ivp__areas" data-inv-fade aria-label="Research areas">{areas}</ul>
    <div class="btn-row" data-inv-fade>{btn("View AI News Hub","work-ai-news-hub.html","ghost",' data-magnetic')}<a class="ivp__link" href="{PAPER["url"]}" target="_blank" rel="noopener" data-cursor-label="Visit">Conference website {EXT}</a></div>
  </div>
</div>
{inv_research2()}
<div class="ivp__more" data-inv-fade><a class="ivp__link" href="work.html" data-cursor-label="Explore">More Innovation {EXT}</a></div>
</div></section>

<section class="ivend" aria-labelledby="ivend-h" data-tone="#080A10">
  <div class="ivend__rings" aria-hidden="true"><span></span><span></span><span></span></div>
  <div class="container ivend__in"><p class="inv-label" data-inv-label><i class="inv-line"></i><span data-inv-chars>Start here</span></p>
    <h2 id="ivend-h" class="ivend__h" data-inv-head>Have an Idea Worth <em>Exploring?</em></h2>
    <p class="ivend__lead" data-inv-fade>Bring a question, a concept or a research direction. It doesn't need to be finished. It just needs a starting point.</p>
    <div class="btn-row ivend__cta" data-inv-fade>{btn("Share Your Idea","contact.html","blue",' data-magnetic data-cursor-label="Start"')}{btn("Discuss Research", contact_href(None, "Research / Academic"),"ghost",' data-magnetic data-cursor-label="Talk"')}</div>
  </div>
</section>
</div>'''
    scripts = ('<script src="assets/vendor/gsap.min.js" defer></script>\n<script src="assets/vendor/ScrollTrigger.min.js" defer></script>\n'
               '<script src="assets/vendor/SplitText.min.js" defer></script>\n<script src="assets/js/innovation.js" defer></script>\n')
    page("innovation.html", "Innovation", "Innovation and research at CHAMSX: new ideas, AI research and experimentation, research mentorship, and the journey from discovery to a working result.",
         "innovation.html", body, [crumbs_ld([("Home",""),("Innovation","innovation.html")])], scripts=scripts)

def opts(items, values=None, placeholder="Select an option"):
    return f'<option value="" selected>{placeholder}</option>' + "".join(f'<option value="{E(v)}">{E(t)}</option>' for t, v in zip(items, values or items))

def build_contact():
    svc_opts = opts([s["title"] for s in SERVICES] + ["Not Sure Yet"], [s["slug"] for s in SERVICES] + ["not-sure"])
    def field(name, lab, kind="input", type_="text", req=True, full=False, extra="", options="", hint=""):
        r = '<span class="req" aria-hidden="true">*</span>' if req else '<span class="opt">Optional</span>'
        rq = ' required aria-required="true"' if req else ""; fid = f"f-{name}"
        if kind == "select": ctl = f'<select id="{fid}" name="{name}"{rq} aria-describedby="{fid}-e">{options}</select>'
        elif kind == "textarea": ctl = f'<textarea id="{fid}" name="{name}"{rq} aria-describedby="{fid}-e" {extra}></textarea>'
        else: ctl = f'<input id="{fid}" name="{name}" type="{type_}"{rq} aria-describedby="{fid}-e" {extra}>'
        return f'<div class="field{" field--full" if full else ""}"><label for="{fid}">{lab}{r}</label>{ctl}<span class="field__error" id="{fid}-e"></span></div>'
    form = f'''<form class="form form--c" data-enquiry novalidate aria-label="Project enquiry">
  <div class="form__grid">
    {field("name","Full Name",extra='autocomplete="name" maxlength="100"')}
    {field("email","Business Email",type_="email",extra='autocomplete="email" maxlength="160" inputmode="email"')}
    {field("phone","Phone Number",type_="tel",req=False,extra='autocomplete="tel" maxlength="20" inputmode="tel"')}
    {field("company","Company / Business Name",req=False,extra='autocomplete="organization" maxlength="120"')}
    {field("enquiry_type","Enquiry Type","select",options=opts(ENQUIRY_TYPES))}
    {field("service","Service Required","select",options=svc_opts)}
    {field("budget","Project Budget","select",req=False,options=opts(BUDGETS,placeholder="Prefer not to say"))}
    {field("timeline","Expected Timeline","select",req=False,options=opts(TIMELINES,placeholder="Not decided"))}
    {field("description","Project Description","textarea",full=True,extra='maxlength="4000" minlength="20" rows="6" placeholder="What are you building, who is it for, and what would success look like?"')}
    <div class="hp" aria-hidden="true"><label for="f-honey">Leave this field empty</label><input id="f-honey" name="_honey" type="text" tabindex="-1" autocomplete="off"></div>
  </div>
  <div class="form__foot"><small>By sending, you agree to our <a href="privacy.html">Privacy Policy</a>. We only use your details to reply to your enquiry.</small>
    <button type="submit" class="btn btn--blue"><span class="btn__icon">{CHEV}{CHEV}<span class="spinner"></span></span><span class="btn__label">Send Enquiry</span></button></div>
  <div class="form__status" role="status" aria-live="polite"></div>
</form>'''
    body = f'''<section class="chero" aria-labelledby="ch-h"><div class="container">
  {crumbs([("Home","index.html"),("Contact",None)])}
  <div class="cwrap">
    <div class="cwrap__left">{label("Contact")}
      <h1 id="ch-h" class="chero__title" data-split>Let's Talk About What You're <span class="accent">Building.</span></h1>
      <p class="lead fade-up d1">Tell us about your project, product idea or business challenge. Every enquiry is read personally, and you'll receive a confirmation with your reference number.</p>
      <ul class="cinfo fade-up d2">
        <li><span class="cinfo__ico">{ic("mail")}</span><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li data-wa-row hidden><span class="cinfo__ico">{ic("chat")}</span><div><small>WhatsApp</small><a href="#" data-whatsapp hidden>Chat with us</a></div></li>
        <li><span class="cinfo__ico">{ic("pin")}</span><div><small>Location</small><address>{"<br>".join(E(l) for l in ADDRESS_LINES)}</address></div></li>
        <li><span class="cinfo__ico">{LI}</span><div><small>Founder</small><a href="{LINKEDIN}" target="_blank" rel="noopener">Koushik on LinkedIn ↗</a></div></li>
      </ul>
    </div>
    <div class="cwrap__right fade-up d1">{form}</div>
  </div>
</div></section>'''
    ld = {"@context":"https://schema.org","@type":"ContactPage","name":"Contact CHAMSX","url":SITE_URL+"/contact.html","about":ORG_LD}
    page("contact.html","Contact","Contact CHAMSX about a website, app, AI solution, custom software, automation, cloud or data project. You'll receive a confirmation with a reference number.","contact.html",body,[ld, crumbs_ld([("Home",""),("Contact","contact.html")])])


def build_legal():
    privacy = f'''<p><em>Last updated: 16 December 2026. This policy is a starting template and should be reviewed by a qualified legal professional before publication.</em></p>
<h2>1. Who we are</h2><p>CHAMSX ("we", "us", "our") is a software development and digital technology company located at {E(", ".join(ADDRESS_LINES))}. You can contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>. This policy explains how we collect, use and protect personal information when you use this website.</p>
<h2>2. Information we collect</h2><ul><li><b>Information you provide:</b> when you submit our enquiry form, we collect your name, company name, email address, phone number, project details, budget range and timeline.</li><li><b>Usage information:</b> our hosting provider may automatically record technical information such as browser type, device and pages visited, to keep the website secure and working.</li></ul>
<h2>3. How we use your information</h2><ul><li>To respond to your enquiry and discuss your project.</li><li>To prepare proposals and provide our services.</li><li>To maintain the security and performance of our website.</li><li>To comply with legal obligations.</li></ul><p>We do not sell your personal information.</p>
<h2>4. Legal basis</h2><p>We process your information with your consent, to take steps at your request before entering into a contract, and for our legitimate interests in operating our business, in accordance with applicable law including India's Digital Personal Data Protection Act, 2023.</p>
<h2>5. Sharing</h2><p>We share information only with service providers who help us operate this website and process enquiries (for example, our hosting provider and our transactional email provider, which delivers enquiries to our inbox and sends you a confirmation), and only as needed for those purposes, or where required by law.</p>
<h2>6. Retention</h2><p>We keep enquiry information only for as long as needed to respond to you, provide our services, or meet legal requirements.</p>
<h2>7. Your rights</h2><p>You may request access to, correction of, or deletion of your personal information, and you may withdraw consent at any time, by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>8. Security</h2><p>We use reasonable technical and organisational measures to protect your information, including encrypted (HTTPS) transmission of form submissions.</p>
<h2>9. Third-party links</h2><p>Our website links to other websites, such as LinkedIn and our research partner. We are not responsible for the privacy practices of those websites.</p>
<h2>10. Changes</h2><p>We may update this policy from time to time. The latest version will always be available on this page.</p>'''
    terms = f'''<p><em>Last updated: 16 December 2026. These terms are a starting template and should be reviewed by a qualified legal professional before publication.</em></p>
<h2>1. Acceptance</h2><p>By accessing or using the CHAMSX website, you agree to these Terms of Service. If you do not agree, please do not use the website.</p>
<h2>2. Use of the website</h2><p>You agree to use this website lawfully and not to attempt to disrupt, damage or gain unauthorised access to it or its related systems.</p>
<h2>3. Information on this website</h2><p>Content on this website is provided for general information about CHAMSX and its services. It does not constitute a binding offer. Any services are provided under a separate written agreement.</p>
<h2>4. Project labels</h2><p>Each project on this website is labelled with its status, such as completed project, academic project, research prototype, demonstration or conceptual project. Labels describe the nature of the work and do not imply a client relationship unless stated.</p>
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
    pages = ["","services.html"] + [f"service-{s['slug']}.html" for s in SERVICES] + ["work.html"] + [f"work-{p['slug']}.html" for p in PROJECTS] + ["about.html","innovation.html","contact.html","privacy.html","terms.html"]
    open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE_URL}/{p}</loc><lastmod>2026-12-16</lastmod></url>\n" for p in pages) + "</urlset>\n")
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT,"site.webmanifest"),"w").write(json.dumps({"name":"CHAMSX","short_name":"CHAMSX","start_url":"index.html","display":"standalone","background_color":"#080A10","theme_color":"#080A10","icons":[{"src":"assets/brand/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"assets/brand/icon-512.png","sizes":"512x512","type":"image/png"}]}, indent=2))
    open(os.path.join(OUT,"assets/js/config.js"),"w").write(f'''/* CHAMSX site settings (public). Use VERIFIED details only. Never put API keys here. */
window.CHAMSX_CONFIG = {{
  email: "{EMAIL}",       // verified business email (shown on the site)
  whatsappNumber: "",     // verified WhatsApp number with country code, digits only, e.g. 919XXXXXXXXX
  whatsappMessage: "Hello CHAMSX, I would like to discuss a project.",
  // Enquiries are sent to the site's own serverless endpoint (api/contact.js), which emails through Resend.
  // RESEND_API_KEY, CONTACT_TO and CONTACT_FROM are set as Vercel environment variables, never in this file.
  formEndpoint: "/api/contact"
}};
''')

def build_cms(cms_dir):
    os.makedirs(cms_dir, exist_ok=True)
    def w(name, header, rows):
        with open(os.path.join(cms_dir, name), "w", newline="") as f:
            cw = csv.writer(f); cw.writerow(header); cw.writerows(rows)
    w("services.csv",["Title","Slug","Number","Short Description","Introduction","Capabilities","Icon","SEO Title","SEO Description"],
      [[s["title"],s["slug"],s["num"],s["short"],s["intro"],"; ".join(c[0] for c in s["caps"]),s["icon"],f'{s["title"]} | CHAMSX',s["short"]] for s in SERVICES])
    w("business-types.csv",["Title","Key","Types","What we build","Services"],
      [[a["title"],a["key"],"; ".join(a["types"]),"; ".join(a["builds"]),"; ".join(a["svc"])] for a in AUDIENCES])
    w("projects.csv",["Name","Slug","Category","Status","Short Description","Challenge","Approach","Key Features","Technology Stack","Thumbnail","Project URL","Featured","SEO Title","SEO Description"],
      [[p["name"],p["slug"],p["category"],p["status"],p["short"],p["problem"],p["approach"],"; ".join(p["features"]),", ".join(p["stack"]),f'assets/work/{p["shots"][0][0]}.webp',p.get("live",""),"yes" if p["flagship"] else "no",f'{p["name"]} | CHAMSX',p["short"]] for n,p in enumerate(PROJECTS)])
    w("insights.csv",["Title","Slug","Category","Excerpt","Body","Cover Image","Author","Published Date","SEO Title","SEO Description"],[])
    w("faq.csv",["Question","Answer","Order"],[[q,a,n+1] for n,(q,a) in enumerate(FAQ)])

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_home(); build_services(); build_service_pages(); build_work(); build_about(); build_innovation(); build_contact(); build_legal(); build_404(); build_meta()
    if len(sys.argv) > 2: build_cms(sys.argv[2])
    print("ok", len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")
