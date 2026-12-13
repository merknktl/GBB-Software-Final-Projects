from tkinter import *
from tkinter import simpledialog
from gecis import ekran_ac

def kayit_ekranina_git():
    ekran_ac(menu_pencere, "kayit.py")

def giris_ekranina_git():
    ad = simpledialog.askstring("Giriş Yap", "İsminizi girin", parent=menu_pencere)
    if ad and ad.strip():
        ekran_ac(menu_pencere, "Gui.py", ad.strip())

# ==================== FRONTEND ====================

BG = "#0b1220"
KART = "#151f32"
KENAR = "#2d3f5f"
MOR = "#7c3aed"
MOR_K = "#6d28d9"
YESIL = "#10b981"
YESIL_K = "#059669"
YAZI = "#f1f5f9"
SOLUK = "#94a3b8"
VURGU = "#06b6d4"

F_BASLIK = ("Segoe UI", 24, "bold")
F_ALT = ("Segoe UI", 11)
F_BUTON = ("Segoe UI", 11, "bold")
F_KUCUK = ("Segoe UI", 9)

def btn(parent, yazi, komut, renk, hover, w=20):
    return Button(
        parent, text=yazi, command=komut,
        bg=renk, fg=YAZI, activebackground=hover, activeforeground=YAZI,
        font=F_BUTON, width=w, relief=FLAT, bd=0, padx=16, pady=10, cursor="hand2",
    )

menu_pencere = Tk()
menu_pencere.title("Ana Menü")
menu_pencere.geometry("460x440")
menu_pencere.configure(bg=BG)
menu_pencere.resizable(False, False)

ana = Frame(menu_pencere, bg=BG)
ana.pack(fill=BOTH, expand=True, padx=32, pady=32)

kart = Frame(ana, bg=KART, highlightbackground=KENAR, highlightthickness=1)
kart.pack(fill=BOTH, expand=True)

ust = Frame(kart, bg=MOR, height=6)
ust.pack(fill=X)

icerik = Frame(kart, bg=KART)
icerik.pack(fill=BOTH, expand=True, padx=36, pady=36)

Label(icerik, text="QUIZ", bg=KART, fg=VURGU, font=("Segoe UI", 12, "bold")).pack()
Label(icerik, text="Quiz Uygulaması", bg=KART, fg=YAZI, font=F_BASLIK).pack(pady=(6, 4))
Label(icerik, text="SQLite Veritabanı Bağlantılı\n3 Soruluk Bilgi Yarışması", bg=KART, fg=SOLUK, font=F_ALT, justify=CENTER).pack(pady=(0, 28))

btn(icerik, "Kayıt Ol", kayit_ekranina_git, MOR, MOR_K, 22).pack(pady=6)
btn(icerik, "Giriş Yap", giris_ekranina_git, YESIL, YESIL_K, 22).pack(pady=6)

Frame(icerik, bg=KENAR, height=1).pack(fill=X, pady=20)
Label(icerik, text="Kayıt Ol → İsim gir, quiz başlat", bg=KART, fg=SOLUK, font=F_KUCUK).pack()
Label(icerik, text="Giriş Yap → Quiz ekranına git", bg=KART, fg=SOLUK, font=F_KUCUK).pack(pady=(2, 0))

menu_pencere.mainloop()
