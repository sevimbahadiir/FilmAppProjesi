from flask import Flask, jsonify, request, g
import sqlite3
import requests
import os

app = Flask(__name__)
DATABASE = 'reviews.db'

# Diğer servisin adresi (değişmedi)
MOVIE_SERVICE_URL = os.environ.get("MOVIE_SERVICE_URL", "http://127.0.0.1:5001")

# --- Veritabanı Bağlantı Yönetimi (movie-service'teki ile aynı) ---

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

# --- API Endpoint'leri ---

@app.route("/")
def home():
    return "Review Service (Yorum Servisi) çalışıyor. (Veritabanı aktif)"

@app.route("/reviews/movie/<int:movie_id>", methods=['GET'])
def get_reviews_for_movie(movie_id):
    # GÜNCELLENDİ: Veritabanından oku
    db = get_db()
    cursor = db.execute('SELECT * FROM reviews WHERE movie_id = ?', (movie_id,))
    reviews_list = cursor.fetchall()

    return jsonify([dict(review) for review in reviews_list])

@app.route("/reviews/<int:review_id>", methods=['GET'])
def get_review_detail(review_id):
    # GÜNCELLENDİ: Veritabanından oku
    db = get_db()
    cursor = db.execute('SELECT * FROM reviews WHERE id = ?', (review_id,))
    review = cursor.fetchone()

    if not review:
        return jsonify({"error": "Yorum bulunamadı"}), 404

    # Mikroservis iletişimi (değişmedi, hala çalışıyor)
    try:
        movie_id = review["movie_id"]
        response = requests.get(f"{MOVIE_SERVICE_URL}/movies/{movie_id}")

        movie_title = "Bilinmeyen Film (Servis Hatası)"
        if response.status_code == 200:
            movie_title = response.json().get("title")

        # Sonucu birleştir
        result = dict(review)
        result["movie_title"] = movie_title

        return jsonify(result)

    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Film servisine (Movie Service) baglanilamadi"}), 503

@app.route("/reviews", methods=['POST'])
def add_review():
    # YENİ EKLENDİ: Yeni yorum ekle
    data = request.get_json()
    if not data or not data.get('movie_id') or not data.get('rating'):
        return jsonify({"error": "Eksik bilgi: 'movie_id' ve 'rating' gereklidir"}), 400

    movie_id = data.get('movie_id')
    rating = data.get('rating')
    text = data.get('text', '') # text opsiyonel olabilir

    # --- MİKROSERVİS İYİLEŞTİRMESİ ---
    # Yorum eklemeden önce, böyle bir film gerçekten var mı? Movie-service'e soralım.
    try:
        response = requests.get(f"{MOVIE_SERVICE_URL}/movies/{movie_id}")
        if response.status_code != 200:
            return jsonify({"error": f"Gecersiz film ID: {movie_id}. Film bulunamadi."}), 400
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Film servisine (Movie Service) baglanilamadi"}), 503
    # --- Kontrol Bitti ---

    # Film varsa, yorumu kendi veritabanımıza ekleyelim
    db = get_db()
    cursor = db.execute('INSERT INTO reviews (movie_id, rating, text) VALUES (?, ?, ?)', 
                        (movie_id, rating, text))
    db.commit()

    new_review_id = cursor.lastrowid
    cursor = db.execute('SELECT * FROM reviews WHERE id = ?', (new_review_id,))
    new_review = cursor.fetchone()

    return jsonify(dict(new_review)), 201

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5002, debug=True)