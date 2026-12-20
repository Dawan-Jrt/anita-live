#!/usr/bin/env python3
# Ubah adegan api unggun (camping) menjadi kantor dengan Anita sebagai CEO.
# Pakai: python3 ~/mbah/pasang_kantor.py
# Kembalikan: cp ~/mbah/overlay.html.bak17 ~/mbah/overlay.html
import os, shutil, pathlib, re

B = pathlib.Path(os.environ.get("MBAH") or (pathlib.Path.home() / "mbah"))
O = B / "overlay.html"
t = O.read_text()

if "KANTOR-CEO" in t:
    print("SUDAH TERPASANG (kantor)")
    raise SystemExit

def rep(old, new, label):
    global t
    n = t.count(old)
    assert n == 1, "anchor '%s' ketemu %d kali (harus 1)" % (label, n)
    t = t.replace(old, new)

def cut(start, end, new, label, keep_end=True):
    """ganti teks dari start sampai sebelum end"""
    global t
    i = t.find(start)
    assert i != -1 and t.count(start) == 1, "start '%s' tidak unik" % label
    j = t.find(end, i)
    assert j != -1, "end '%s' tidak ketemu" % label
    t = t[:i] + new + t[j:]

# ---------- 1. warna latar dan kabut ----------
rep("scene.background = new THREE.Color(0x070b1c);\nscene.fog = new THREE.Fog(0x070b1c, 16, 40);",
    "scene.background = new THREE.Color(0xdfe6f1);\nscene.fog = new THREE.Fog(0xdfe6f1, 26, 80);",
    "latar")

# ---------- 2. lampu ----------
LIGHTS = r'''scene.add(new THREE.AmbientLight(0xffffff, 0.66));
const sunLight = new THREE.DirectionalLight(0xfff3e0, 0.5); sunLight.position.set(4, 12, 8); scene.add(sunLight);
'''
cut("scene.add(new THREE.AmbientLight(0x6a78b0", "/* ================= dunia ================= */", LIGHTS + "\n", "lampu")

# ---------- 3. dunia: kantor ----------
WORLD = r'''/* ================= dunia: KANTOR-CEO ================= */
const M = {
  top: mat(0xd8c2a0), leg: mat(0x3a4256), mon: mat(0x1d2130), stand: mat(0x2a2e3a),
  scr: new THREE.MeshBasicMaterial({ color: 0x7fd0ff }), chair: mat(0x2f3646)
};
const floorTex = (function () {
  const c = newCanvas(128, 128), g = c.getContext("2d");
  g.fillStyle = "#c4ccda"; g.fillRect(0, 0, 128, 128);
  g.fillStyle = "#b3bdce"; g.fillRect(0, 0, 64, 64); g.fillRect(64, 64, 64, 64);
  g.strokeStyle = "rgba(70,82,110,.35)"; g.lineWidth = 2; g.strokeRect(0, 0, 128, 128);
  const tx = new THREE.CanvasTexture(c);
  tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(24, 24);
  return tx;
})();
const officeFloor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshLambertMaterial({ map: floorTex }));
officeFloor.rotation.x = -Math.PI / 2; officeFloor.position.set(0, 0, 5); scene.add(officeFloor);
const rug = new THREE.Mesh(new THREE.PlaneGeometry(10.8, 6.6), mat(0x2d3d66));
rug.rotation.x = -Math.PI / 2; rug.position.set(0, 0.03, 2.9); scene.add(rug);
const rug2 = new THREE.Mesh(new THREE.PlaneGeometry(10.1, 5.9), mat(0x364978));
rug2.rotation.x = -Math.PI / 2; rug2.position.set(0, 0.06, 2.9); scene.add(rug2);

const backWall = new THREE.Mesh(new THREE.PlaneGeometry(70, 18), mat(0xeef2f8));
backWall.position.set(0, 9, -9.6); scene.add(backWall);
[-1, 1].forEach(function (sd) {
  const w = new THREE.Mesh(new THREE.PlaneGeometry(60, 18), mat(0xe3e9f2));
  w.rotation.y = -sd * Math.PI / 2; w.position.set(sd * 13, 9, 20.4); scene.add(w);
});
scene.add(box(70, 0.25, 0.1, mat(0xaab4c6), 0, 0.125, -9.55));

const skyTex = (function () {
  const c = newCanvas(1024, 256), g = c.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, "#27356b"); gr.addColorStop(0.55, "#8a6fa8"); gr.addColorStop(1, "#f6b27a");
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 256);
  let x = 0, sd = 7;
  const rnd = function () { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
  while (x < 1024) {
    const w = 40 + rnd() * 70, h = 60 + rnd() * 150;
    g.fillStyle = rnd() < 0.5 ? "#1b2241" : "#242c52";
    g.fillRect(x, 256 - h, w, h);
    for (let wy = 256 - h + 8; wy < 248; wy += 14)
      for (let wx = x + 6; wx < x + w - 8; wx += 12)
        if (rnd() < 0.35) { g.fillStyle = "#ffd98a"; g.fillRect(wx, wy, 5, 7); }
    x += w + 4 + rnd() * 10;
  }
  return new THREE.CanvasTexture(c);
})();
const win = new THREE.Mesh(new THREE.PlaneGeometry(14.6, 4.2), new THREE.MeshBasicMaterial({ map: skyTex, fog: false }));
win.position.set(0, 4.1, -9.55); scene.add(win);
const frameM = mat(0x2a3350);
scene.add(box(14.8, 0.18, 0.2, frameM, 0, 6.28, -9.5), box(14.8, 0.18, 0.2, frameM, 0, 1.92, -9.5));
[-7.3, -3.65, 0, 3.65, 7.3].forEach(function (x) { scene.add(box(0.14, 4.4, 0.2, frameM, x, 4.1, -9.5)); });
scene.add(box(15.2, 0.1, 0.45, mat(0xd8dfeb), 0, 1.82, -9.4));
{
  const c = newCanvas(512, 112), g = c.getContext("2d");
  g.fillStyle = "#1f2a44"; rr(g, 4, 4, 504, 104, 20); g.fill();
  g.strokeStyle = "#e0b861"; g.lineWidth = 4; rr(g, 4, 4, 504, 104, 20); g.stroke();
  g.fillStyle = "#ffffff"; g.font = "800 54px system-ui,sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText("ANITA CORP", 256, 60);
  const sg = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 1.4), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, fog: false }));
  sg.position.set(0, 7.6, -9.5); scene.add(sg);
}

function plant(x, z, s) {
  const g = new THREE.Group();
  g.add(box(0.5, 0.45, 0.5, mat(0x8b5a3c), 0, 0.225, 0));
  g.add(box(0.46, 0.5, 0.46, mat(0x2f8f4e), 0, 0.72, 0));
  const a = box(0.34, 0.5, 0.34, mat(0x3aa862), 0, 1.15, 0); a.rotation.y = Math.PI / 4; g.add(a);
  const b = box(0.2, 0.4, 0.2, mat(0x4cc177), 0, 1.5, 0); b.rotation.y = 0.4; g.add(b);
  g.position.set(x, 0, z); g.scale.setScalar(s || 1); scene.add(g);
}
plant(-4.4, -0.5, 1.2); plant(4.4, -0.5, 1.2); plant(-7.6, -8.8, 1.6); plant(7.6, -8.8, 1.6);

/* meja CEO */
{
  const wood = mat(0x5a3a24), dark = mat(0x3f2716);
  scene.add(box(3.6, 0.09, 1.15, wood, 0, 0.82, -0.3));
  scene.add(box(3.4, 0.74, 0.08, dark, 0, 0.37, 0.2));
  scene.add(box(0.1, 0.74, 1.0, dark, -1.65, 0.37, -0.3), box(0.1, 0.74, 1.0, dark, 1.65, 0.37, -0.3));
  scene.add(box(0.62, 0.03, 0.42, mat(0xc3c8d2), 0.8, 0.885, -0.3));
  const lid = box(0.62, 0.4, 0.03, mat(0xaab0bd), 0.8, 1.1, -0.5); lid.rotation.x = -0.25; scene.add(lid);
  scene.add(box(0.5, 0.06, 0.36, mat(0xffffff), -0.5, 0.9, -0.35), box(0.46, 0.04, 0.34, mat(0xf0e6c8), -0.5, 0.95, -0.33));
  scene.add(box(0.14, 0.16, 0.14, mat(0xd9534f), 1.35, 0.95, -0.1));
  const c = newCanvas(256, 72), g = c.getContext("2d");
  g.fillStyle = "#e0b861"; rr(g, 2, 2, 252, 68, 10); g.fill();
  g.fillStyle = "#2a2113"; g.font = "800 34px system-ui,sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText("CEO ANITA", 128, 38);
  const np = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.34), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c) }));
  np.position.set(-0.45, 1.12, 0.14); scene.add(np);
  scene.add(box(1.0, 0.1, 0.12, mat(0xe0b861), -0.45, 0.91, 0.14));
}

/* meja dan kursi karyawan */
function deskAt(x, z, w) {
  scene.add(box(w, 0.07, 0.8, M.top, x, 0.76, z));
  [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (s) {
    scene.add(box(0.07, 0.74, 0.07, M.leg, x + s[0] * (w / 2 - 0.06), 0.37, z + s[1] * 0.34));
  });
  scene.add(box(0.1, 0.22, 0.08, M.stand, x, 0.9, z + 0.1));
  scene.add(box(0.72, 0.44, 0.04, M.mon, x, 1.2, z + 0.1));
  scene.add(box(0.64, 0.36, 0.01, M.scr, x, 1.2, z + 0.075));
}
const slots = [];
function seat(x, z) {
  slots.push({ x: x, z: z, sit: true, v: null, ry: -x * 0.04 });
  scene.add(box(0.62, 0.08, 0.62, M.chair, x, 0.34, z - 0.04));
  scene.add(box(0.62, 0.6, 0.07, M.chair, x, 0.72, z - 0.32));
  scene.add(box(0.07, 0.3, 0.07, M.leg, x, 0.15, z - 0.04));
  scene.add(box(0.5, 0.04, 0.5, M.leg, x, 0.03, z - 0.04));
  deskAt(x, z + 1.0, 1.7);
}
[-3.6, -1.2, 1.2, 3.6].forEach(function (x) { seat(x, -3.0); });
[-4.8, -2.4, 0, 2.4, 4.8].forEach(function (x) { seat(x, -5.3); });
[-3.6, -1.2, 1.2, 3.6].forEach(function (x) { seat(x, -7.6); });

'''
cut("/* ================= dunia ================= */", "/* ================= karakter balok ================= */", WORLD, "dunia")

# ---------- 4. animasi dunia: buang api, bara, lampu api ----------
cut("  fireLight.intensity = ", "  for (let i = confetti.length - 1", "  /* kantor: tidak ada animasi api */\n", "updateWorld")

# ---------- 5. baju CEO ----------
SHIRT = r'''function shirtTexture() {
  const c = newCanvas(160, 190), g = c.getContext("2d");
  g.fillStyle = "#1f2a44"; g.fillRect(0, 0, 160, 190);
  g.fillStyle = "#f7f8fb"; g.beginPath(); g.moveTo(50, 0); g.lineTo(110, 0); g.lineTo(80, 96); g.closePath(); g.fill();
  g.fillStyle = "#f4d1b3"; g.beginPath(); g.moveTo(62, 0); g.lineTo(98, 0); g.lineTo(80, 36); g.closePath(); g.fill();
  g.fillStyle = "#2c3a5e";
  g.beginPath(); g.moveTo(48, 0); g.lineTo(62, 0); g.lineTo(80, 36); g.lineTo(80, 104); g.lineTo(30, 74); g.closePath(); g.fill();
  g.beginPath(); g.moveTo(112, 0); g.lineTo(98, 0); g.lineTo(80, 36); g.lineTo(80, 104); g.lineTo(130, 74); g.closePath(); g.fill();
  g.strokeStyle = "#0e1424"; g.lineWidth = 3; g.lineCap = "round";
  g.beginPath(); g.moveTo(62, 0); g.lineTo(80, 36); g.lineTo(98, 0); g.moveTo(80, 104); g.lineTo(80, 190); g.stroke();
  g.fillStyle = "#e0b861"; g.beginPath(); g.arc(72, 128, 3.5, 0, 7); g.fill(); g.beginPath(); g.arc(72, 158, 3.5, 0, 7); g.fill();
  g.fillStyle = "#e0b861"; rr(g, 104, 112, 40, 18, 4); g.fill();
  g.fillStyle = "#2a2113"; g.font = "800 12px system-ui,sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText("CEO", 124, 122);
  return new THREE.CanvasTexture(c);
}
'''
cut("function shirtTexture() {", "function tagTexture(", SHIRT, "shirtTexture")

rep("pants: 0x2b3550, shirt: 0xffffff, shirtTex: shirtTexture()",
    "pants: 0x161c2e, shirt: 0x1f2a44, shirtTex: shirtTexture()", "anita-baju")
rep('label: "Anita", labelCol: "#ff9ccf"', 'label: "CEO Anita", labelCol: "#ffd27a"', "anita-label")

# ---------- 6. karyawan (penonton) berpakaian kantor ----------
rep("const SHIRTS = [0xd9534f, 0x3b82f6, 0x22a06b, 0xf2b705, 0x8b5cf6, 0xec4899, 0x14b8a6, 0xf97316];",
    "const SHIRTS = [0xffffff, 0xbcd4f2, 0xd9dde6, 0xf3d6dc, 0xcfe3d4, 0x9fb4d8, 0xe8e2d0, 0xb8c2d4];", "SHIRTS")
rep('const STYLES = ["hair", "hair", "cap", "beanie", "bald"];',
    'const STYLES = ["hair", "hair", "hair", "bald"];', "STYLES")
rep("v.c.root.rotation.y = Math.atan2(-slot.x, -slot.z);", "v.c.root.rotation.y = slot.ry || 0;", "arah-duduk")

# ---------- 7. gerak Anita: area depan meja, tanpa memutari api ----------
rep("const x = -3.6 + Math.random() * 7.2, z = -1.2 + Math.random() * 6.4;\n    if (Math.hypot(x, z) < 2.2) continue;",
    "const x = -3.6 + Math.random() * 7.2, z = 0.9 + Math.random() * 4.3;", "pickTarget")
rep("if (segDist(A.x, A.z, x, z) < 1.9) {", "if (false) {", "detour")

# ---------- 8. teks ajakan ----------
rep("untuk ngobrol bareng Anita</div>", "untuk rapat bareng CEO Anita</div>", "ajak")

# ---------- tulis ----------
bak = O.with_name("overlay.html.bak17")
n = 2
while bak.exists():
    bak = O.with_name("overlay.html.bak17_%d" % n); n += 1
shutil.copy(O, bak)
O.write_text(t)
print("cadangan:", bak.name)
print("overlay.html diubah jadi kantor CEO")

# ---------- bantu cari sisa nuansa camping di server.py ----------
S = B / "server.py"
if S.exists():
    pat = re.compile(r"unggun|camping|tenda|pohon|hutan|kemah|bintang|malam", re.I)
    hits = [(i + 1, l.strip()[:110]) for i, l in enumerate(S.read_text().split("\n")) if pat.search(l)]
    if hits:
        print("\nBaris di server.py yang masih bernuansa camping (kirim ke saya untuk diganti):")
        for i, l in hits[:25]:
            print("  %d: %s" % (i, l))
