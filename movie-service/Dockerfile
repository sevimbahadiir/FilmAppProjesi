# 1. Adım: Temel İmaj
# Python 3.11'in hafif (slim) bir versiyonunu kullanıyoruz
FROM python:3.11-slim

# 2. Adım: Çalışma Klasörü
# Container içinde kodumuzun yaşayacağı yeri ayarlıyoruz
WORKDIR /app

# 3. Adım: Gereksinimleri Kopyala
# Sadece gereksinimler dosyasını kopyala (bu, Docker'ın cache mekanizması için iyidir)
COPY requirements.txt .

# 4. Adım: Kütüphaneleri Kur
# Gerekli Python kütüphanelerini kur
RUN pip install --no-cache-dir -r requirements.txt

# 5. Adım: Uygulama Kodunu Kopyala
# Geri kalan tüm kod dosyalarını (app.py, init_db.py) kopyala
COPY app.py .
COPY init_db.py .

# 6. Adım: Veritabanını Başlat
# İmaj oluşturulurken veritabanı dosyasını oluşturmak için script'i çalıştır
# (Veritabanı (movies.db) imajın içine gömülecek)
RUN python init_db.py

# 7. Adım: Portu Aç
# Bu container'ın 5001 portunu dinleyeceğini belirt
EXPOSE 5001

# 8. Adım: Çalıştırma Komutu
# Container başladığında Flask sunucusunu başlatacak komut
CMD ["python", "app.py"]