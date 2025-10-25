# 1. Adım: Temel İmaj
FROM python:3.11-slim

# 2. Adım: Çalışma Klasörü
WORKDIR /app

# 3. Adım: Gereksinimleri Kopyala
COPY requirements.txt .

# 4. Adım: Kütüphaneleri Kur
RUN pip install --no-cache-dir -r requirements.txt

# 5. Adım: Uygulama Kodunu Kopyala
COPY app.py .
COPY init_db.py .

# 6. Adım: Veritabanını Başlat
RUN python init_db.py

# 7. Adım: Portu Aç
# Bu servis 5002 portunu dinleyecek
EXPOSE 5002

# 8. Adım: Çalıştırma Komutu
CMD ["python", "app.py"]