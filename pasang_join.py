import io, os, pathlib, py_compile, re, shutil, tokenize

P = pathlib.Path(os.environ.get("MBAH") or (pathlib.Path.home() / "mbah")) / "server.py"
lama = P.read_text(encoding="utf-8")

# 1. komentar "join" (dan "melamar") sama-sama dibalas "diterima kerja"
baru, n_picu = re.subn(r'(["\'])melamar\1 in text\.lower\(\)',
                       r're.search(r"\\b(join|melamar)\\b", text, re.I)', lama)
if n_picu and not re.search(r"^import re\b", baru, re.M):
    baru = "import re\n" + baru

# 2. ganti kata di kalimat yang diucapkan Anita (hanya isi teks, bukan kode)
def ubah(s):
    if '(join|melamar)' in s:
        return s
    s = re.sub(r"\b(?:kata )?melamar\b", "join ke perusahaan kami", s, flags=re.I)
    return re.sub(r"\b([Kk]etik) join\b(?! ke perusahaan)", r"\1 join ke perusahaan kami", s)

baris = baru.splitlines(True)
awal = [0]
for b in baris:
    awal.append(awal[-1] + len(b))
jenis = {tokenize.STRING, getattr(tokenize, "FSTRING_MIDDLE", tokenize.STRING)}
ganti = []
for t in tokenize.generate_tokens(io.StringIO(baru).readline):
    if t.type in jenis and ubah(t.string) != t.string:
        a = awal[t.start[0] - 1] + t.start[1]
        z = awal[t.end[0] - 1] + t.end[1]
        ganti.append((a, z, ubah(t.string)))
for a, z, s in reversed(ganti):
    baru = baru[:a] + s + baru[z:]

if baru == lama:
    print("Tidak ada yang perlu diubah."); raise SystemExit

n = 1
while (cad := P.with_name("server.py.bak_join%d" % n)).exists():
    n += 1
shutil.copy(P, cad)
P.write_text(baru, encoding="utf-8")
try:
    py_compile.compile(str(P), doraise=True)
except Exception as e:
    shutil.copy(cad, P); print("GAGAL, file dikembalikan:", e); raise SystemExit(1)

print("Berhasil. Cadangan:", cad.name)
print("Kalimat diubah:", len(ganti), "| pemicu 'join':", "ya" if re.search(r"\(join\|melamar\)", baru) else "TIDAK DITEMUKAN")
for i, b in enumerate(baru.splitlines(), 1):
    if "join ke perusahaan" in b:
        print(i, b.strip()[:120])
