# 🎓 GBB Software Final Projects

Gaziantep Büyükşehir Belediyesi yazılım kurslarında, her kursun sonunda geliştirdiğim **bitirme projeleri**.
Her kurs, o dilde/alanda **çalışan, ekranı olan, somut bir uygulama** ile tamamlandı.

| Kurs | Proje | Somut çıktı | Veri katmanı | Teknolojiler |
|---|---|---|---|---|
| **Python** | ❓ [SQLite Bağlantılı Quiz](./final-project-python-quiz%E2%80%9D/PythonApplication1) | 3 ekranlı masaüstü quiz: kayıt → soru-cevap → puan | **SQLite** (`Veri_1.db`, `Veri1` tablosu) – parametreli `INSERT` / `SELECT` | Python 3, Tkinter, `sqlite3`, `subprocess`, `pathlib` |
| **C#** | 🏥 [Klinik Operasyon Sistemi](./final-project-c%23-clinic-management) | Rol bazlı girişli acil servis akışı: Triyaj → Doktor → Danışma | Bellek içi ortak liste (`static List<string[]>`) – formlar arası veri paylaşımı | C#, .NET 8, Windows Forms, DataGridView |
| **Görüntü İşleme** | 👁 [OpenCV Görsel İşleme Uygulaması](./final-project-opencv) | Kamera veya dosyadan görüntü alıp canlı filtre + yüz/nesne tespiti, sonucu kaydetme | Görüntü dosyaları (`imread` / `imwrite`), canlı kamera akışı | Python, OpenCV 4.14, NumPy, Haar Cascade, Tkinter (dosya penceresi) |

---

## ❓ 1) Python – SQLite Veritabanı Bağlantılı Quiz Uygulaması

**Ne yapıyor?** Kullanıcı ismini girer, 3 çoktan seçmeli soruyu cevaplar, puanı hesaplanır ve sonuç **SQLite veritabanına kaydedilir**.

**Akış**
```
main.py (Ana Menü) ──► kayit.py (Kayıt Ekranı) ──► Gui.py (Quiz) ──► SQLite'a kayıt ──► Sonuç ekranı
```

**Veritabanı bağlantısı (projenin kalbi)**
- Bağlantı: `sqlite3.connect(db_yolu(), timeout=10)` – dosya yolu `os.path` ile projenin kendi klasöründen üretilir, nereden çalıştırılırsa çalıştırılsın doğru dosyayı bulur.
- Yazma: parametreli sorgu ile **SQL Injection'a karşı güvenli** kayıt
  ```python
  cur.execute('INSERT INTO Veri1 ("İsim","Soyisim","Mail","Sifre") VALUES (?, ?, ?, ?)',
              (isim, cevap_metni, sonuc, str(toplam_puan)))
  conn.commit()
  ```
- Okuma: `veritabani_goster.py` son 10 quiz kaydını `SELECT ... ORDER BY Id DESC LIMIT 10` ile terminalde tablo olarak listeler.
- Hata yönetimi: `try/finally` ile bağlantı her durumda kapatılır, `sqlite3.Error` yakalanıp kullanıcıya mesaj kutusu ile gösterilir.

**Öne çıkan teknik noktalar**
- Ekranlar arası geçiş `gecis.py` içindeki ortak `ekran_ac()` fonksiyonu ile yapılır (`subprocess.Popen` + `pencere.destroy()`), kullanıcı adı ekranlar arasında **komut satırı argümanı** (`sys.argv`) olarak taşınır.
- Sorular veri yapısı (liste + sözlük) olarak tutulur; soru eklemek kod değiştirmeden listeye ekleme yapmak kadar kolay.
- Modern, koyu temalı Tkinter arayüzü; ilerleme çubuğu ve boş seçim uyarısı.

**Çalıştırma**
```bash
cd "final-project-python-quiz”/PythonApplication1"
python main.py          # uygulama
python veritabani_goster.py   # kayıtları listele
```
> `Veri_1.db` `.gitignore` ile repoya eklenmedi. İlk çalıştırmadan önce tabloyu oluşturun:
> ```sql
> CREATE TABLE Veri1 (Id INTEGER PRIMARY KEY AUTOINCREMENT, "İsim" TEXT, "Soyisim" TEXT, "Mail" TEXT, "Sifre" TEXT);
> ```

---

## 🏥 2) C# – Klinik Operasyon (Acil Servis) Yönetimi

**Ne yapıyor?** Bir acil servisteki hasta akışını üç rol üzerinden simüle eder.

| Rol | Ekran | Yaptığı iş |
|---|---|---|
| **Triyaj** | `Form4` | Hastanın T.C., tansiyon, ateş bilgisini ve triyaj notunu sisteme kaydeder |
| **Doktor** | `Form3` | Triyajdan gelen hastaları `DataGridView` tablosunda ve triyaj notunu görür |
| **Danışma** | `DANISMA` | T.C. girer; hasta triyajda kayıtlıysa **ONAYLANDI** olarak sıraya alır, değilse hata verir |

**Öne çıkan teknik noktalar**
- **Rol bazlı giriş ekranı** (`Form1`): kullanıcı adına göre ilgili forma yönlendirme.
- **Formlar arası veri paylaşımı:** `static List<string[]> hastaListesi` ile triyajda girilen kayıt doktor ve danışma ekranında anında kullanılır.
- **Doğrulama:** boş T.C. engellenir, danışmada kayıt olmayan hasta reddedilir (`MessageBox` ile).
- Kapanan formun arka planda süreç bırakmaması için `FormClosed → Application.Exit()`.
- .NET 8 (`net8.0-windows`), Nullable ve ImplicitUsings açık modern proje yapısı.

**Çalıştırma:** `Klinik_Operasyon.slnx` dosyasını Visual Studio 2022 ile açıp **F5**.
Demo kullanıcılar: `triyaj`, `doktor`, `danisma` (şifre: `1234`).

> **Not / sonraki adım:** Veriler şu an uygulama açıkken bellekte tutuluyor. Bir sonraki adım bu listeyi **SQL Server / SQLite tablosuna (ADO.NET)** taşıyarak kayıtları kalıcı yapmak ve şifreleri koddan çıkarmak.

---

## 👁 3) Görüntü İşleme – OpenCV Uygulaması

**Ne yapıyor?** Kameradan canlı görüntü veya bilgisayardan resim alır; seçilen filtreyi uygular, yüzleri/nesneleri kutu içine alır ve sonucu dosyaya kaydeder.

**Özellikler**
| Mod | Kullanılan OpenCV tekniği |
|---|---|
| ORIGINAL | Ham görüntü |
| GRI | `cvtColor` – BGR → Gri |
| BULANIK | `GaussianBlur` |
| NESNE | **Haar Cascade yüz tespiti** (`haarcascade_frontalface_default`); yüz yoksa `threshold` + `findContours` + `contourArea` ile nesne tespiti |
| THRESHOLD | İkili eşikleme (`THRESH_BINARY`) |

- **Canlı kamera:** `VideoCapture` ile aç/kapat (`KameraYoneticisi` sınıfı).
- **OpenCV ile çizilmiş arayüz:** butonlar `rectangle` + `putText` ile çizilir, tıklamalar `setMouseCallback` ile yakalanır.
- **Klavye kısayolları:** `F` dosyadan resim aç, `S` işlenmiş görüntüyü kaydet (`imwrite`), `ESC` çıkış.
- Nesne yönelimli yapı: `GorselIslemci` (filtreler) ve `KameraYoneticisi` (kamera) sınıfları.

**Çalıştırma**
```bash
cd final-project-opencv
pip install opencv-python numpy
python OPENCV_PROJE.py
```

---

## 💡 Bu kurslarla kazandıklarım
- Üç farklı teknolojiyle **uçtan uca masaüstü uygulama** geliştirme: arayüz + iş mantığı + veri.
- **Veritabanı bağlantısı:** SQLite bağlantısı açma/kapama, parametreli `INSERT` ve `SELECT`, hata yönetimi.
- **Formlar/ekranlar arası veri taşıma:** C#'ta statik paylaşılan liste, Python'da süreç argümanları.
- **Görüntü işleme temelleri:** renk uzayı dönüşümü, filtreleme, eşikleme, kontur analizi, Haar Cascade ile yüz tespiti, canlı kamera.
- Rol bazlı kullanıcı akışı ve girdi doğrulama.

## 🛠 Teknoloji Özeti
`Python` · `Tkinter` · `SQLite / sqlite3` · `C#` · `.NET 8` · `Windows Forms` · `OpenCV` · `NumPy` · `Haar Cascade` · `Visual Studio`
