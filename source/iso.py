"""Line-art isometric illustrations (white strokes, optional blue accents)."""
import math
C30, S30 = math.cos(math.radians(30)), 0.5

class Iso:
    def __init__(self, s=1.6, cx=150, cy=120):
        self.s, self.cx, self.cy, self.out = s, cx, cy, []
        self.bb = [1e9, 1e9, -1e9, -1e9]
    def P(self, x, y, z):
        px, py = self.cx + (x - y) * C30 * self.s, self.cy + (x + y) * S30 * self.s - z * self.s
        b = self.bb; b[0] = min(b[0], px); b[1] = min(b[1], py); b[2] = max(b[2], px); b[3] = max(b[3], py)
        return (px, py)
    def pts(self, ps): return " ".join(f"{a:.1f},{b:.1f}" for a, b in (self.P(*p) for p in ps))
    def poly(self, ps, cls="f"): self.out.append(f'<polygon class="{cls}" points="{self.pts(ps)}"/>')
    def line(self, a, b, cls=""):
        (x1, y1), (x2, y2) = self.P(*a), self.P(*b)
        self.out.append(f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    def box(self, x, y, z, w, d, h, cls="f", top_cls=None):
        # visible faces: top, front-left (y+d), front-right (x+w)
        self.poly([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], cls)
        self.poly([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], cls)
        self.poly([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], top_cls or cls)
    def plate(self, x, y, z, w, d, cls="f"):
        self.poly([(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z)], cls)
    def ellipse(self, x, y, z, r, cls="f"):
        cx, cy = self.P(x, y, z)
        self.out.append(f'<ellipse class="{cls}" cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*self.s*1.22:.1f}" ry="{r*self.s*0.71:.1f}"/>')
    def cyl(self, x, y, z, r, h, cls="f"):
        bx, by = self.P(x, y, z); tx, ty = self.P(x, y, z + h)
        rx, ry = r * self.s * 1.22, r * self.s * 0.71
        self.out.append(f'<path class="{cls}" d="M{bx-rx:.1f},{ty:.1f} L{bx-rx:.1f},{by:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {bx+rx:.1f},{by:.1f} L{bx+rx:.1f},{ty:.1f} Z"/>')
        self.out.append(f'<ellipse class="{cls}" cx="{tx:.1f}" cy="{ty:.1f}" rx="{rx:.1f}" ry="{ry:.1f}"/>')
    def group(self, cls): self.out.append(f'<g class="{cls}">')
    def end(self): self.out.append("</g>")
    def svg(self, vb=None):
        if vb is None:
            b = self.bb; pad = 8
            vb = f"{b[0]-pad:.0f} {b[1]-pad:.0f} {b[2]-b[0]+2*pad:.0f} {b[3]-b[1]+2*pad:.0f}"
        return f'<svg class="iso" viewBox="{vb}" aria-hidden="true">' + "".join(self.out) + "</svg>"

def web():
    i = Iso(1.55, 150, 150)
    i.plate(-20, -10, 0, 120, 90, "d")
    i.box(0, 0, 0, 70, 48, 4)
    i.box(0, 0, 4, 70, 3, 44)
    for k, z in enumerate([38, 32, 26]):
        i.line((8, 3, z), (8 + [40, 54, 30][k], 3, z), "b" if k == 0 else "")
    i.poly([(8, 3, 8), (34, 3, 8), (34, 3, 20), (8, 3, 20)], "f")
    i.poly([(40, 3, 8), (62, 3, 8), (62, 3, 20), (40, 3, 20)], "f")
    i.group("floaty")
    i.box(80, 30, 6, 18, 4, 34)
    i.line((84, 34, 34), (94, 34, 34), "b"); i.line((84, 34, 30), (92, 34, 30))
    i.end()
    i.group("floaty2"); i.box(-6, 60, 40, 10, 10, 10, "bf"); i.end()
    return i.svg()

def ai():
    i = Iso(1.5, 150, 170)
    nodes = [(0, 0), (60, 0), (0, 60), (60, 60), (30, 30)]
    for z in (0, 34, 68):
        i.plate(-10, -10, z, 80, 80, "f d" if z != 34 else "f")
        if z < 68:
            for (x, y) in nodes[:4]: i.line((x, y, z), (x, y, z + 34), "d")
        for (x, y) in nodes:
            cx, cy = i.P(x, y, z); i.out.append(f'<circle class="f{" b pulse" if (x, y) == (30, 30) else ""}" cx="{cx:.1f}" cy="{cy:.1f}" r="3.2"/>')
        i.line((0, 0, z), (30, 30, z)); i.line((60, 60, z), (30, 30, z)); i.line((60, 0, z), (30, 30, z), "d"); i.line((0, 60, z), (30, 30, z), "d")
    i.group("floaty"); i.box(22, 22, 84, 16, 16, 16, "bf"); i.end()
    return i.svg()

def software():
    i = Iso(1.5, 150, 160)
    i.group("floaty2"); i.box(0, 0, 0, 80, 80, 6); i.end()
    i.group("floaty"); i.box(8, 8, 26, 64, 64, 6)
    i.box(16, 16, 32, 14, 14, 10); i.box(36, 16, 32, 14, 14, 18); i.box(16, 36, 32, 14, 14, 6)
    i.end()
    i.group("floaty2"); i.box(16, 16, 66, 48, 48, 6, "f b"); i.box(26, 26, 72, 12, 12, 12, "bf"); i.end()
    i.line((0, 80, 6), (8, 72, 26), "d"); i.line((80, 0, 6), (72, 8, 26), "d")
    return i.svg()

def automation():
    i = Iso(1.45, 150, 125)
    i.plate(-10, -10, 0, 150, 70, "d")
    i.box(0, 0, 0, 34, 34, 34)
    i.box(96, 0, 0, 34, 34, 34)
    i.box(34, 10, 10, 62, 14, 4)
    for k in range(5):
        x = 40 + k * 12
        i.line((x, 10, 14), (x + 4, 17, 14), "b" if k == 2 else ""); i.line((x + 4, 17, 14), (x, 24, 14), "b" if k == 2 else "")
    i.group("floaty"); i.box(48, 12, 14, 10, 10, 10, "bf"); i.end()
    i.group("floaty2"); i.box(72, 12, 14, 10, 10, 10); i.end()
    i.line((17, 17, 34), (17, 17, 54), "d"); i.line((17, 17, 54), (113, 17, 54), "d"); i.line((113, 17, 54), (113, 17, 34), "d")
    return i.svg()

def cloud():
    i = Iso(1.5, 140, 165)
    i.plate(-14, -14, 0, 100, 76, "d")
    for k in range(3):
        i.box(0, 0, k * 22, 44, 34, 20)
        for d in range(3):
            cx, cy = i.P(44, 6 + d * 6, k * 22 + 10)
            i.out.append(f'<circle class="{"bf pulse" if (k, d) == (1, 0) else "f"}" cx="{cx:.1f}" cy="{cy:.1f}" r="1.8"/>')
        i.line((44, 26, k * 22 + 6), (44, 31, k * 22 + 14))
    i.cyl(70, 40, 0, 12, 14); i.cyl(70, 40, 16, 12, 14); i.cyl(70, 40, 32, 12, 14, "f b")
    i.group("floaty"); i.box(10, 6, 80, 24, 24, 8, "f b"); i.end()
    i.line((22, 18, 66), (22, 18, 80), "d")
    return i.svg()

def data():
    i = Iso(1.45, 150, 165)
    i.box(0, 0, 0, 100, 60, 4)
    hs = [18, 30, 24, 46]
    for k, h in enumerate(hs):
        i.box(10 + k * 22, 20, 4, 14, 14, h, "f" if k < 3 else "f b", None if k < 3 else "bf")
    i.group("floaty")
    pts = [(17, 27, 34), (39, 27, 46), (61, 27, 40), (83, 27, 62)]
    for a, b in zip(pts, pts[1:]): i.line(a, b, "b")
    for p in pts:
        cx, cy = i.P(*p); i.out.append(f'<circle class="f b" cx="{cx:.1f}" cy="{cy:.1f}" r="3"/>')
    i.end()
    return i.svg()

def small(kind):
    i = Iso(1.0, 60, 62)
    if kind == "compass":
        i.plate(-20, -20, 0, 70, 70, "f"); i.ellipse(15, 15, 0, 26); i.ellipse(15, 15, 0, 14)
        i.box(10, 10, 0, 10, 10, 34, "bf")
    elif kind == "spark":
        i.box(0, 0, 0, 40, 40, 14); i.box(10, 10, 14, 20, 20, 14); i.box(16, 16, 28, 8, 8, 14, "bf")
    elif kind == "scale":
        i.box(0, 0, 0, 16, 40, 12); i.box(16, 0, 0, 16, 40, 24); i.box(32, 0, 0, 16, 40, 36, "f", "bf")
    else:
        i.box(0, 10, 0, 26, 26, 26); i.box(20, -8, 14, 26, 26, 26, "f", "bf")
    return i.svg()

SERVICE_ART = {"web": web, "ai": ai, "software": software, "automation": automation, "cloud": cloud, "data": data}
