import sqlite3

connection = sqlite3.connect('reviews.db')
cursor = connection.cursor()

# 'reviews' tablosunu oluştur
cursor.execute('''
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER NOT NULL,
    rating INTEGER NOT NULL,
    text TEXT
)
''')

# Örnek verileri ekle (movie_id'ler movie-service'teki ID'lerle eşleşmeli)
cursor.execute("INSERT INTO reviews (movie_id, rating, text) VALUES (?, ?, ?)", (1, 5, "Harika bir film, ruya gibi!"))
cursor.execute("INSERT INTO reviews (movie_id, rating, text) VALUES (?, ?, ?)", (2, 4, "Felsefesi derin."))

connection.commit()
connection.close()

print("Review veritabani basariyla olusturuldu ve ornek veriler eklendi.")