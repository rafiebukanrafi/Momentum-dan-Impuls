# =====================================================
# MOMENTUM & IMPULS - tumbukan 1 dimensi (tema gelap)
# Rumus: p = m.v ; Ek = 1/2.m.v^2
#   vA' = (mA.vA + mB.vB - mB.e.(vA-vB)) / (mA+mB)
#   vB' = (mA.vA + mB.vB + mA.e.(vA-vB)) / (mA+mB)
# =====================================================
import math
import os
import random
import struct
import tempfile
import tkinter as tk
import tkinter.font as tkfont
import wave

try:
    import winsound                      # modul suara bawaan Windows
except ImportError:
    winsound = None

# ---------- SUARA (dibuat sendiri lewat rumus gelombang, tanpa file luar) ----------
SR = 22050                               # sampel per detik

def bikin_wav(nama, sampel):
    """Simpan daftar sampel (-1..1) menjadi file WAV sementara."""
    path = os.path.join(tempfile.gettempdir(), nama)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 30000)) for x in sampel))
    return path

def suara_mulai():
    """Nada naik pendek saat benda diluncurkan."""
    out, ph = [], 0.0
    for i in range(int(SR * 0.2)):
        t = i / SR
        ph += 2 * math.pi * (300 + 3500 * t) / SR
        out.append(math.sin(ph) * 0.35 * min(1, t * 40) * (1 - t / 0.2))
    return bikin_wav("mulai.wav", out)

def suara_tumbukan(e, kuat):
    """Dentuman rendah + derak + dentang logam. Makin kuat tabrakan, makin keras;
    makin lenting (e besar), makin terdengar dentang logamnya."""
    amp = min(1.0, 0.45 + 0.55 * kuat / 10)
    out, ph = [], 0.0
    for i in range(int(SR * 0.6)):
        t = i / SR
        ph += 2 * math.pi * (40 + 60 * math.exp(-8 * t)) / SR
        x = math.sin(ph) * math.exp(-6 * t)                          # dentuman
        x += random.uniform(-1, 1) * math.exp(-30 * t) * 0.7           # derak
        x += math.sin(2 * math.pi * 880 * t) * math.exp(-9 * t) * 0.35 * e   # dentang
        out.append(x * amp * 0.8)
    return bikin_wav("tumbukan.wav", out)

try:
    SND_MULAI = suara_mulai()
except Exception:
    SND_MULAI = None

def mainkan(path):
    if path and winsound and suara.get():
        try:
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        except Exception:
            pass

def henti_suara():
    """Hentikan suara yang sedang diputar (dipakai saat Jeda / Ulang)."""
    if winsound:
        try:
            winsound.PlaySound(None, winsound.SND_PURGE)
        except Exception:
            pass

BG, PANEL, CARD, LINE = "#0a1223", "#101b33", "#0d172b", "#22314f"
FG, MUT, GOLD = "#e8edf7", "#8fa0bf", "#d4a02e"
CA, CB = "#2d5086", "#862a38"          # warna cart A dan B

root = tk.Tk()
root.title("Momentum & Impuls")
root.geometry("1000x640")
root.configure(bg=BG)
root.attributes("-fullscreen", True)                 # mulai dalam layar penuh
root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))   # Esc = keluar layar penuh
root.bind("<F11>", lambda e: root.attributes("-fullscreen", not root.attributes("-fullscreen")))
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

ready = False                           # supaya refresh() tidak jalan sebelum widget siap
S = {"run": False, "job": None, "paused": False}         # variabel simulasi yang bergerak

def cw(m):                              # lebar cart mengikuti massa
    return 40 + 6 * m

def calc(ma, mb, a, b, e):
    """RUMUS kecepatan akhir. Tumbukan hanya terjadi jika A lebih cepat dari B."""
    if a <= b:
        return a, b
    va = (ma * a + mb * b - mb * e * (a - b)) / (ma + mb)
    vb = (ma * a + mb * b + ma * e * (a - b)) / (ma + mb)
    return va, vb

# ---------- PANEL KANAN: slider + kartu hasil ----------
left = tk.Frame(root, bg=PANEL, highlightbackground=LINE, highlightthickness=1)
left.grid(row=0, column=0, padx=(14, 7), pady=14, sticky="nsew")
right = tk.Frame(root, bg=PANEL, highlightbackground=LINE, highlightthickness=1)
right.grid(row=0, column=1, padx=(7, 14), pady=14, sticky="ns")   # panel kanan memanjang sampai bawah

def refresh(*_):
    if not ready:
        return
    ma, mb, a, b, e = vals()
    va, vb = calc(ma, mb, a, b, e)
    p0, p1 = ma * a + mb * b, ma * va + mb * vb
    k0 = 0.5 * ma * a ** 2 + 0.5 * mb * b ** 2
    k1 = 0.5 * ma * va ** 2 + 0.5 * mb * vb ** 2
    for lbl, v in ((c_p0, p0), (c_p1, p1), (c_k0, k0), (c_k1, k1),
                   (c_v1, va), (c_v2, vb), (c_kl, k0 - k1)):
        lbl.config(text=f"{v:.2f}")
    if a <= b:
        note.config(text="A tidak lebih cepat dari B - tidak terjadi tumbukan.")
    elif e >= 1:
        note.config(text="Lenting sempurna - momentum dan energi kinetik sama-sama kekal.")
    elif e <= 0:
        note.config(text="Tidak lenting - kedua benda menyatu, energi kinetik paling banyak hilang.")
    else:
        note.config(text="Lenting sebagian - sebagian energi kinetik hilang menjadi panas dan bunyi.")
    q = lambda x: f"({x:g})"
    if a > b:
        rumus_angka.config(text=(
            f"p awal    = {ma:g}·{q(a)} + {mb:g}·{q(b)} = {p0:.2f} kg·m/s\n"
            f"Ek awal   = ½·{ma:g}·{q(a)}² + ½·{mb:g}·{q(b)}² = {k0:.2f} J\n"
            f"vA' = ({ma:g}·{q(a)} + {mb:g}·{q(b)} − {mb:g}·{e:.1f}·{q(a - b)}) / {ma + mb:g} = {va:.2f} m/s\n"
            f"vB' = ({ma:g}·{q(a)} + {mb:g}·{q(b)} + {ma:g}·{e:.1f}·{q(a - b)}) / {ma + mb:g} = {vb:.2f} m/s\n"
            f"Ek hilang = {k0:.2f} − {k1:.2f} = {k0 - k1:.2f} J"))
    else:
        rumus_angka.config(text="vA <= vB : tidak terjadi tumbukan,\nkecepatan kedua benda tidak berubah.")
    if not S["run"]:
        W = geom()[0]
        S.update(parts=[], ring=None, bum=0, shake=0, ta=[], tb=[], ek0=None,
                 smax=max(abs(ma * a), abs(mb * b), abs(ma * va), abs(mb * vb), abs(p0), 1))
        draw(W * 0.18, W * 0.62, ma, mb, a, b)

def slider(text, lo, hi, res, val, unit):
    row = tk.Frame(right, bg=PANEL)
    row.pack(fill="x", padx=16, pady=(8, 0))
    tk.Label(row, text=text, bg=PANEL, fg=MUT, font=("Arial", 9)).pack(side="left")
    lbl = tk.Label(row, bg=PANEL, fg=GOLD, font=("Arial", 9, "bold"))
    lbl.pack(side="right")
    s = tk.Scale(right, from_=lo, to=hi, resolution=res, orient="horizontal",
                 showvalue=False, bg=PANEL, troughcolor=LINE, activebackground=GOLD,
                 highlightthickness=0, bd=0, sliderlength=16, length=360,
                 command=lambda v: (lbl.config(text=f"{float(v):.1f}{unit}"), refresh()))
    s.set(val)
    s.pack(padx=16)
    lbl.config(text=f"{val:.1f}{unit}")
    return s

tk.Label(right, text="Momentum & Impuls", bg=PANEL, fg=FG,
         font=("Georgia", 16, "bold")).pack(anchor="w", padx=16, pady=(14, 2))
tk.Label(right, bg=PANEL, fg=MUT, font=("Arial", 9), justify="left", wraplength=360,
         text="Atur massa, kecepatan, dan tingkat kelentingan, lalu jalankan tumbukan. Momentum total "
              "selalu tetap; energi kinetik hanya kekal pada tumbukan lenting sempurna (e = 1).").pack(anchor="w", padx=16)

sa = slider("Massa A", 0.5, 5, 0.5, 2.0, " kg")
sb = slider("Massa B", 0.5, 5, 0.5, 1.0, " kg")
sva = slider("Kecepatan A", 0, 10, 0.5, 4.0, " m/s")
svb = slider("Kecepatan B", -5, 5, 0.5, 0.0, " m/s")
se = slider("Restitusi e", 0, 1, 0.1, 1.0, "")

def vals():
    return sa.get(), sb.get(), sva.get(), svb.get(), se.get()

suara = tk.BooleanVar(value=True)         # centang = suara nyala
tk.Checkbutton(right, text="Suara", variable=suara, bg=PANEL, fg=FG, selectcolor=CARD,
               activebackground=PANEL, activeforeground=FG,
               font=("Arial", 10)).pack(anchor="w", padx=16, pady=(8, 0))
tombol = tk.Frame(right, bg=PANEL)
tombol.pack(fill="x", padx=16, pady=12)
tombol.columnconfigure(0, weight=1)
tombol.columnconfigure(1, weight=1)
tk.Button(tombol, text="▶  Mainkan bang", bg=GOLD, fg="#1a1405", font=("Arial", 12, "bold"),
          relief="flat", pady=8, command=lambda: mulai()).grid(row=0, column=0, columnspan=2, sticky="ew")
btn_jeda = tk.Button(tombol, text="❚❚  Jeda", bg="#26385c", fg=FG, activebackground="#2f4673",
                     activeforeground=FG, font=("Arial", 11, "bold"), relief="flat", pady=6,
                     command=lambda: jeda())
btn_jeda.grid(row=1, column=0, sticky="ew", padx=(0, 3), pady=(6, 0))
tk.Button(tombol, text="↻  Ulang", bg="#26385c", fg=FG, activebackground="#2f4673",
          activeforeground=FG, font=("Arial", 11, "bold"), relief="flat", pady=6,
          command=lambda: ulang()).grid(row=1, column=1, sticky="ew", padx=(3, 0), pady=(6, 0))

cards = tk.Frame(right, bg=PANEL)
cards.pack(fill="both", expand=True, padx=16)

def card(title, unit, r, c, span=1):
    f = tk.Frame(cards, bg=CARD, highlightbackground=LINE, highlightthickness=1)
    f.grid(row=r, column=c, columnspan=span, sticky="nsew", padx=3, pady=3)
    tk.Label(f, text=title, bg=CARD, fg=MUT, font=("Arial", 8)).pack(anchor="w", padx=8, pady=(6, 0))
    v = tk.Label(f, text="0.00", bg=CARD, fg=GOLD, font=("Arial", 15, "bold"))
    v.pack(anchor="w", padx=8)
    tk.Label(f, text=unit, bg=CARD, fg=MUT, font=("Arial", 8)).pack(anchor="w", padx=8, pady=(0, 6))
    return v

c_p0 = card("MOMENTUM SEBELUM", "kg·m/s", 0, 0)
c_p1 = card("MOMENTUM SESUDAH", "kg·m/s", 0, 1)
c_k0 = card("EK SEBELUM", "joule", 1, 0)
c_k1 = card("EK SESUDAH", "joule", 1, 1)
c_v1 = card("KECEPATAN AKHIR V1", "m/s", 2, 0)
c_v2 = card("KECEPATAN AKHIR V2", "m/s", 2, 1)
c_kl = card("ENERGI KINETIK HILANG (PANAS / BUNYI)", "joule", 3, 0, 2)
cards.columnconfigure(0, weight=1)
cards.columnconfigure(1, weight=1)
for _r in range(4):                 # baris kartu ikut melebar ke bawah
    cards.rowconfigure(_r, weight=1)

note = tk.Label(right, bg="#1a2540", fg=FG, font=("Arial", 9), wraplength=340,
                justify="left", padx=8, pady=8)
note.pack(fill="x", padx=19, pady=(6, 14))

# ---------- PANEL KIRI: lintasan & cart ----------
tk.Label(left, text="Tumbukan 1 dimensi pada lintasan tanpa gesekan", bg=PANEL, fg=MUT,
         font=("Arial", 9)).pack(anchor="w", padx=12, pady=(10, 0))
f_rumus = tkfont.Font(family="Consolas", size=12)                   # ukuran font menyesuaikan lebar layar
f_rumus_b = tkfont.Font(family="Consolas", size=12, weight="bold")
rumus = tk.LabelFrame(left, text="  RUMUS YANG DIPAKAI  ", bg=CARD, fg=GOLD, bd=2, relief="groove",
                      font=("Arial", 13, "bold"))
rumus.pack(side="bottom", fill="x", padx=10, pady=(0, 10))
tk.Label(rumus, bg=CARD, fg="#ffffff", justify="left", font=f_rumus,
         text="1.  p = m · v\n"
              "2.  Ek = ½ · m · v²\n"
              "3.  mA·vA + mB·vB = mA·vA' + mB·vB'   (kekekalan momentum)\n"
              "4.  e = (vB' − vA') / (vA − vB)        (restitusi)\n"
              "5.  vA' = (mA·vA + mB·vB − mB·e·(vA−vB)) / (mA+mB)\n"
              "6.  vB' = (mA·vA + mB·vB + mA·e·(vA−vB)) / (mA+mB)\n"
              "7.  Ek hilang = Ek awal − Ek akhir").pack(side="left", anchor="n", padx=14, pady=10)
tk.Frame(rumus, bg=LINE, width=2).pack(side="left", fill="y", pady=10)        # garis pemisah
rumus_angka = tk.Label(rumus, bg=CARD, fg=GOLD, justify="left", font=f_rumus_b)
rumus_angka.pack(side="left", anchor="n", padx=14, pady=10)

def atur_font(event=None):
    """Makin lebar layar, makin besar tulisan rumus (10 - 16 pt)."""
    ukuran = max(10, min(16, int(left.winfo_width() / 105)))
    f_rumus.config(size=ukuran)
    f_rumus_b.config(size=ukuran)
left.bind("<Configure>", atur_font)
cv = tk.Canvas(left, width=540, height=560, bg=PANEL, highlightthickness=0)
cv.pack(fill="both", expand=True, padx=6, pady=6)
cv.bind("<Configure>", lambda e: refresh())

STARS = [(random.random(), random.random() * 0.5, random.choice((1, 1, 2))) for _ in range(60)]

def geom():
    """Ukuran kanvas saat ini, faktor skala k, dan posisi y lantai."""
    W, H = max(cv.winfo_width(), 300), max(cv.winfo_height(), 300)
    k = max(1.0, min(W / 540, H / 560))
    return W, H, k, H * 0.5

def draw(xa, xb, ma, mb, v1, v2):
    s = S
    W, H, k, TY = geom()
    ox = oy = 0.0
    if s.get("shake", 0) > 0:                        # layar bergetar saat tabrakan
        ox, oy = random.uniform(-5, 5) * k, random.uniform(-3, 3) * k
    cv.delete("all")
    for fx, fy, sz in STARS:                         # bintang latar
        cv.create_oval(fx * W, fy * H, fx * W + sz, fy * H + sz, fill="#2b3d63", outline="")
    TY += oy; xa += ox; xb += ox
    cv.create_line(0, TY, W, TY, fill=LINE, width=3)
    for x in range(0, int(W), int(40 * k)):
        cv.create_line(x, TY, x, TY + 6 * k, fill=LINE)
    cv.create_line(W * 0.62, TY - 210 * k, W * 0.62, TY, fill=LINE, dash=(2, 4))

    # jejak gerak (lingkaran mengecil di belakang cart)
    for key, col in (("ta", "#1b3358"), ("tb", "#4a1a24")):
        tr = s.get(key, [])
        for i, tx in enumerate(tr):
            r = (i + 1) / len(tr) * 7 * k
            cv.create_oval(tx + ox - r, TY - 6 * k - r, tx + ox + r, TY - 6 * k + r, fill=col, outline="")

    for x, m, nm, col, top, v, key in ((xa, ma, "A", CA, "#4f7cc4", v1, "ga"),
                                       (xb, mb, "B", CB, "#c4505f", v2, "gb")):
        w = cw(m) * k
        if abs(v) > 3 and s.get("run"):              # garis kecepatan
            d = -1 if v > 0 else 1
            L = min(abs(v) * 4, 40) * k
            for j in (14, 22, 30):
                cv.create_line(x + d * w / 2, TY - j * k, x + d * (w / 2 + L), TY - j * k, fill="#6f86b0")
        cv.create_rectangle(x - w / 2, TY - 46 * k, x + w / 2, TY - 8 * k, fill=col, outline=top, width=2)
        cv.create_rectangle(x - w / 2, TY - 46 * k, x + w / 2, TY - 38 * k, fill=top, outline="")
        for wx in (x - w / 3, x + w / 3):            # roda berputar
            r = 6 * k
            cv.create_oval(wx - r, TY - 12 * k, wx + r, TY, fill=BG, outline=MUT)
            a = s.get(key, 0)
            cv.create_line(wx, TY - 6 * k, wx + math.cos(a) * r, TY - 6 * k + math.sin(a) * r, fill=MUT)
        cv.create_text(x, TY - 32 * k, text=nm, fill=FG, font=("Arial", int(10 * k), "bold"))
        cv.create_text(x, TY - 18 * k, text=f"{m:.1f} kg", fill=FG, font=("Arial", int(8 * k)))
        p = m * v                                     # momentum: p = m . v
        if abs(p) > 0.05:                             # panjang panah sebanding dengan p
            L = max(-120, min(120, p * 4)) * k
            cv.create_line(x, TY - 78 * k, x + L, TY - 78 * k, arrow="last", fill=GOLD, width=3)
        cv.create_text(x, TY - 96 * k, text=f"p = {p:.1f}", fill=GOLD, font=("Arial", int(9 * k), "bold"))
        cv.create_text(x, TY - 110 * k, text=f"v = {v:.1f} m/s", fill=MUT, font=("Arial", int(9 * k)))

    for x, y, _, _, life, col, sz in s.get("parts", []):   # percikan api
        r = sz * k * life / 30
        cv.create_oval(x + ox - r, y + oy - r, x + ox + r, y + oy + r, fill=col, outline="")
    ring = s.get("ring")                                   # gelombang kejut
    if ring:
        cv.create_oval(ring[0] + ox - ring[2], ring[1] + oy - ring[2], ring[0] + ox + ring[2],
                       ring[1] + oy + ring[2], outline=GOLD, width=max(1, ring[3] // 6))
    if s.get("bum", 0) > 0:
        n = 34 - s["bum"]
        cv.create_text((xa + xb) / 2, TY - 150 * k - n * 1.2, text="DUAR🤯💣👻☠!", fill=GOLD,
                       font=("Arial", int((24 + n * 0.3) * k), "bold"))

    # diagram momentum + batang energi
    pa, pb = ma * v1, mb * v2
    sc = W * 0.35 / s.get("smax", 1)
    mid, by = W / 2, TY + 44 * k
    cv.create_line(mid, by - 6 * k, mid, by + 80 * k, fill=LINE, dash=(2, 3))
    for i, (nm, val, col) in enumerate((("p A", pa, CA), ("p B", pb, CB), ("Σp total", pa + pb, "#2f9e6a"))):
        y = by + i * 26 * k
        cv.create_rectangle(mid, y, mid + val * sc, y + 18 * k, fill=col, outline="")
        cv.create_text(14, y + 9 * k, text=nm, anchor="w", fill=MUT, font=("Arial", int(9 * k)))
        cv.create_text(W - 14, y + 9 * k, text=f"{val:.2f}", anchor="e", fill=FG, font=("Arial", int(9 * k)))
    ek = 0.5 * ma * v1 ** 2 + 0.5 * mb * v2 ** 2
    e0 = s.get("ek0") or ek
    fr = min(1.0, ek / e0) if e0 > 0 else 1.0
    ey = by + 92 * k
    cv.create_rectangle(14, ey, W - 14, ey + 14 * k, fill="#e0503c", outline="")
    cv.create_rectangle(14, ey, 14 + (W - 28) * fr, ey + 14 * k, fill=GOLD, outline="")
    cv.create_text(14, ey + 26 * k, anchor="w", fill=MUT, font=("Arial", int(9 * k)),
                   text=f"Energi kinetik: {fr * 100:.0f}% tersisa ({100 - fr * 100:.0f}% hilang sebagai panas/bunyi)")
    cv.create_text(14, H - 24, anchor="w", fill=MUT, font=("Arial", 10), width=W - 28,
                   text="Benda A diluncurkan ke arah Benda B pada lintasan tanpa gesekan - "
                        "perhatikan total momentum tetap konstan.")

# ---------- ANIMASI ----------
def mulai():
    if S["job"]:
        root.after_cancel(S["job"])
    ma, mb, a, b, e = vals()
    va, vb = calc(ma, mb, a, b, e)
    W = geom()[0]
    S.update(run=True, paused=False, col=False, xa=W * 0.18, xb=W * 0.62, v1=a, v2=b,
             fa=va, fb=vb, ma=ma, mb=mb, a=a, b=b, e=e,
             parts=[], ring=None, bum=0, shake=0, slow=0, ta=[], tb=[], ga=0.0, gb=0.0,
             smax=max(abs(ma * a), abs(mb * b), abs(ma * va), abs(mb * vb), abs(ma * a + mb * b), 1),
             ek0=0.5 * ma * a ** 2 + 0.5 * mb * b ** 2,
             snd=suara_tumbukan(e, a - b) if a > b else None)
    btn_jeda.config(text="❚❚  Jeda")
    mainkan(SND_MULAI)
    tick()

def tick():
    s = S
    if not s["run"] or s["paused"]:         # berhenti saat dijeda
        return
    W, H, k, TY = geom()
    f = 0.25 if s["slow"] > 0 else 1.0                # gerak lambat sesaat setelah tabrakan
    if s["slow"] > 0:
        s["slow"] -= 1
    # tumbukan: cart bersentuhan -> kecepatan diganti hasil rumus + efek
    if not s["col"] and s["a"] > s["b"] and \
            s["xa"] + cw(s["ma"]) * k / 2 >= s["xb"] - cw(s["mb"]) * k / 2:
        s["col"] = True
        s["v1"], s["v2"] = s["fa"], s["fb"]
        mainkan(s["snd"])                        # bunyi tabrakan
        cx, cy = (s["xa"] + s["xb"]) / 2, TY - 24 * k
        s.update(slow=22, shake=14, bum=34, ring=[cx, cy, 10 * k, 22])
        for i in range(38):                            # percikan api
            ang, sp = random.uniform(0, 6.283), random.uniform(2, 9) * k
            s["parts"].append([cx, cy, math.cos(ang) * sp, math.sin(ang) * sp - 2, 30,
                               (GOLD, "#fff3c4", "#ff8a3d")[i % 3], random.uniform(2, 4)])
        for _ in range(int((1 - s["e"]) * 25)):        # asap panas = energi yang hilang
            s["parts"].append([cx + random.uniform(-20, 20) * k, cy, random.uniform(-1, 1) * k,
                               random.uniform(-4, -1) * k, 40, "#e0503c", random.uniform(3, 6)])
    # posisi baru = posisi lama + v . skala . dt  (40 px per m/s, dt = 0.02 s)
    s["xa"] += s["v1"] * 40 * k * 0.02 * f
    s["xb"] += s["v2"] * 40 * k * 0.02 * f
    s["ga"] += s["v1"] * 0.25 * f
    s["gb"] += s["v2"] * 0.25 * f
    s["ta"].append(s["xa"]); s["tb"].append(s["xb"])
    if len(s["ta"]) > 14:
        s["ta"].pop(0); s["tb"].pop(0)
    for q in s["parts"]:
        q[0] += q[2] * f; q[1] += q[3] * f; q[3] += 0.25 * k * f; q[4] -= 1
    s["parts"] = [q for q in s["parts"] if q[4] > 0]
    if s["ring"]:
        s["ring"][2] += 4 * k; s["ring"][3] -= 1
        if s["ring"][3] <= 0:
            s["ring"] = None
    s["shake"] = max(0, s["shake"] - 1)
    s["bum"] = max(0, s["bum"] - 1)
    draw(s["xa"], s["xb"], s["ma"], s["mb"], s["v1"], s["v2"])
    out = min(s["xa"], s["xb"]) < -80 * k or max(s["xa"], s["xb"]) > W + 80 * k
    if out and not s["parts"] and not s["ring"]:
        s["run"] = False
        return
    s["job"] = root.after(20, tick)

# ---------- JEDA & ULANG ----------
def jeda():
    """Tombol Jeda: hentikan animasi sementara. Klik lagi (Lanjut) untuk meneruskan."""
    if not S["run"]:
        return
    if S["paused"]:
        S["paused"] = False
        btn_jeda.config(text="❚❚  Jeda")
        tick()
    else:
        S["paused"] = True
        if S["job"]:
            root.after_cancel(S["job"])
        henti_suara()
        btn_jeda.config(text="▶  Lanjut")

def ulang():
    """Tombol Ulang: kembalikan benda ke posisi awal, siap dimainkan lagi."""
    if S["job"]:
        root.after_cancel(S["job"])
    S.update(run=False, paused=False, job=None)
    henti_suara()
    btn_jeda.config(text="❚❚  Jeda")
    refresh()

ready = True
refresh()
root.mainloop()
