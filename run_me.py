from pathlib import Path
import subprocess

if __name__ == "__main__":
    proje = Path(__file__).resolve().parent
    python = proje / ".venv" / "Scripts" / "python.exe"
    uygulama = proje / "OPENCV_PROJE.py"

    if not uygulama.is_file():
        raise SystemExit("run_me.py dosyasını OPENCV_PROJE.py ile aynı klasöre kaydet.")

    if not python.is_file():
        raise SystemExit("Bu klasörde projenin .venv ortamı bulunamadı.")

    sonuc = subprocess.run([str(python), str(uygulama)], cwd=proje)
    raise SystemExit(sonuc.returncode)
