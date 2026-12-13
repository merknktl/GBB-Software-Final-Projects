from pathlib import Path
import subprocess
import sys
from tkinter import messagebox


def ekran_ac(pencere, dosya, *argumanlar):
    hedef = Path(__file__).resolve().parent / dosya
    try:
        if not hedef.is_file():
            raise FileNotFoundError(f"Dosya bulunamadı: {hedef}")
        subprocess.Popen([sys.executable, str(hedef), *argumanlar])
    except OSError as hata:
        messagebox.showerror("Ekran açılamadı", str(hata), parent=pencere)
        return
    pencere.destroy()
