import pymongo


def baglanti_testi():
    try:
        # 1. BAĞLANTI KURMA
        # Eğer bilgisayarında yüklü ise "localhost" kullanılır.
        # Eğer internetten (Atlas) ise oradaki linki buraya yapıştırman gerekir.
        client = pymongo.MongoClient("mongodb://localhost:27017/")

        # 2. VERİTABANI VE KOLEKSİYON (TABLO) OLUŞTURMA
        # MongoDB'de veritabanı yoksa, ilk veri eklendiğinde otomatik oluşur.
        db = client["BarinakDB"]
        koleksiyon = db["TestTablosu"]

        # 3. VERİ EKLEME (CREATE)
        yeni_veri = {"isim": "Boncuk", "tur": "Kedi", "durum": "Test Ediliyor"}
        sonuc = koleksiyon.insert_one(yeni_veri)
        print(f"✅ Veri başarıyla eklendi! ID'si: {sonuc.inserted_id}")

        # 4. VERİYİ OKUMA (READ - Kalıcılık Testi)
        print("-" * 30)
        print("📂 Veritabanındaki Tüm Kayıtlar:")
        tum_kayitlar = koleksiyon.find()

        for kayit in tum_kayitlar:
            print(kayit)

        print("-" * 30)
        print("Test tamamlandı.")

    except Exception as e:
        print("❌ HATA OLUŞTU:")
        print(e)
        print("\nİPUCU: Bilgisayarında 'MongoDB Community Server' yüklü ve çalışıyor mu?")


if __name__ == '__main__':
    baglanti_testi()