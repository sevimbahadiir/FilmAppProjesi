import sqlite3

# Veritabanı bağlantısını aç
connection = sqlite3.connect('movies.db')

# Veritabanı üzerinde işlem yapmak için bir 'cursor' (imleç) oluştur
cursor = connection.cursor()

# 'movies' adında bir tablo oluştur
cursor.execute('''
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    director TEXT NOT NULL
)
''')

# Örnek verileri ekle
cursor.execute("INSERT INTO movies (title, director) VALUES (?, ?)", ("Inception", "Christopher Nolan"))
cursor.execute("INSERT INTO movies (title, director) VALUES (?, ?)", ("The Matrix", "Wachowskis"))

# Değişiklikleri kaydet (commit)
connection.commit()

# Bağlantıyı kapat
connection.close()

print("Movie veritabanı başarıyla oluşturuldu ve örnek veriler eklendi.")