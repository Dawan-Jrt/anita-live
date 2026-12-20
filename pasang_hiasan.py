#!/usr/bin/env python3
# pasang_hiasan.py : hiasan kantor, logo TikTok + PT. ANITA CORP, tulisan di karpet,
# dan avatar pelamar yang berjalan ke meja Anita lalu diterima kerja.
# Hanya mengubah overlay.html (server.py tidak disentuh). Aman dijalankan ulang.
import os, shutil, sys

DIR = os.path.expanduser("~/mbah")
FILE = os.path.join(DIR, "overlay.html")
MARK = "/*HIASAN-KANTOR*/"

if not os.path.exists(FILE):
    sys.exit("overlay.html tidak ditemukan di " + DIR)
src = open(FILE, encoding="utf-8").read()
if MARK in src:
    sys.exit("SUDAH TERPASANG, tidak ada yang diubah.")

DECOR = r'''
/*HIASAN-KANTOR*/
const COMPANY = "PT. ANITA CORP";
function drawTikTok(g, cx, cy, s) {
  const X = cx - 0.07 * s;
  function note(ox, oy, col) {
    g.strokeStyle = col; g.lineCap = "round"; g.lineJoin = "round"; g.lineWidth = s * 0.13;
    g.beginPath(); g.arc(X - 0.07 * s + ox, cy + 0.17 * s + oy, 0.17 * s, 0, Math.PI * 2); g.stroke();
    g.beginPath(); g.moveTo(X + 0.10 * s + ox, cy + 0.17 * s + oy); g.lineTo(X + 0.10 * s + ox, cy - 0.34 * s + oy);
    g.bezierCurveTo(X + 0.13 * s + ox, cy - 0.17 * s + oy, X + 0.24 * s + ox, cy - 0.13 * s + oy, X + 0.38 * s + ox, cy - 0.13 * s + oy);
    g.stroke();
  }
  note(-0.035 * s, -0.02 * s, "#25f4ee"); note(0.035 * s, 0.03 * s, "#fe2c55"); note(0, 0, "#ffffff");
}
function decalMat(tex) {
  return new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
}
/* papan nama di depan meja CEO: logo TikTok + nama PT */
{
  const c = newCanvas(1024, 200), g = c.getContext("2d");
  g.fillStyle = "#17110a"; rr(g, 4, 4, 1016, 192, 26); g.fill();
  g.strokeStyle = "#e0b861"; g.lineWidth = 6; rr(g, 4, 4, 1016, 192, 26); g.stroke();
  g.fillStyle = "#000000"; rr(g, 34, 25, 150, 150, 28); g.fill();
  drawTikTok(g, 109, 100, 120);
  g.fillStyle = "#ffffff"; g.font = "800 84px system-ui,sans-serif"; g.textAlign = "left"; g.textBaseline = "middle";
  g.fillText(COMPANY, 216, 82);
  g.fillStyle = "#25f4ee"; g.font = "700 34px system-ui,sans-serif"; g.fillText("Open Recruitment", 220, 148);
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 0.585), decalMat(new THREE.CanvasTexture(c)));
  pl.position.set(0, 0.38, 0.255); scene.add(pl);
}
/* tulisan di karpet biru */
{
  const c = newCanvas(1024, 200), g = c.getContext("2d");
  let fs = 140; g.font = "800 " + fs + "px system-ui,sans-serif";
  while (g.measureText(COMPANY).width > 940 && fs > 40) { fs -= 4; g.font = "800 " + fs + "px system-ui,sans-serif"; }
  g.textAlign = "center"; g.textBaseline = "middle";
  g.lineJoin = "round"; g.lineWidth = 14; g.strokeStyle = "#16203d"; g.strokeText(COMPANY, 512, 104);
  g.fillStyle = "#f2d98a"; g.fillText(COMPANY, 512, 104);
  g.fillStyle = "#e0b861"; g.fillRect(40, 10, 944, 6); g.fillRect(40, 184, 944, 6);
  const rt = new THREE.Mesh(new THREE.PlaneGeometry(5.6, 1.094), decalMat(new THREE.CanvasTexture(c)));
  rt.rotation.x = -Math.PI / 2; rt.position.set(0, 0.085, 3.3); rt.renderOrder = 2; scene.add(rt);
}
/* standee / poster TikTok */
function standeeTexture() {
  const c = newCanvas(360, 520), g = c.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 520); gr.addColorStop(0, "#14141c"); gr.addColorStop(1, "#05050a");
  g.fillStyle = gr; rr(g, 2, 2, 356, 516, 18); g.fill();
  g.strokeStyle = "#e0b861"; g.lineWidth = 5; rr(g, 6, 6, 348, 508, 16); g.stroke();
  g.fillStyle = "#000000"; rr(g, 85, 50, 190, 190, 36); g.fill();
  g.strokeStyle = "rgba(255,255,255,.18)"; g.lineWidth = 3; rr(g, 85, 50, 190, 190, 36); g.stroke();
  drawTikTok(g, 180, 145, 160);
  g.fillStyle = "#ffffff"; g.font = "800 38px system-ui,sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText(COMPANY, 180, 300);
  g.fillStyle = "#25f4ee"; g.font = "700 24px system-ui,sans-serif"; g.fillText("OPEN RECRUITMENT", 180, 348);
  g.fillStyle = "#fe2c55"; rr(g, 60, 392, 240, 56, 28); g.fill();
  g.fillStyle = "#ffffff"; g.font = "800 28px system-ui,sans-serif"; g.fillText("Ketik MELAMAR", 180, 421);
  return new THREE.CanvasTexture(c);
}
function standee(x, z, ry) {
  const g = new THREE.Group(), dk = mat(0x1a1c25);
  g.add(box(1.0, 0.08, 0.4, dk, 0, 0.04, 0.0));
  g.add(box(1.58, 2.26, 0.05, dk, 0, 1.25, -0.03));
  const face = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 2.17), new THREE.MeshBasicMaterial({ map: standeeTexture() }));
  face.position.set(0, 1.25, 0.0); g.add(face);
  g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g);
}
standee(-4.75, 0.5, 0.28); standee(4.75, 0.5, -0.28);
{
  const tx = standeeTexture();
  [-10.4, 10.4].forEach(function (x) {
    const p = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 3.47), new THREE.MeshBasicMaterial({ map: tx, fog: false }));
    p.position.set(x, 4.2, -9.5); scene.add(p);
  });
}
/* rak buku */
function bookshelf(x, z, ry) {
  const g = new THREE.Group(), wd = mat(0x6b4a2f), dk = mat(0x4a3220);
  const BK = [0xc0392b, 0x2e5aa8, 0xe0b861, 0x2f7a4f, 0x6b3fa0, 0xe8e2d0, 0x1f2a44, 0xd9534f];
  g.add(box(1.9, 2.6, 0.06, dk, 0, 1.3, -0.22));
  g.add(box(0.08, 2.6, 0.5, wd, -0.91, 1.3, 0), box(0.08, 2.6, 0.5, wd, 0.91, 1.3, 0));
  g.add(box(1.9, 0.08, 0.5, wd, 0, 0.04, 0), box(1.9, 0.08, 0.5, wd, 0, 2.6, 0));
  let sd = (Math.abs(Math.round(x * 13 + z * 7)) % 90) + 11;
  const rnd = function () { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
  for (let r = 0; r < 4; r++) {
    const y = 0.08 + r * 0.63;
    g.add(box(1.8, 0.05, 0.46, wd, 0, y, 0));
    let bx = -0.82;
    while (bx < 0.78) {
      const w = 0.09 + rnd() * 0.08, h = 0.36 + rnd() * 0.16;
      g.add(box(w, h, 0.3, mat(BK[Math.floor(rnd() * BK.length)]), bx + w / 2, y + 0.025 + h / 2, 0.0));
      bx += w + 0.012;
    }
  }
  g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g);
}
bookshelf(-6.9, -2.2, Math.PI / 2); bookshelf(6.9, -2.2, -Math.PI / 2);
/* printer, galon air, sofa */
{
  const pr = new THREE.Group();
  pr.add(box(0.9, 0.7, 0.6, mat(0xc9ced8), 0, 0.35, 0), box(0.9, 0.3, 0.6, mat(0xe8ebf1), 0, 0.85, 0), box(0.7, 0.04, 0.3, mat(0xffffff), 0, 1.02, 0.05), box(0.12, 0.05, 0.02, mat(0x4ade80), 0.3, 0.9, 0.31));
  pr.position.set(-5.9, 0, 1.0); pr.rotation.y = 0.5; scene.add(pr);
  const wd = new THREE.Group();
  wd.add(box(0.5, 0.95, 0.5, mat(0xf2f4f8), 0, 0.475, 0), box(0.36, 0.5, 0.36, mat(0x6ec6ff), 0, 1.2, 0), box(0.1, 0.06, 0.1, mat(0x3a8fd6), 0, 0.72, 0.28), box(0.1, 0.06, 0.1, mat(0xd9534f), 0.14, 0.72, 0.28));
  wd.position.set(5.9, 0, 1.0); wd.rotation.y = -0.5; scene.add(wd);
  const sf = new THREE.Group(), cm = mat(0x8a3b4a), cd = mat(0x6e2d3a);
  sf.add(box(2.2, 0.4, 0.9, cm, 0, 0.3, 0), box(2.2, 0.7, 0.22, cd, 0, 0.75, -0.34), box(0.22, 0.55, 0.9, cd, -1.1, 0.5, 0), box(0.22, 0.55, 0.9, cd, 1.1, 0.5, 0));
  sf.position.set(-7.4, 0, 3.4); sf.rotation.y = Math.PI / 2; scene.add(sf);
  scene.add(box(0.8, 0.07, 1.3, mat(0xd8c2a0), -6.0, 0.4, 3.4), box(0.07, 0.38, 0.07, M.leg, -6.3, 0.19, 3.0), box(0.07, 0.38, 0.07, M.leg, -5.7, 0.19, 3.8));
  plant(-5.6, 5.4, 1.3); plant(5.6, 5.4, 1.3); plant(7.4, 3.4, 1.5);
}
/* jam dinding dan lukisan di tembok belakang */
{
  const c = newCanvas(256, 256), g = c.getContext("2d");
  g.fillStyle = "#f7f8fb"; g.beginPath(); g.arc(128, 128, 120, 0, 7); g.fill();
  g.strokeStyle = "#2a3350"; g.lineWidth = 12; g.beginPath(); g.arc(128, 128, 120, 0, 7); g.stroke();
  g.strokeStyle = "#2a3350"; g.lineWidth = 5; g.lineCap = "round";
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; g.beginPath(); g.moveTo(128 + Math.sin(a) * 100, 128 - Math.cos(a) * 100); g.lineTo(128 + Math.sin(a) * 112, 128 - Math.cos(a) * 112); g.stroke(); }
  g.lineWidth = 9; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(5.2) * 62, 128 - Math.cos(5.2) * 62); g.stroke();
  g.lineWidth = 6; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(2.1) * 88, 128 - Math.cos(2.1) * 88); g.stroke();
  const clk = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.5), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, fog: false }));
  clk.position.set(-9.3, 5.2, -9.5); scene.add(clk);
  const p = newCanvas(300, 210), q2 = p.getContext("2d");
  q2.fillStyle = "#f2e6c9"; q2.fillRect(0, 0, 300, 210);
  q2.fillStyle = "#2e5aa8"; q2.fillRect(20, 120, 260, 70);
  q2.fillStyle = "#e0b861"; q2.beginPath(); q2.arc(210, 70, 34, 0, 7); q2.fill();
  q2.fillStyle = "#2f7a4f"; q2.beginPath(); q2.moveTo(20, 120); q2.lineTo(100, 40); q2.lineTo(180, 120); q2.closePath(); q2.fill();
  q2.fillStyle = "#1f5a3a"; q2.beginPath(); q2.moveTo(110, 120); q2.lineTo(170, 60); q2.lineTo(240, 120); q2.closePath(); q2.fill();
  const tex = new THREE.CanvasTexture(p);
  [[9.3, 5.0], [-8.2, 3.2]].forEach(function (pp) {
    scene.add(box(2.1, 1.5, 0.08, mat(0x5a3a24), pp[0], pp[1], -9.52));
    const pic = new THREE.Mesh(new THREE.PlaneGeometry(1.9, 1.3), new THREE.MeshBasicMaterial({ map: tex, fog: false }));
    pic.position.set(pp[0], pp[1], -9.46); scene.add(pic);
  });
}
/* piala dan lampu meja di meja CEO */
{
  const gold = mat(0xe0b861);
  scene.add(box(0.3, 0.06, 0.2, mat(0x2a2113), 1.0, 0.9, -0.4), box(0.06, 0.18, 0.06, gold, 1.0, 1.02, -0.4), box(0.22, 0.18, 0.14, gold, 1.0, 1.2, -0.4));
  scene.add(box(0.2, 0.04, 0.2, mat(0x2a2e3a), -1.5, 0.885, -0.55), box(0.04, 0.4, 0.04, mat(0x2a2e3a), -1.5, 1.08, -0.55), box(0.3, 0.1, 0.22, new THREE.MeshBasicMaterial({ color: 0xffe08a }), -1.5, 1.3, -0.55));
}
'''

PELAMAR = r'''
/*PELAMAR-DITERIMA*/
const hires = new Map();
const HIRE_SEATS = [
  { x: 1.2, z: -3.0, side: 1, route: [[2.4, 0.0], [2.4, -3.0], [1.2, -3.0]], v: null },
  { x: 0.0, z: -5.3, side: 1, route: [[2.4, 0.0], [2.4, -3.6], [1.2, -3.6], [1.2, -5.3], [0.0, -5.3]], v: null },
  { x: -1.2, z: -7.6, side: -1, route: [[-2.4, 0.0], [-2.4, -3.6], [-1.2, -3.6], [-1.2, -5.95], [-2.4, -5.95], [-2.4, -7.6], [-1.2, -7.6]], v: null }
];
const SUITS = ["#2b3550", "#3b3f4c", "#1f2a44", "#4a3b4f", "#2f4a44"], TIES2 = ["#c0392b", "#2e5aa8", "#e0b861", "#6b3fa0", "#2f7a4f"];
function suitTexture(suit, tie) {
  const c = newCanvas(160, 190), g = c.getContext("2d");
  g.fillStyle = suit; g.fillRect(0, 0, 160, 190);
  g.fillStyle = "#f7f8fb"; g.beginPath(); g.moveTo(52, 0); g.lineTo(108, 0); g.lineTo(80, 100); g.closePath(); g.fill();
  g.fillStyle = tie; g.beginPath(); g.moveTo(74, 20); g.lineTo(86, 20); g.lineTo(90, 120); g.lineTo(80, 136); g.lineTo(70, 120); g.closePath(); g.fill();
  g.strokeStyle = "#0e1424"; g.lineWidth = 3; g.beginPath(); g.moveTo(80, 100); g.lineTo(80, 190); g.stroke();
  g.fillStyle = "#e0b861"; g.beginPath(); g.arc(68, 150, 3.5, 0, 7); g.fill();
  return new THREE.CanvasTexture(c);
}
function lamarHire(name) {
  if (hires.has(name)) return;
  const old = viewers.get(name);
  if (old && !old.leaving) { old.leaving = true; if (old.slot) { old.slot.v = null; old.slot = null; } }
  let seat = HIRE_SEATS.find(s => !s.v);
  if (!seat) {
    let oldest = null;
    hires.forEach(h => { if (h.seat && h.state !== "gone" && (!oldest || h.born < oldest.born)) oldest = h; });
    if (oldest) { seat = oldest.seat; oldest.seat = null; oldest.state = "gone"; oldest.t = 0; seat.v = null; }
  }
  const sx = seat ? seat.side : ((hash(name) & 1) ? 1 : -1);
  const h = hash(name + "lamar"), skin = pick(SKINS, h, 3), hairCol = pick(HAIRS, h, 7), style = (h % 5 === 0) ? "bald" : "hair";
  const fc = newCanvas(128, 128); drawViewerFace(fc, skin, hairCol, style !== "hair");
  const suit = pick(SUITS, h, 2);
  const c = makeChar({ skin: parseInt(skin.slice(1), 16), pants: 0x1a2036, shirt: parseInt(suit.slice(1), 16),
    shirtTex: suitTexture(suit, pick(TIES2, h, 13)), faceTex: new THREE.CanvasTexture(fc),
    hairCol: parseInt(hairCol.slice(1), 16), style: style, capCol: 0, label: shown(name), labelCol: "#9fe8ff" });
  applicantProps(c, 0);
  scene.add(c.root);
  const o = { name: name, c: c, seat: seat, sx: sx, state: "walkin", t: 0, age: 0, born: performance.now(), spr: null, did: false,
    x: sx * 7.5, z: 0.3, rotT: -sx * Math.PI / 2, rot: -sx * Math.PI / 2,
    route: [[sx * 1.6, 0.3], [sx * 1.15, 0.85]] };
  if (seat) seat.v = o;
  c.root.position.set(o.x, 0, o.z); c.root.rotation.y = o.rot; c.root.scale.setScalar(0.001);
  hires.set(name, o);
}
function hireArrive(o) {
  if (o.state === "walkin") { o.state = "accept"; o.t = 0; o.did = false; o.rotT = -o.sx * 1.9; }
  else if (o.state === "walkseat") {
    o.state = "sit"; o.x = o.seat.x; o.z = o.seat.z; o.rotT = 0;
    o.c.body.add(box(0.2, 0.14, 0.03, mat(0xe0b861), 0.22, 1.45, 0.225));
  } else if (o.state === "walkout") { o.state = "gone"; o.t = 0; }
}
function updateHires(dt, t) {
  hires.forEach(function (o, name) {
    o.age += dt; o.t += dt;
    let walk = false, sit = false, dance = false, hold = true, type = false;
    if (o.state === "walkin" || o.state === "walkseat" || o.state === "walkout") {
      walk = true;
      const p = o.route[0];
      if (p) {
        const dx = p[0] - o.x, dz = p[1] - o.z, d = Math.hypot(dx, dz);
        if (d < 0.06) o.route.shift();
        else { const st = Math.min(d, 2.0 * dt); o.x += dx / d * st; o.z += dz / d * st; o.rotT = Math.atan2(dx, dz); }
      } else hireArrive(o);
    }
    if (o.state === "accept") {
      if (o.t > 0.7 && !o.did) {
        o.did = true; burst(o.x, o.z); A.wave = 2.5;
        o.spr = makeTag("DITERIMA!", "#7dffa0", 3.35); o.c.root.add(o.spr);
      }
      dance = o.t > 0.7; hold = o.t <= 0.7;
      if (o.t > 3.4) {
        if (o.spr) { o.c.root.remove(o.spr); o.spr = null; }
        if (o.seat) { o.state = "walkseat"; o.route = [[o.sx * 1.6, 0.3]].concat(o.seat.route.map(function (r) { return r.slice(); })); }
        else { o.state = "walkout"; o.route = [[o.sx * 1.6, 0.3], [o.sx * 7.5, 0.3]]; }
      }
    }
    if (o.state === "sit") { sit = true; type = true; hold = false; }
    let sc = Math.min(1, o.age / 0.4);
    if (o.state === "gone") {
      hold = false; sc = Math.max(0.001, 1 - o.t * 2);
      if (o.t > 0.5) {
        scene.remove(o.c.root); if (o.seat && o.seat.v === o) o.seat.v = null; hires.delete(name); return;
      }
    }
    o.rot = lerpAngle(o.rot, o.rotT, Math.min(1, dt * 8));
    o.c.root.position.set(o.x, 0, o.z); o.c.root.rotation.y = o.rot; o.c.root.scale.setScalar(Math.max(0.001, sc));
    pose(o.c, t + (hash(name) % 50), dt, { walk: walk, sit: sit, dance: dance, hold: hold, type: type });
  });
}

'''

def rep(s, old, new):
    if s.count(old) != 1:
        sys.exit("GAGAL: bagian yang dicari tidak ditemukan tepat satu kali:\n  " + old[:80] + "\nTidak ada yang diubah. Kirim overlay.html terbaru ke Claude.")
    return s.replace(old, new)

PLANTS = 'plant(-4.4, -0.5, 1.2); plant(4.4, -0.5, 1.2); plant(-7.6, -8.8, 1.6); plant(7.6, -8.8, 1.6);'
out = rep(src, PLANTS, PLANTS + "\n" + DECOR)
out = rep(out, "/* ================= dunia bergerak ================= */", PELAMAR + "/* ================= dunia bergerak ================= */")
out = rep(out,
  'if (m.comment !== "menyapa" && String(m.user).trim().toLowerCase() !== "anita") ensureViewer(m.user);',
  'const isLamar = m.comment !== "menyapa" && /melamar/i.test(String(m.comment || "")) && String(m.user).trim().toLowerCase() !== "anita";\n'
  '  if (isLamar) lamarHire(m.user);\n'
  '  else if (m.comment !== "menyapa" && String(m.user).trim().toLowerCase() !== "anita") ensureViewer(m.user);')
out = rep(out, "updateWorld(dt, t); updateCamera(dt, t);", "updateWorld(dt, t); updateHires(dt, t); updateCamera(dt, t);")
out = rep(out, 'kind === 2 ? "kirim hadiah" : "halo anita")', 'kind === 2 ? "kirim hadiah" : (kind === 1 && n % 2 === 0 ? "melamar" : "halo anita"))')

n = 20
while True:
    bak = FILE + (".bak%d" % n)
    if not os.path.exists(bak):
        break
    n += 1
shutil.copy2(FILE, bak)
open(FILE, "w", encoding="utf-8").write(out)
print("OK terpasang. Cadangan:", os.path.basename(bak))
print("Muat ulang overlay di Chrome. Uji: tambahkan ?demo=1 di alamat.")
