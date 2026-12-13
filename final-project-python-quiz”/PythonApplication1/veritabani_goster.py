import sqlite3
import os

db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Veri_1.db")
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute('SELECT Id, "İsim", "Soyisim", "Mail", "Sifre" FROM Veri1 ORDER BY Id DESC LIMIT 10')
rows = cur.fetchall()
print("Son quiz kayitlari:\n")
print(f"{'Id':<4} {'Isim':<15} {'Cevaplar':<12} {'Sonuc':<12} {'Puan'}")
print("-" * 55)
for row in rows:
    print(f"{row[0]:<4} {row[1]:<15} {row[2]:<12} {row[3]:<12} {row[4]}")
conn.close()
