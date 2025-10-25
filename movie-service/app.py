from flask import Flask, jsonify, request, g
import sqlite3

app = Flask(__name__)
DATABASE = 'movies.db'

# --- Veritabanı Bağlantı Yönetimi ---

def get_db():
    # 'g' objesi, Flask'ta her bir istek (request) için özel bir depolama alanıdır.
    # Bağlantıyı 'g' içinde saklarız, böylece aynı istek içinde tekrar tekrar bağlanmayız.
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        # Sonuçları sözlük (dictionary) formatında almak için row_factory kullan
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    # Her istek bittiğinde veritabanı bağlantısını güvenle kapat
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

# --- API Endpoint'leri (URL'ler) ---

@app.route("/")
def home():
    return "Movie Service (Film Servisi) çalışıyor. (Veritabanı aktif)"

@app.route("/movies", methods=['GET'])
def get_all_movies():
    # GÜNCELLENDİ: Veritabanından oku
    db = get_db()
    cursor = db.execute('SELECT * FROM movies')
    movies_list = cursor.fetchall()

    # sqlite3.Row objesini JSON'a çevir
    return jsonify([dict(movie) for movie in movies_list])

@app.route("/movies/<int:movie_id>", methods=['GET'])
def get_movie(movie_id):
    # GÜNCELLENDİ: Veritabanından oku
    db = get_db()
    cursor = db.execute('SELECT * FROM movies WHERE id = ?', (movie_id,))
    movie = cursor.fetchone()

    if movie:
        return jsonify(dict(movie))
    else:
        return jsonify({"error": "Film bulunamadı"}), 404

@app.route("/movies", methods=['POST'])
def add_movie():
    # YENİ EKLENDİ: Yeni film ekle

    # Gelen JSON verisini al
    data = request.get_json()
    if not data or not data.get('title') or not data.get('director'):
        return jsonify({"error": "Eksik bilgi: 'title' ve 'director' gereklidir"}), 400

    title = data.get('title')
    director = data.get('director')

    db = get_db()
    cursor = db.execute('INSERT INTO movies (title, director) VALUES (?, ?)', (title, director))
    db.commit() # Değişikliği kaydet

    # Eklenen kaydın ID'sini al
    new_movie_id = cursor.lastrowid

    # Eklenen kaydı getir ve kullanıcıya döndür
    cursor = db.execute('SELECT * FROM movies WHERE id = ?', (new_movie_id,))
    new_movie = cursor.fetchone()

    # 201 "Created" (Oluşturuldu) HTTP koduyla döndür
    return jsonify(dict(new_movie)), 201


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)