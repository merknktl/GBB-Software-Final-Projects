from tkinter import *
from tkinter import messagebox
from gecis import ekran_ac

def kayitol():
    ad = text.get().strip()
    if len(ad) != 0:
        ekran_ac(cerceve, "Gui.py", ad)
    else:
        messagebox.showerror("UPSSS", "Lütfen isminizi girin.")

def ana_menuye_don():
    ekran_ac(cerceve, "main.py")

def giris_ekranina_gec():
    ad = text.get().strip()
    if len(ad) == 0:
        messagebox.showerror("UPSSS", "Quiz için önce isminizi girin.")
        return
    ekran_ac(cerceve, "Gui.py", ad)

# ==================== FRONTEND ====================

BG = "#0b1220"
KART = "#151f32"
GIRIS = "#1e2a42"
KENAR = "#2d3f5f"
MOR = "#7c3aed"
MOR_K = "#6d28d9"
YESIL = "#10b981"
YESIL_K = "#059669"
GRİ = "#475569"
GRİ_K = "#334155"
YAZI = "#f1f5f9"
SOLUK = "#94a3b8"
VURGU = "#06b6d4"

F_BASLIK = ("Segoe UI", 22, "bold")
F_ALT = ("Segoe UI", 11)
F_ETIKET = ("Segoe UI", 10, "bold")
F_GIRIS = ("Segoe UI", 11)
F_BUTON = ("Segoe UI", 10, "bold")

def btn(parent, yazi, komut, renk, hover, w=16):
    return Button(
        parent, text=yazi, command=komut,
        bg=renk, fg=YAZI, activebackground=hover, activeforeground=YAZI,
        font=F_BUTON, width=w, relief=FLAT, bd=0, padx=14, pady=9, cursor="hand2",
    )

def alan(parent, etiket, gizle=None):
    satir = Frame(parent, bg=KART)
    satir.pack(fill=X, pady=5)
    Label(satir, text=etiket, bg=KART, fg=SOLUK, font=F_ETIKET, anchor=W).pack(fill=X)
    e = Entry(
        satir, font=F_GIRIS, bg=GIRIS, fg=YAZI, insertbackground=YAZI,
        relief=FLAT, bd=0, highlightbackground=KENAR, highlightthickness=1, highlightcolor=MOR,
    )
    if gizle:
        e.config(show=gizle)
    e.pack(fill=X, ipady=6, pady=(3, 0))
    return e

cerceve = Tk()
cerceve.title("Kayıt Ekranı")
cerceve.geometry("480x560")
cerceve.configure(bg=BG)
cerceve.resizable(False, False)

dis = Frame(cerceve, bg=BG)
dis.pack(fill=BOTH, expand=True, padx=20, pady=20)

kart = Frame(dis, bg=KART, highlightbackground=KENAR, highlightthickness=1)
kart.pack(fill=BOTH, expand=True)

# Butonlar alta sabitlensin (önce pack edilir)
buton_bolum = Frame(kart, bg=KART)
buton_bolum.pack(side=BOTTOM, fill=X, padx=24, pady=20)

btn(buton_bolum, "Quiz Başlat", kayitol, YESIL, YESIL_K, 22).pack(fill=X, pady=(0, 10))

Frame(buton_bolum, bg=KENAR, height=1).pack(fill=X, pady=(0, 10))

alt = Frame(buton_bolum, bg=KART)
alt.pack(fill=X)
btn(alt, "Ana Menüye Dön", ana_menuye_don, GRİ, GRİ_K, 14).pack(side=LEFT, expand=True, fill=X, padx=(0, 4))
btn(alt, "Giriş Yap'a Git", giris_ekranina_gec, MOR, MOR_K, 14).pack(side=LEFT, expand=True, fill=X, padx=(4, 0))

# Üst içerik
Frame(kart, bg=VURGU, height=4).pack(side=TOP, fill=X)

icerik = Frame(kart, bg=KART)
icerik.pack(side=TOP, fill=BOTH, expand=True, padx=28, pady=20)

Label(icerik, text="Kayıt Ol", bg=KART, fg=YAZI, font=F_BASLIK).pack(anchor=W)
Label(icerik, text="Quiz'e başlamak için bilgilerinizi girin", bg=KART, fg=SOLUK, font=F_ALT).pack(anchor=W, pady=(4, 14))

form = Frame(icerik, bg=KART)
form.pack(fill=X)

text = alan(form, "İsim")
text1 = alan(form, "Soyisim")
text2 = alan(form, "E-mail")
text3 = alan(form, "Password", "*")

cerceve.mainloop()
