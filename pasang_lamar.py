import os, pathlib, shutil
B = pathlib.Path(os.environ.get("MBAH") or (pathlib.Path.home() / "mbah"))
S, O = B / "server.py", B / "overlay.html"
st, ot = S.read_text(), O.read_text()
if "LAMAR_LINES" in st and "untuk melamar kerja bareng Anita Corp" in ot:
    print("SUDAH TERPASANG (melamar)"); raise SystemExit

def cadangan(p, nama):
    b = p.with_name(nama); n = 2
    while b.exists():
        b = p.with_name("%s_%d" % (nama, n)); n += 1
    shutil.copy(p, b); print("cadangan:", b.name)

def ganti(t, old, new, label, wajib=True):
    c = t.count(old)
    if c == 0 and not wajib:
        return t
    assert c == 1, "anchor %s ketemu %d kali" % (label, c)
    return t.replace(old, new)

def potong(t, a, b, new, label):
    if t.count(a) == 0:
        return t
    assert t.count(a) == 1, "start " + label
    i = t.find(a); j = t.find(b, i); assert j != -1, "end " + label
    return t[:i] + new + t[j:]

# --- server.py: hapus kalimat lama (lewati kalau sudah terhapus) ---
st = potong(st, '    [\n        "Pertanyaan santai dulu ya.', '    [\n        "Ada challenge seru', "", "kota")
st = potong(st, '    [\n        "Malam ini api unggunnya hangat', '    [\n        "Kakak bisa tanya apa saja', "", "unggun")
st = ganti(st, '''semua penonton yang duduk di sekitar api unggun ikut joget massal. Ayo kita ramaikan!",
        "Tidak kirim mawar juga tidak apa-apa kok. Cukup tinggalkan komentar atau tekan suka, Anita sudah senang sekali.",
''', '''semua karyawan di kantor ikut joget massal. Ayo kita ramaikan!",
''', "challenge", False)
if "ASMR_SEGMENTS = []" not in st:
    st = potong(st, "ASMR_SEGMENTS = [", "PLAYLIST = []", "ASMR_SEGMENTS = []\n\n", "asmr")

# --- server.py: hapus kalimat yang ditunjuk pengguna ---
st = potong(st, '    [\n        "Kakak bisa tanya apa saja', "]\n\nASMR_SEGMENTS", "", "tanya-apa-saja")
st = ganti(st, '        "Tenang kak, ini cuma seru-seruan di live, bukan lowongan kerja sungguhan. Tapi semua yang melamar Anita terima jadi karyawan kesayangan!",\n', "", "tenang1", False)
st = ganti(st, '    "Tenang kak, ini cuma seru-seruan, bukan lowongan kerja sungguhan. Tapi semua yang melamar, Anita terima jadi karyawan kesayangan.",\n', "", "tenang2", False)

# --- server.py: ajakan jadi "ketik melamar" ---
st = ganti(st, "ayo ketik lamaranmu di chat.", "ayo ketik melamar di chat.", "join", False)
st = ganti(st, "Yang berminat, ketik lamaran kakak di chat ya.", "Yang berminat, ketik melamar di chat ya.", "idle1", False)
st = ganti(st, "Ketik siap kerja di chat.", "Ketik melamar di chat.", "idle2", False)
st = ganti(st, '"Caranya gampang, ketik lamaran singkat kakak di chat, misalnya nama dan alasan kakak mau kerja bareng Anita. Nanti Anita baca satu per satu.",',
    '"Caranya gampang, ketik kata melamar di chat, nanti Anita baca dan langsung terima kakak jadi karyawan baru.",', "host", False)

# --- server.py: balasan otomatis kalau penonton mengetik melamar ---
if "LAMAR_LINES" not in st:
    st = ganti(st, "async def ask_ai(user: str, kind: str, text: str) -> str:\n", '''LAMAR_LINES = [
    "lamaran kakak Anita terima! Selamat bergabung jadi karyawan baru di Anita Corp.",
    "wah ada pelamar baru, kakak diterima! Selamat bekerja di tim Anita Corp ya.",
    "siap, kakak resmi jadi karyawan Anita Corp. Selamat bergabung, jangan lupa ikuti Anita ya!",
    "mantap, lamaran kakak Anita baca dan langsung diterima. Selamat datang di tim!",
]


async def ask_ai(user: str, kind: str, text: str) -> str:
''', "ask_ai-def")
    st = ganti(st, '''    if kind == "join":
        return _random.choice(JOIN_LINES)
''', '''    if kind == "join":
        return _random.choice(JOIN_LINES)
    if kind == "chat" and "melamar" in text.lower():
        return _random.choice(LAMAR_LINES)
''', "ask_ai-cabang")
compile(st, "server.py", "exec")

# --- overlay.html: banner ---
if "untuk melamar kerja bareng Anita Corp" not in ot:
    ot = ganti(ot, '<div id="ajak">Ketik di <b>chat</b> untuk rapat bareng CEO Anita</div>',
        '<div id="ajak">Ketik <b>melamar</b> untuk melamar kerja bareng Anita Corp</div>', "banner")
    ot = ganti(ot, "  @media (orientation:landscape){\n",
        "  @media (orientation:portrait){#ajak{white-space:normal;width:92%;border-radius:22px;line-height:1.25;font-size:16px;padding:7px 14px}#tantang{top:22%}}\n  @media (orientation:landscape){\n", "css")
    cadangan(O, "overlay.html.bak18"); O.write_text(ot); print("overlay.html: banner diubah")

cadangan(S, "server.py.bak18"); S.write_text(st); print("server.py diubah")
