/* CHAMSX Innovation hero: a 3D structure that assembles from a single point (the idea)
   into a connected, glass-and-gold system (the innovation).
   Bundled with esbuild into assets/js/inv-hero.min.js (see README). Loaded only on innovation.html,
   only when the hero is on screen, never with reduced motion. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Color, Vector3, BufferGeometry, BufferAttribute,
  IcosahedronGeometry, OctahedronGeometry, TetrahedronGeometry, BoxGeometry, TorusGeometry, PlaneGeometry, SphereGeometry,
  EdgesGeometry, LineSegments, LineBasicMaterial, Mesh, MeshPhysicalMaterial, MeshBasicMaterial, MeshStandardMaterial,
  InstancedMesh, Object3D, Points, PointsMaterial, CanvasTexture, Sprite, SpriteMaterial, AdditiveBlending, DoubleSide,
  AmbientLight, DirectionalLight, PointLight, PMREMGenerator, SRGBColorSpace, ACESFilmicToneMapping, MathUtils
} from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";

const GOLD = 0xd8b46f, GOLD_HI = 0xf0d9a4, BLUE = 0x258bff, BLUE_HI = 0x6fb6ff;
const ease = (t) => 1 - Math.pow(1 - Math.min(Math.max(t, 0), 1), 3);
const seg = (t, a, b) => ease((t - a) / (b - a));

function dotTexture(inner, outer) {
  const c = document.createElement("canvas"); c.width = c.height = 64;
  const g = c.getContext("2d"), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, inner); r.addColorStop(0.35, outer); r.addColorStop(1, "rgba(0,0,0,0)");
  g.fillStyle = r; g.fillRect(0, 0, 64, 64);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
}

function uniqueVerts(geo) {
  const p = geo.attributes.position, out = [], seen = new Set();
  for (let i = 0; i < p.count; i++) {
    const v = new Vector3().fromBufferAttribute(p, i), k = v.toArray().map((n) => n.toFixed(3)).join(",");
    if (!seen.has(k)) { seen.add(k); out.push(v); }
  }
  return out;
}

export function init(canvas, opts = {}) {
  const mobile = !!opts.mobile;
  let renderer;
  try {
    renderer = new WebGLRenderer({ canvas, antialias: !mobile, alpha: true, powerPreference: "high-performance" });
  } catch (e) { return null; }
  if (!renderer.getContext()) return null;
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, mobile ? 1.25 : 1.6));
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  renderer.setClearColor(0x000000, 0);

  const scene = new Scene();
  const pm = new PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; pm.dispose();

  const camera = new PerspectiveCamera(34, 1, 0.1, 60);
  camera.position.set(0, 0.2, 10.4);

  scene.add(new AmbientLight(0x8090b0, 0.55));
  const key = new DirectionalLight(0xffffff, 1.6); key.position.set(4, 5, 6); scene.add(key);
  const goldL = new PointLight(GOLD_HI, 18, 14, 2); goldL.position.set(-3.5, -2, 3); scene.add(goldL);
  const blueL = new PointLight(BLUE, 22, 10, 2); blueL.position.set(0, 0, 0.6); scene.add(blueL);

  const rig = new Group(); scene.add(rig);
  const body = new Group(); rig.add(body);

  // 1. the idea: a bright core
  const core = new Mesh(new SphereGeometry(0.15, 32, 32), new MeshBasicMaterial({ color: 0xd8ecff }));
  const glow = new Sprite(new SpriteMaterial({ map: dotTexture("rgba(160,210,255,1)", "rgba(37,139,255,.35)"), blending: AdditiveBlending, depthWrite: false, transparent: true }));
  glow.scale.setScalar(2.1); core.add(glow); body.add(core);

  // 2. glass form around the idea
  const glassMat = new MeshPhysicalMaterial({ color: 0x2f6bff, metalness: 0.05, roughness: 0.06, transmission: 0, transparent: true, opacity: 0.2,
    clearcoat: 1, clearcoatRoughness: 0.08, envMapIntensity: 1.4, side: DoubleSide, depthWrite: false });
  const inner = new Mesh(new OctahedronGeometry(0.95, 0), glassMat); body.add(inner);
  const innerEdge = new LineSegments(new EdgesGeometry(inner.geometry), new LineBasicMaterial({ color: BLUE_HI, transparent: true, opacity: 0.75 }));
  inner.add(innerEdge);

  // 3. fine gold structure
  const ico = new IcosahedronGeometry(1.75, 0);
  const goldMat = new LineBasicMaterial({ color: GOLD, transparent: true, opacity: 0.85 });
  const frame = new LineSegments(new EdgesGeometry(ico), goldMat); body.add(frame);
  const frameNodesG = uniqueVerts(ico);
  const metal = new MeshStandardMaterial({ color: GOLD_HI, metalness: 1, roughness: 0.25, envMapIntensity: 1.2 });
  const fNodes = new InstancedMesh(new SphereGeometry(0.055, 16, 16), metal, frameNodesG.length);
  body.add(fNodes);

  // 4. outer network of connected nodes
  const net = new IcosahedronGeometry(2.75, 1), nV = uniqueVerts(net);
  const nNodes = new InstancedMesh(new SphereGeometry(0.02, 12, 12), new MeshBasicMaterial({ color: BLUE_HI }), nV.length);
  const pairs = [];
  for (let i = 0; i < nV.length; i++) for (let j = i + 1; j < nV.length; j++) {
    const d = nV[i].distanceTo(nV[j]); if (d < 1.75 && ((i * 7 + j * 13) % 5) < 3) pairs.push(i, j);
  }
  const linePos = new Float32Array(pairs.length * 3);
  const netGeo = new BufferGeometry(); netGeo.setAttribute("position", new BufferAttribute(linePos, 3));
  const netLines = new LineSegments(netGeo, new LineBasicMaterial({ color: 0x9bbcf0, transparent: true, opacity: 0.26 }));
  const netG = new Group(); netG.add(nNodes, netLines); body.add(netG);
  const scatter = nV.map((v, i) => v.clone().multiplyScalar(2.2 + ((i * 37) % 10) / 6).add(new Vector3(((i * 53) % 9) - 4, ((i * 29) % 7) - 3, ((i * 17) % 5) - 2)));

  // 5. glass panels
  const panels = new Group(); body.add(panels);
  const pMat = new MeshPhysicalMaterial({ color: 0x9fc4ff, metalness: 0, roughness: 0.04, transparent: true, opacity: 0.035, clearcoat: 1, envMapIntensity: 0.9, side: DoubleSide, depthWrite: false });
  const pGeo = new PlaneGeometry(1.05, 1.5), pEdge = new EdgesGeometry(pGeo);
  for (let k = 0; k < 3; k++) {
    const m = new Mesh(pGeo, pMat); const a = (k / 3) * Math.PI * 2 + 0.4;
    m.position.set(Math.cos(a) * 2.15, (k - 1) * 0.35, Math.sin(a) * 2.15); m.lookAt(0, m.position.y, 0); m.rotateY(Math.PI / 2.6);
    m.add(new LineSegments(pEdge, new LineBasicMaterial({ color: GOLD, transparent: true, opacity: 0.35 })));
    panels.add(m);
  }

  // 6. floating forms
  const forms = [];
  const fDefs = [[new TetrahedronGeometry(0.22), 3.3, 0.2, 0.9], [new BoxGeometry(0.26, 0.26, 0.26), 3.6, -0.45, -0.6], [new OctahedronGeometry(0.2), 3.1, 0.6, 0.45],
                 [new TorusGeometry(0.17, 0.018, 8, 40), 3.8, -0.15, 0.3], [new TetrahedronGeometry(0.15), 2.9, -0.7, -0.35]];
  if (mobile) fDefs.length = 3;
  fDefs.forEach(([g, r, y, s], i) => {
    const m = new Mesh(g, i % 2 ? glassMat : metal);
    if (i % 2) m.add(new LineSegments(new EdgesGeometry(g), new LineBasicMaterial({ color: GOLD_HI, transparent: true, opacity: 0.7 })));
    forms.push({ m, r, y, s, a: i * 1.3 }); body.add(m);
  });

  // 7. particles that drift on their own
  const N = mobile ? 240 : 640, pPos = new Float32Array(N * 3), pCol = new Float32Array(N * 3), seeds = [];
  const cG = new Color(GOLD_HI), cB = new Color(0xa9c8ff);
  for (let i = 0; i < N; i++) {
    const r = 3 + Math.random() * 4.5, th = Math.random() * Math.PI * 2, ph = Math.acos(2 * Math.random() - 1);
    seeds.push([r, th, ph, 0.02 + Math.random() * 0.05, Math.random() * 6.28]);
    const c = Math.random() < 0.28 ? cG : cB; pCol.set([c.r, c.g, c.b], i * 3);
  }
  const ptsGeo = new BufferGeometry();
  ptsGeo.setAttribute("position", new BufferAttribute(pPos, 3)); ptsGeo.setAttribute("color", new BufferAttribute(pCol, 3));
  const pts = new Points(ptsGeo, new PointsMaterial({ size: mobile ? 0.13 : 0.1, map: dotTexture("rgba(255,255,255,1)", "rgba(255,255,255,.4)"), vertexColors: true,
    transparent: true, opacity: 0.7, depthWrite: false, blending: AdditiveBlending, sizeAttenuation: true }));
  scene.add(pts);

  // ---------- state ----------
  const dummy = new Object3D();
  let w = 0, h = 0, raf = 0, visible = true, t0 = performance.now(), last = t0, scroll = 0, born = -1, destroyed = false;
  const ptr = { x: 0, y: 0, tx: 0, ty: 0 };

  function resize() {
    const r = canvas.getBoundingClientRect(); if (!r.width || !r.height) return;
    w = r.width; h = r.height; renderer.setSize(w, h, false); camera.aspect = w / h;
    camera.position.z = w / h < 0.9 ? 13.2 : 11.6; camera.updateProjectionMatrix();
  }
  const ro = new ResizeObserver(resize); ro.observe(canvas); resize();

  function onMove(e) { const r = canvas.getBoundingClientRect(); ptr.tx = ((e.clientX - r.left) / r.width - 0.5) * 2; ptr.ty = ((e.clientY - r.top) / r.height - 0.5) * 2; }
  if (!mobile) window.addEventListener("pointermove", onMove, { passive: true });

  function frameAt(now) {
    const t = (now - t0) / 1000, dt = Math.min((now - last) / 1000, 0.05); last = now;
    if (born < 0) born = t;
    const a = (t - born) / 2.6; // assembly progress, 0..1 over 2.6 s
    const pCore = seg(a, 0, 0.25), pInner = seg(a, 0.15, 0.5), pFrame = seg(a, 0.3, 0.7), pNet = seg(a, 0.45, 1), pRest = seg(a, 0.6, 1);

    core.scale.setScalar(Math.max(pCore, 0.001) * (1 + Math.sin(t * 2.2) * 0.06));
    glow.material.opacity = pCore * (0.75 + Math.sin(t * 2.2) * 0.15);
    inner.scale.setScalar(Math.max(pInner, 0.001)); inner.rotation.set(t * 0.22, t * 0.31, 0);
    glassMat.opacity = 0.2 * pInner;
    frame.scale.setScalar(Math.max(0.4 + pFrame * 0.6, 0.001) * (1 + scroll * 0.12)); goldMat.opacity = 0.85 * pFrame;
    frame.rotation.set(-t * 0.08, t * 0.12, 0);
    frameNodesG.forEach((v, i) => { dummy.position.copy(v).applyEuler(frame.rotation).multiplyScalar(frame.scale.x); dummy.scale.setScalar(pFrame); dummy.updateMatrix(); fNodes.setMatrixAt(i, dummy.matrix); });
    fNodes.instanceMatrix.needsUpdate = true;

    const ex = 1 + scroll * 0.25;
    nV.forEach((v, i) => {
      dummy.position.lerpVectors(scatter[i], v, pNet).multiplyScalar(ex);
      dummy.scale.setScalar(0.3 + pNet * 0.7 * (i % 6 === 0 ? 1.7 : 1)); dummy.updateMatrix(); nNodes.setMatrixAt(i, dummy.matrix);
    });
    nNodes.instanceMatrix.needsUpdate = true;
    for (let k = 0; k < pairs.length; k++) { const v = nV[pairs[k]], s = scatter[pairs[k]]; linePos[k * 3] = (s.x + (v.x - s.x) * pNet) * ex; linePos[k * 3 + 1] = (s.y + (v.y - s.y) * pNet) * ex; linePos[k * 3 + 2] = (s.z + (v.z - s.z) * pNet) * ex; }
    netGeo.attributes.position.needsUpdate = true; netLines.material.opacity = 0.26 * pNet;
    netG.rotation.y = -t * 0.05; netG.rotation.x = Math.sin(t * 0.1) * 0.1;

    panels.rotation.y = t * 0.07; panels.children.forEach((m) => m.scale.setScalar(Math.max(pRest, 0.001)));
    forms.forEach((f) => {
      const ang = f.a + t * f.s * 0.35;
      f.m.position.set(Math.cos(ang) * f.r, f.y + Math.sin(t * 0.6 + f.a) * 0.18, Math.sin(ang) * f.r * 0.6);
      f.m.rotation.set(t * 0.4 + f.a, t * 0.3, 0); f.m.scale.setScalar(Math.max(pRest, 0.001));
    });

    for (let i = 0; i < N; i++) {
      const s = seeds[i], th = s[1] + t * s[3], ph = s[2] + Math.sin(t * 0.2 + s[4]) * 0.15, r = s[0] + Math.sin(t * 0.3 + s[4]) * 0.25;
      pPos[i * 3] = r * Math.sin(ph) * Math.cos(th); pPos[i * 3 + 1] = r * Math.cos(ph) * 0.7; pPos[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th) - 1.5;
    }
    ptsGeo.attributes.position.needsUpdate = true;

    // cursor response and slow camera drift
    ptr.x += (ptr.tx - ptr.x) * Math.min(dt * 2.5, 1); ptr.y += (ptr.ty - ptr.y) * Math.min(dt * 2.5, 1);
    rig.rotation.y = ptr.x * 0.32 + scroll * 0.6; rig.rotation.x = ptr.y * 0.2 + scroll * 0.25;
    camera.position.x = Math.sin(t * 0.07) * 0.7; camera.position.y = 0.2 + Math.cos(t * 0.05) * 0.35;
    camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);
  }

  function loop(now) { raf = 0; if (!visible || destroyed) return; frameAt(now); raf = requestAnimationFrame(loop); }
  function wake() { if (!raf && visible && !document.hidden && !destroyed) { last = performance.now(); raf = requestAnimationFrame(loop); } }
  const io = new IntersectionObserver((en) => { visible = en[0].isIntersecting; wake(); }, { rootMargin: "80px" }); io.observe(canvas);
  const onVis = () => { if (document.hidden) { cancelAnimationFrame(raf); raf = 0; } else wake(); };
  document.addEventListener("visibilitychange", onVis);
  canvas.addEventListener("webglcontextlost", (e) => { e.preventDefault(); destroy(); if (opts.onLost) opts.onLost(); });

  // first frame, then hand control back
  frameAt(performance.now()); wake();

  function destroy() {
    destroyed = true; cancelAnimationFrame(raf); io.disconnect(); ro.disconnect();
    window.removeEventListener("pointermove", onMove); document.removeEventListener("visibilitychange", onVis);
    scene.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) { (Array.isArray(o.material) ? o.material : [o.material]).forEach((m) => { if (m.map) m.map.dispose(); m.dispose(); }); } });
    renderer.dispose();
  }
  return { setScroll(p) { scroll = MathUtils.clamp(p, 0, 1); }, destroy };
}
