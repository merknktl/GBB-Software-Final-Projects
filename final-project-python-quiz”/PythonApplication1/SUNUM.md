cd PythonApplication1
python main.py




# SQLite Veritabanı Bağlantılı Quiz Uygulaması
### Öğrenci Sunumu

---

## SLAYT 1 — Projenin Adı

# SQLite Veritabanı Bağlantılı Quiz Uygulaması

**Kullanılan Teknolojiler:**
- Python
- Tkinter (Arayüz / Form)
- SQLite (`Veri_1.db`)

**Proje Dosyaları:**

| Dosya | Görevi |
|-------|--------|
| `main.py` | Ana menü ekranı |
| `kayit.py` | İsim giriş ekranı |
| `Gui.py` | Quiz ekranı + veritabanı kaydı |
| `Veri_1.db` | SQLite veritabanı dosyası |

> **Not:** Bu proje Python ile yazılmıştır. C# projelerindeki `Form2.Show()` veya `SQLiteConnection` yerine Python'da `subprocess.Popen()` ve `sqlite3.connect()` kullanılmaktadır.

---

## SLAYT 2 — Projenin Amacı

Bu uygulama şunları yapar:

1. Kullanıcıdan **isim** alır
2. Kullanıcıya **3 soru** sorar (her sorunun seçenekleri vardır)
3. Verilen cevapları **kontrol eder**
4. Doğru cevaplara göre **puan hesaplar**
5. Sonucu **SQLite veritabanına** kaydeder
6. Kullanıcıya **isim ve puanını** ekranda gösterir

**Veritabanı tablosu:** `Veri1` (hocanın verdiği tablo yapısı korunmuştur)

| Tablo Alanı | Quiz'de Kullanımı |
|-------------|------------------|
| İsim | Kullanıcı adı |
| Soyisim | Verilen cevaplar (örn: `A,B,C`) |
| Mail | Sonuç metni (örn: `2/3 doğru`) |
| Sifre | Puan (örn: `2`) |

---

## SLAYT 3 — Uygulamanın Çalışma Mantığı

```
Ana Menü (main.py)
       ↓  [Kayıt Ol]
İsim Girişi (kayit.py)
       ↓  [Quiz Başlat]
Quiz Ekranı (Gui.py)
       ↓
  1. Soru → Cevapla
  2. Soru → Cevapla
  3. Soru → Cevapla
       ↓
  Puan Hesaplama
       ↓
  SQLite'a Kayıt (Veri_1.db)
       ↓
  Sonuç Ekranı (messagebox)
```

**Kullanıcı adım adım:**
1. `main.py` çalıştırılır → Ana menü açılır
2. "Kayıt Ol" butonuna basılır → `kayit.py` açılır
3. İsim yazılır, "Quiz Başlat" basılır → `Gui.py` açılır
4. 3 soru cevaplanır
5. Puan hesaplanır, veritabanına kaydedilir, sonuç gösterilir

---

## SLAYT 4 — Proje Ekranları (Formlar)

Projede **3 ayrı Tkinter penceresi (form)** bulunur:

| Ekran | Dosya | Açıklama |
|-------|-------|----------|
| Ana Menü | `main.py` | Kayıt Ol / Giriş Yap butonları |
| Kayıt Ekranı | `kayit.py` | İsim girişi + Quiz Başlat butonu |
| Quiz Ekranı | `Gui.py` | Sorular, seçenekler, puanlama |

Her ekran ayrı bir Python dosyasıdır. Ekranlar arası geçiş `subprocess.Popen()` ile yapılır.

---

# ⭐ SLAYT 5 — SAYFA / FORM GEÇİŞİ (ÖNEMLİ)

> Bu projede C# tarzı `Form2.Show()` kullanılmaz.  
> Bunun yerine: **mevcut pencere kapatılır** + **yeni Python dosyası çalıştırılır**.

---

### Geçiş 1: Ana Menü → Kayıt Ekranı

**Dosya:** `main.py`  
**Metot:** `kayit_ekranina_git()`

```python
def kayit_ekranina_git():
    menu_pencere.destroy()                              # Mevcut pencereyi kapat
    subprocess.Popen([sys.executable, "kayit.py"])      # Kayıt ekranını aç
```

**Bu kod ne yapıyor?**
- `destroy()` → Ana menü penceresini kapatır (C# `this.Hide()` / form kapatma benzeri)
- `subprocess.Popen()` → `kayit.py` dosyasını yeni bir süreç olarak çalıştırır ve kayıt ekranını açar

---

### Geçiş 2: Kayıt Ekranı → Quiz Ekranı (İsim ile)

**Dosya:** `kayit.py`  
**Metot:** `kayitol()`

```python
def kayitol():
    ad = text.get().strip()
    if len(ad) != 0:
        cerceve.destroy()                                 # Kayıt penceresini kapat
        subprocess.Popen([sys.executable, "Gui.py", ad])  # Quiz ekranını isimle aç
    else:
        messagebox.showerror("UPSSS", "Lütfen isminizi girin.")
```

**Bu kod ne yapıyor?**
- Kullanıcının girdiği ismi `text` kutusundan alır
- Kayıt penceresini kapatır
- `Gui.py` dosyasını çalıştırırken ismi parametre olarak gönderir (`ad`)
- Quiz ekranı açıldığında isim `sys.argv[1]` ile okunur

---

### Geçiş 3: Quiz Ekranı → Ana Menü

**Dosya:** `Gui.py`  
**Metot:** `ana_menuye_don()`

```python
def ana_menuye_don():
    pencere.destroy()
    subprocess.Popen([sys.executable, "main.py"])
```

**Bu kod ne yapıyor?**
- Quiz penceresini kapatır
- Ana menüyü tekrar açar

---

## SLAYT 6 — Sayfa Geçişi: Adım Adım Akış

**Kullanıcı quiz ekranına nasıl geçer?**

| Adım | Ne Olur? | Kod Nerede? |
|------|----------|-------------|
| 1 | Kullanıcı ana menüde "Kayıt Ol"a basar | `main.py` → `kayit_ekranina_git()` |
| 2 | Ana menü kapanır, kayıt ekranı açılır | `menu_pencere.destroy()` + `Popen("kayit.py")` |
| 3 | Kullanıcı ismini yazar | `kayit.py` → `text.get()` |
| 4 | "Quiz Başlat"a basar | `kayit.py` → `kayitol()` |
| 5 | Kayıt ekranı kapanır, quiz açılır | `cerceve.destroy()` + `Popen("Gui.py", ad)` |
| 6 | Quiz ekranı ismi alır | `Gui.py` → `kullanici_adi = sys.argv[1]` |

**İsim quiz ekranına nasıl aktarılır?**

**Dosya:** `Gui.py` — satır 26

```python
kullanici_adi = sys.argv[1] if len(sys.argv) > 1 else ""
```

**Bu kod ne yapıyor?**
- `kayit.py`'den gönderilen ismi komut satırı parametresi olarak alır
- İsim yoksa boş string döner ve kullanıcı kayıt ekranına yönlendirilir

---

# ⭐ SLAYT 7 — SQLITE VERİTABANI BAĞLANTISI (ÖNEMLİ)

> **Projede C# tarzı `SQLiteConnection` bulunmamaktadır.**  
> Python'un yerleşik `sqlite3` kütüphanesi kullanılmaktadır.

**Bağlantı kodu tamamen `Gui.py` dosyasındadır.**  
Ayrı bir bağlantı sınıfı veya dosyası yoktur.

---

### Veritabanı Dosya Yolu (Connection String benzeri)

**Dosya:** `Gui.py`  
**Metot:** `db_yolu()`

```python
def db_yolu():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "Veri_1.db")
```

**Bu kod ne yapıyor?**
- Projenin bulunduğu klasördeki `Veri_1.db` dosyasının tam yolunu oluşturur
- C# projelerindeki *connection string* görevini görür
- Örnek yol: `...\PythonApplication1\Veri_1.db`

---

### Bağlantı Açma ve Kapatma

**Dosya:** `Gui.py`  
**Metot:** `veritabanina_kaydet()`

```python
def veritabanina_kaydet(isim, cevap_metni, sonuc, toplam_puan):
    conn = sqlite3.connect(db_yolu())    # ← BAĞLANTI AÇ (Open() benzeri)
    cur = conn.cursor()                  # ← Sorgu çalıştırıcı oluştur
    cur.execute(
        'INSERT INTO Veri1 ("İsim", "Soyisim", "Mail", "Sifre") VALUES (?, ?, ?, ?)',
        (isim, cevap_metni, sonuc, str(toplam_puan)),
    )
    conn.commit()                        # ← Değişiklikleri kaydet
    conn.close()                         # ← BAĞLANTI KAPAT (Close() benzeri)
```

| Python Kodu | C# Karşılığı | Açıklama |
|-------------|--------------|----------|
| `sqlite3.connect(...)` | `SQLiteConnection` + `Open()` | Veritabanına bağlanır |
| `conn.cursor()` | `SQLiteCommand` hazırlığı | SQL sorgusu çalıştırmak için |
| `conn.commit()` | `ExecuteNonQuery()` sonrası kayıt | Veriyi kalıcı yapar |
| `conn.close()` | `Close()` | Bağlantıyı kapatır |

**Bağlantı nerede açılır?** → `veritabanina_kaydet()` metodunun içinde (`sqlite3.connect`)  
**Bağlantı nerede kapatılır?** → Aynı metodun sonunda (`conn.close()`)

---

## SLAYT 8 — VERİ KAYDETME (INSERT)

**Dosya:** `Gui.py`  
**Metot:** `veritabanina_kaydet()` — INSERT kısmı

```python
cur.execute(
    'INSERT INTO Veri1 ("İsim", "Soyisim", "Mail", "Sifre") VALUES (?, ?, ?, ?)',
    (isim, cevap_metni, sonuc, str(toplam_puan)),
)
```

**Bu kod ne yapıyor?**
- `Veri1` tablosuna yeni bir satır ekler
- `?` işaretleri **parametre** yer tutucusudur (SQL injection'a karşı güvenli)
- Gönderilen değerler sırasıyla tablo alanlarına yazılır

**Kayıt örneği:**

| Alan | Değer | Açıklama |
|------|-------|----------|
| İsim | `Ahmet` | Kullanıcı adı |
| Soyisim | `A,B,C` | Verilen cevaplar |
| Mail | `2/3 doğru` | Sonuç metni |
| Sifre | `2` | Toplam puan |

**INSERT ne zaman çalışır?**

**Dosya:** `Gui.py` — `cevabi_kontrol_et()` metodu, 3. soru bittikten sonra:

```python
veritabanina_kaydet(kullanici_adi, cevap_metni, sonuc, puan)
```

---

## SLAYT 9 — QUIZ PUANLAMA

**Dosya:** `Gui.py`  
**Metot:** `cevabi_kontrol_et()`

```python
secilen = secim.get()                  # Kullanıcının seçtiği şık (0, 1, 2 veya 3)
dogru = SORULAR[soru_no]["dogru"]      # Doğru cevabın indeksi

if secilen == dogru:
    puan += 1                          # Doğruysa puana 1 ekle
```

**Bu kod ne yapıyor?**
- Kullanıcının işaretlediği seçeneği alır
- Sorunun doğru cevabıyla karşılaştırır
- Eşleşirse `puan` değişkenine 1 ekler
- 3 sorunun sonunda toplam puan 0 ile 3 arasında olur

**Sorular nerede tanımlı?**

**Dosya:** `Gui.py` — `SORULAR` listesi (satır 8–24)

```python
{
    "soru": "Python hangi programlama yaklaşımını destekler?",
    "secenekler": ["Sadece nesne yönelimli", "Çok paradigmalı", ...],
    "dogru": 1,    # ← Doğru cevap: 2. seçenek (indeks 1)
}
```

---

## SLAYT 10 — SONUÇ EKRANI

**Dosya:** `Gui.py`  
**Metot:** `cevabi_kontrol_et()` — quiz bitince

```python
messagebox.showinfo(
    "Quiz Tamamlandı",
    f"İsim: {kullanici_adi}\nPuanınız: {puan}/{len(SORULAR)}\nSonuç: {sonuc}",
)
pencere.destroy()
```

**Bu kod ne yapıyor?**
- Kullanıcıya bir bilgi penceresi (messagebox) gösterir
- İsim, puan ve sonuç metnini ekrana yazar
- Örnek görünüm:
  ```
  Quiz Tamamlandı
  İsim: Ahmet
  Puanınız: 2/3
  Sonuç: 2/3 doğru
  ```
- Sonuç gösterildikten sonra quiz penceresi kapanır

---

## SLAYT 11 — EN ÖNEMLİ 4 KOD

---

### A) Sayfa / Form Geçiş Kodu

**Dosya:** `kayit.py` | **Metot:** `kayitol()`

```python
cerceve.destroy()
subprocess.Popen([sys.executable, "Gui.py", ad])
```

→ Kayıt ekranını kapatır, quiz ekranını kullanıcı ismiyle açar.

---

### B) SQLite Bağlantı Kodu

**Dosya:** `Gui.py` | **Metot:** `veritabanina_kaydet()`

```python
conn = sqlite3.connect(db_yolu())
```

→ `Veri_1.db` dosyasına bağlantı açar.

---

### C) SQLite INSERT / Veri Kaydetme Kodu

**Dosya:** `Gui.py` | **Metot:** `veritabanina_kaydet()`

```python
cur.execute(
    'INSERT INTO Veri1 ("İsim", "Soyisim", "Mail", "Sifre") VALUES (?, ?, ?, ?)',
    (isim, cevap_metni, sonuc, str(toplam_puan)),
)
conn.commit()
```

→ Kullanıcı adı, cevaplar, sonuç ve puanı veritabanına kaydeder.

---

### D) Puan Hesaplama Kodu

**Dosya:** `Gui.py` | **Metot:** `cevabi_kontrol_et()`

```python
if secilen == dogru:
    puan += 1
```

→ Her doğru cevap için puana 1 ekler.

---

## SLAYT 12 — SONUÇ

**Proje ne yapıyor?**
- 3 ekranlı bir quiz uygulamasıdır
- Kullanıcıdan isim alır, 3 soru sorar, puan hesaplar
- Sonuçları SQLite veritabanına kalıcı olarak kaydeder

**SQLite kullanımının projeye katkısı:**
- Quiz sonuçları bilgisayarda **kalıcı** olarak saklanır
- Uygulama kapansa bile veriler `Veri_1.db` dosyasında durur
- DB Browser for SQLite ile kayıtlar görüntülenebilir
- Parametreli INSERT (`?`) ile güvenli veri kaydı yapılır

**Projede bulunmayan yapılar (bilgi amaçlı):**

| Aranan | Durum |
|--------|-------|
| `Form2.Show()` | Projede yok — Python/Tkinter kullanılıyor |
| `SQLiteConnection` | Projede yok — `sqlite3.connect()` kullanılıyor |
| Ayrı veritabanı sınıfı | Projede yok — bağlantı `Gui.py` içinde |

---

*Sunum hazırlayan: [Adınız Soyadınız]*  
*Tarih: 22.08.2026*
