import os, pathlib, shutil
B = pathlib.Path(os.environ.get("MBAH") or (pathlib.Path.home() / "mbah"))
O = B / "overlay.html"
t = O.read_text()
if "PELAMAR-CEO" in t:
    print("SUDAH TERPASANG (pelamar)"); raise SystemExit
assert "KANTOR-CEO" in t, "overlay belum versi kantor (jalankan pasang_kantor.py dulu)"

def rep(old, new, label):
    global t
    assert t.count(old) == 1, "anchor %s ketemu %d kali (harus 1)" % (label, t.count(old))
    t = t.replace(old, new)

def cut(a, b, new, label):
    global t
    assert t.count(a) == 1, "start %s ketemu %d kali" % (label, t.count(a))
    i = t.find(a); j = t.find(b, i); assert j != -1, "end " + label
    t = t[:i] + new + t[j:]

# 1. laptop CEO menghadap Anita (duduk di belakang meja), kertas digeser
rep("scene.add(box(0.62, 0.03, 0.42, mat(0xc3c8d2), 0.8, 0.885, -0.3));",
    "scene.add(box(0.95, 0.03, 0.45, mat(0xc3c8d2), 0, 0.885, -0.58)); /* PELAMAR-CEO */", "laptop")
rep("const lid = box(0.62, 0.4, 0.03, mat(0xaab0bd), 0.8, 1.1, -0.5); lid.rotation.x = -0.25; scene.add(lid);",
    "const lid = box(0.95, 0.55, 0.03, mat(0xaab0bd), 0, 1.17, -0.36); lid.rotation.x = 0.2; scene.add(lid);", "lid")
rep("mat(0xffffff), -0.5, 0.9, -0.35), box(0.46, 0.04, 0.34, mat(0xf0e6c8), -0.5, 0.95, -0.33));",
    "mat(0xffffff), -1.05, 0.9, -0.35), box(0.46, 0.04, 0.34, mat(0xf0e6c8), -1.05, 0.95, -0.33));", "kertas")

# 2. kursi kerja CEO
rep("  scene.add(box(1.0, 0.1, 0.12, mat(0xe0b861), -0.45, 0.91, 0.14));\n}\n",
'''  scene.add(box(1.0, 0.1, 0.12, mat(0xe0b861), -0.45, 0.91, 0.14));
}
{
  const lea = mat(0x1d2230), gold = mat(0xe0b861);
  scene.add(box(0.85, 0.1, 0.8, lea, 0, 0.34, -1.54));
  scene.add(box(0.85, 1.0, 0.12, lea, 0, 0.9, -1.9));
  scene.add(box(0.85, 0.06, 0.14, gold, 0, 1.42, -1.9));
  scene.add(box(0.1, 0.06, 0.6, lea, -0.5, 0.62, -1.54), box(0.1, 0.06, 0.6, lea, 0.5, 0.62, -1.54));
  scene.add(box(0.07, 0.3, 0.07, lea, -0.5, 0.47, -1.54), box(0.07, 0.3, 0.07, lea, 0.5, 0.47, -1.54));
  scene.add(box(0.09, 0.3, 0.09, M.leg, 0, 0.17, -1.54), box(0.8, 0.04, 0.8, M.leg, 0, 0.04, -1.54));
}
''', "kursi-ceo")

# 3. meja karyawan jadi latar (diisi pegawai), tempat penonton = area pelamar berdiri
rep("const slots = [];\nfunction seat(x, z) {\n  slots.push({ x: x, z: z, sit: true, v: null, ry: -x * 0.04 });",
    "const slots = [], npcSpots = [];\nfunction seat(x, z) {\n  npcSpots.push({ x: x, z: z });", "seat")
rep("[-3.6, -1.2, 1.2, 3.6].forEach(function (x) { seat(x, -7.6); });\n",
'''[-3.6, -1.2, 1.2, 3.6].forEach(function (x) { seat(x, -7.6); });
[[-3.4, 1.2], [-2.2, 1.2], [2.2, 1.2], [3.4, 1.2],
 [-3.1, 2.6], [-1.9, 2.6], [1.9, 2.6], [3.1, 2.6],
 [-2.8, 4.0], [-1.6, 4.0], [1.6, 4.0], [2.8, 4.0]].forEach(function (p) {
  slots.push({ x: p[0], z: p[1], sit: false, v: null, ry: p[0] < 0 ? 0.55 : -0.55 });
});
''', "slot-pelamar")

# 4. pose: mengetik, memegang map; kepala menunduk saat mengetik
rep("  if (p.talk && !p.walk && !p.sit) { tl = Math.sin(t * 2.3) * 0.3;",
'''  if (p.type) { tl = -1.0 + Math.sin(t * 15) * 0.08; tr = -1.0 + Math.sin(t * 12 + 1.3) * 0.08; }
  if (p.hold && !p.sit) tr = -0.9 + Math.sin(t * 1.3) * 0.04;
  if (p.talk && !p.walk && !p.sit) { tl = Math.sin(t * 2.3) * 0.3;''', "pose-type")
rep("c.headG.rotation.x = p.talk ? Math.sin(t * 6) * 0.05 + (p.level || 0) * 0.06 : 0;",
    "c.headG.rotation.x = p.talk ? Math.sin(t * 6) * 0.05 + (p.level || 0) * 0.06 : (p.type ? 0.28 : 0);", "kepala")

# 5. Anita duduk di kursi kerja, mengetik di laptop
rep("const SPEAK = { x: 0.6, z: 3.9 };", "const SPEAK = { x: 0.6, z: 3.9 };\nconst ANITA_SEAT = { x: 0, z: -1.5 };", "seat-anita")
cut("function updateAnita(dt, t) {", "/* ================= penonton ================= */",
'''function updateAnita(dt, t) {
  if (A.dance > 0) A.dance -= dt;
  if (A.wave > 0) A.wave -= dt;
  A.x = ANITA_SEAT.x; A.z = ANITA_SEAT.z; A.rot = 0;
  anita.root.position.set(A.x, 0, A.z);
  anita.root.rotation.y = 0;
  pose(anita, t, dt, { sit: true, type: true, talk: speaking, wave: A.wave > 0, dance: A.dance > 0, level: level });
  setAnitaFace(speaking ? level : 0, t);
}

''', "updateAnita")

# 6. penonton = pelamar (dasi, map lamaran), pegawai latar mengetik
rep('const STYLES = ["hair", "hair", "hair", "bald"];',
'''const STYLES = ["hair", "hair", "hair", "bald"];
const TIES = [0xc0392b, 0x2e5aa8, 0x1f2a44, 0x6b3fa0, 0x2f7a4f];
function applicantProps(c, h) {
  if (h % 5 !== 0) {
    const tm = mat(pick(TIES, h, 13));
    c.body.add(box(0.1, 0.5, 0.03, tm, 0, 1.22, 0.225), box(0.15, 0.1, 0.04, tm, 0, 1.52, 0.225));
  }
  c.armR.add(box(0.36, 0.46, 0.06, mat(0xc9a56b), -0.05, -0.88, 0.2), box(0.28, 0.06, 0.07, mat(0xf3ead6), -0.05, -0.68, 0.2));
}
const npcs = [];
function spawnNpcs() {
  npcSpots.forEach(function (s, i) {
    if (i === 2 || i === 6 || i === 10) return;
    const h = hash("pegawai" + i), skin = pick(SKINS, h, 3), hairCol = pick(HAIRS, h, 7), style = (h % 5 === 0) ? "bald" : "hair";
    const fc = newCanvas(128, 128); drawViewerFace(fc, skin, hairCol, style !== "hair");
    const c = makeChar({ skin: parseInt(skin.slice(1), 16), pants: pick(PANTS, h, 5), shirt: pick(SHIRTS, h, 1),
      faceTex: new THREE.CanvasTexture(fc), hairCol: parseInt(hairCol.slice(1), 16), style: style, capCol: 0, label: "x", labelCol: "#ffffff" });
    c.root.remove(c.root.children[c.root.children.length - 1]);
    c.root.position.set(s.x, 0, s.z); c.root.rotation.y = -s.x * 0.04; scene.add(c.root);
    npcs.push({ c: c, off: i * 1.7 });
  });
}
spawnNpcs();''', "STYLES")
rep("  scene.add(c.root);\n  return { name: name, c: c, slot: null,", "  scene.add(c.root);\n  applicantProps(c, h);\n  return { name: name, c: c, slot: null,", "spawnViewer")
rep("dance: groupDance > 0, walk: false });", "dance: groupDance > 0, walk: false, hold: true });", "hold")
rep("  /* kantor: tidak ada animasi api */\n", "  npcs.forEach(function (n) { pose(n.c, t + n.off, dt, { sit: true, type: true }); });\n", "npc-anim")

bak = O.with_name("overlay.html.bak19"); n = 2
while bak.exists():
    bak = O.with_name("overlay.html.bak19_%d" % n); n += 1
shutil.copy(O, bak); O.write_text(t)
print("cadangan:", bak.name); print("overlay.html: Anita duduk kerja, penonton jadi pelamar")
