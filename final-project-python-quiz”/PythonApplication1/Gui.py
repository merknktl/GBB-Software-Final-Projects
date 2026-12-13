from tkinter import *
from tkinter import messagebox
from gecis import ekran_ac
import sys
import sqlite3
import os

SORULAR = [
    {
        "soru": "Python hangi programlama yaklaşımını destekler?",
        "secenekler": ["Sadece nesne yönelimli", "Çok paradigmalı", "Sadece fonksiyonel", "Sadece prosedürel"],
        "dogru": 1,
    },
    {
        "soru": "SQLite veritabanı hangi dosya uzantısına sahiptir?",
        "secenekler": [".sql", ".db", ".txt", ".exe"],
        "dogru": 1,
    },
    {
        "soru": "Tkinter hangi programlama dili için GUI kütüphanesidir?",
        "secenekler": ["Java", "C++", "Python", "JavaScript"],
        "dogru": 2,
    },
]
kullanici_adi = sys.argv[1] if len(sys.argv) > 1 else ""
soru_no = 0
puan = 0
cevaplar = []

def db_yolu():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "Veri_1.db")

def veritabanina_kaydet(isim, cevap_metni, sonuc, toplam_puan):
    conn = sqlite3.connect(db_yolu(), timeout=10)
    try:
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO Veri1 ("İsim", "Soyisim", "Mail", "Sifre") VALUES (?, ?, ?, ?)',
            (isim, cevap_metni, sonuc, str(toplam_puan)),
        )
        conn.commit()
    finally:
        conn.close()

def soruyu_goster():
    global secim
    secim.set(-1)
    soru = SORULAR[soru_no]
    soru_label.config(text=soru["soru"])
    ilerleme_label.config(text=f"Soru {soru_no + 1} / {len(SORULAR)}")
    bar_arka.place(x=0, y=0, relheight=1, relwidth=(soru_no + 1) / len(SORULAR))
    for i, rb in enumerate(secenek_butonlari):
        rb.config(text=f"  {chr(65 + i)})  {soru['secenekler'][i]}", value=i)

def cevabi_kontrol_et():
    global soru_no, puan, secim

    if soru_no >= len(SORULAR):
        return

    if secim.get() == -1:
        messagebox.showwarning("Uyarı", "Lütfen bir seçenek işaretleyin.")
        return

    secilen = secim.get()
    dogru = SORULAR[soru_no]["dogru"]
    harf = chr(65 + secilen)
    cevaplar.append(harf)

    if secilen == dogru:
        puan += 1

    soru_no += 1

    if soru_no < len(SORULAR):
        soruyu_goster()
        return

    cevapla_buton.config(state=DISABLED)
    cevap_metni = ",".join(cevaplar)
    sonuc = f"{puan}/{len(SORULAR)} doğru"
    try:
        veritabanina_kaydet(kullanici_adi, cevap_metni, sonuc, puan)
    except sqlite3.Error as hata:
        messagebox.showerror("Veritabanı", f"Sonuç kaydedilemedi:\n{hata}")
    sonuc_goster(kullanici_adi, puan, len(SORULAR), sonuc)

def ana_menuye_don():
    ekran_ac(pencere, "main.py")

def kayit_ekranina_gec():
    ekran_ac(pencere, "kayit.py")

if not kullanici_adi:
    gecici = Tk()
    gecici.withdraw()
    messagebox.showerror("UPSSS", "Önce isminizi girmek için Kayıt ekranına gidin.")
    ekran_ac(gecici, "kayit.py")
    sys.exit()

# ==================== FRONTEND ====================

BG = "#0b1220"
KART = "#151f32"
GIRIS = "#1e2a42"
KENAR = "#2d3f5f"
MOR = "#7c3aed"
MOR_K = "#6d28d9"
YESIL = "#10b981"
YESIL_K = "#059669"
KIRMIZI = "#f43f5e"
KIRMIZI_K = "#e11d48"
GRİ = "#475569"
GRİ_K = "#334155"
YAZI = "#f1f5f9"
SOLUK = "#94a3b8"
VURGU = "#06b6d4"
ALTIN = "#fbbf24"

F_BASLIK = ("Segoe UI", 20, "bold")
F_SORU = ("Segoe UI", 13, "bold")
F_ALT = ("Segoe UI", 11)
F_SECENEK = ("Segoe UI", 10)
F_BUTON = ("Segoe UI", 10, "bold")
F_KUCUK = ("Segoe UI", 9, "bold")
F_PUAN = ("Segoe UI", 28, "bold")


def btn(parent, yazi, komut, renk, hover, w=14):
    return Button(
        parent, text=yazi, command=komut,
        bg=renk, fg=YAZI, activebackground=hover, activeforeground=YAZI,
        font=F_BUTON, width=w, relief=FLAT, bd=0, padx=14, pady=9, cursor="hand2",
    )


def sonuc_goster(isim, puan_deger, toplam, sonuc):
    popup = Toplevel(pencere)
    popup.title("Quiz Tamamlandı")
    popup.configure(bg=BG)
    popup.geometry("400x380")
    popup.resizable(False, False)
    popup.transient(pencere)
    popup.grab_set()

    k = Frame(popup, bg=KART, highlightbackground=KENAR, highlightthickness=1)
    k.pack(fill=BOTH, expand=True, padx=24, pady=24)

    Frame(k, bg=ALTIN, height=4).pack(fill=X)
    Label(k, text="Tebrikler!", bg=KART, fg=ALTIN, font=F_BASLIK).pack(pady=(24, 4))
    Label(k, text="Quiz tamamlandı", bg=KART, fg=SOLUK, font=F_ALT).pack(pady=(0, 16))

    Label(k, text=f"{puan_deger}/{toplam}", bg=KART, fg=YESIL, font=F_PUAN).pack()
    Label(k, text="PUAN", bg=KART, fg=SOLUK, font=F_KUCUK).pack(pady=(0, 16))

    bilgi = Frame(k, bg=GIRIS, highlightbackground=KENAR, highlightthickness=1)
    bilgi.pack(fill=X, padx=28, pady=8)
    Label(bilgi, text=f"  İsim: {isim}", bg=GIRIS, fg=YAZI, font=F_SECENEK, anchor=W).pack(fill=X, pady=8, padx=8)
    Label(bilgi, text=f"  Sonuç: {sonuc}", bg=GIRIS, fg=VURGU, font=F_SECENEK, anchor=W).pack(fill=X, pady=(0, 8), padx=8)

    def kapat():
        popup.destroy()
        pencere.destroy()

    btn(k, "Tamam", kapat, YESIL, YESIL_K, 16).pack(pady=(16, 24))

    popup.update_idletasks()
    x = pencere.winfo_x() + (pencere.winfo_width() - popup.winfo_width()) // 2
    y = pencere.winfo_y() + (pencere.winfo_height() - popup.winfo_height()) // 2
    popup.geometry(f"+{x}+{y}")


pencere = Tk()
pencere.title("Quiz Ekranı")
pencere.geometry("540x760")
pencere.minsize(500, 700)
pencere.configure(bg=BG)
pencere.resizable(True, True)

secim = IntVar(pencere, value=-1)

dis = Frame(pencere, bg=BG)
dis.pack(fill=BOTH, expand=True, padx=16, pady=16)

kart = Frame(dis, bg=KART, highlightbackground=KENAR, highlightthickness=1)
kart.pack(fill=BOTH, expand=True)

# Butonlar alta sabitlensin
buton_bolum = Frame(kart, bg=KART)
buton_bolum.pack(side=BOTTOM, fill=X, padx=20, pady=12)

buton_satir = Frame(buton_bolum, bg=KART)
buton_satir.pack(fill=X, pady=(0, 6))
cevapla_buton = btn(buton_satir, "Cevapla", cevabi_kontrol_et, YESIL, YESIL_K, 12)
cevapla_buton.pack(side=LEFT, expand=True, fill=X, padx=(0, 4))
btn(buton_satir, "Çıkış", pencere.destroy, KIRMIZI, KIRMIZI_K, 12).pack(side=LEFT, expand=True, fill=X, padx=(4, 0))

alt = Frame(buton_bolum, bg=KART)
alt.pack(fill=X)
btn(alt, "Ana Menüye Dön", ana_menuye_don, GRİ, GRİ_K, 14).pack(side=LEFT, expand=True, fill=X, padx=(0, 4))
btn(alt, "Kayıt Ol'a Git", kayit_ekranina_gec, MOR, MOR_K, 14).pack(side=LEFT, expand=True, fill=X, padx=(4, 0))

# Üst içerik
Frame(kart, bg=MOR, height=4).pack(side=TOP, fill=X)

icerik = Frame(kart, bg=KART)
icerik.pack(side=TOP, fill=BOTH, expand=True, padx=20, pady=12)

Label(icerik, text="QUIZ", bg=KART, fg=VURGU, font=F_KUCUK).pack(anchor=W)
Label(icerik, text="Bilgi Yarışması", bg=KART, fg=YAZI, font=F_BASLIK).pack(anchor=W, pady=(2, 6))

kullanici_kutusu = Frame(icerik, bg=GIRIS, highlightbackground=KENAR, highlightthickness=1)
kullanici_kutusu.pack(fill=X, pady=(0, 8))
Label(kullanici_kutusu, text="Kullanıcı", bg=GIRIS, fg=SOLUK, font=F_KUCUK).pack(anchor=W, padx=10, pady=(6, 0))
text = Entry(kullanici_kutusu, font=F_ALT, bg=GIRIS, fg=YAZI, relief=FLAT, bd=0, readonlybackground=GIRIS, state="readonly")
text.pack(fill=X, padx=10, pady=(2, 6))
text.insert(0, kullanici_adi)

ilerleme_label = Label(icerik, text="Soru 1 / 3", bg=KART, fg=ALTIN, font=F_KUCUK)
ilerleme_label.pack(anchor=W, pady=(0, 3))

bar_cerceve = Frame(icerik, bg=GIRIS, height=5)
bar_cerceve.pack(fill=X, pady=(0, 8))
bar_arka = Frame(bar_cerceve, bg=MOR, height=5)
bar_arka.place(x=0, y=0, relheight=1, relwidth=0.33)

soru_label = Label(icerik, text="", bg=KART, fg=YAZI, font=F_SORU, wraplength=460, justify=LEFT)
soru_label.pack(anchor=W, pady=(0, 6))

secenek_frame = Frame(icerik, bg=KART)
secenek_frame.pack(fill=BOTH, expand=True)

secenek_butonlari = []
for i in range(4):
    satir = Frame(secenek_frame, bg=GIRIS, highlightbackground=KENAR, highlightthickness=1)
    satir.pack(fill=X, pady=2)
    rb = Radiobutton(
        satir, text="", variable=secim, value=i,
        bg=GIRIS, fg=YAZI, selectcolor=KART,
        activebackground=GIRIS, activeforeground=YAZI,
        font=F_SECENEK, anchor=W, indicatoron=True, padx=8, pady=5,
    )
    rb.pack(fill=X)
    secenek_butonlari.append(rb)

soruyu_goster()
pencere.mainloop()
