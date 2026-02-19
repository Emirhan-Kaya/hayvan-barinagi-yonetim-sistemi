import pymongo
from bson.objectid import ObjectId  # MongoDB ID'lerini yönetmek için gerekli


class DbManager:
    def __init__(self):
        # --- 1. Bağlantı Kurulumu ---
        # MongoDB Atlas (Bulut) kullanıyorsan linki buraya yapıştır.
        self.uri = "mongodb://localhost:27017/"
        try:
            self.client = pymongo.MongoClient(self.uri)
            self.db = self.client["BarinakDB"]

            # Koleksiyonlar (Tablolarımız)
            self.hayvanlar = self.db["hayvanlar"]
            print("✅ Veritabanı bağlantısı başarılı.")
        except Exception as e:
            print(f"❌ Veritabanı Hatası: {e}")

    # --- HAYVAN İŞLEMLERİ (CRUD) ---

    def hayvan_ekle(self, ad, tur, yas, cinsiyet, durum="Bekliyor", resim=""):
        """Yeni bir hayvan kaydı oluşturur."""
        veri = {
            "ad": ad,
            "tur": tur,
            "yas": yas,
            "cinsiyet": cinsiyet,
            "durum": durum,  # Sahiplendi / Bekliyor / Tedavide
            "resim": resim  # Resim dosya yolu
        }
        self.hayvanlar.insert_one(veri)

    def hayvanlari_getir(self):
        """Tüm hayvan listesini döndürür."""
        # _id nesnesini string'e çevirerek göndermek arayüzde işimizi kolaylaştırır
        liste = []
        for hayvan in self.hayvanlar.find():
            hayvan["_id"] = str(hayvan["_id"])
            liste.append(hayvan)
        return liste

    def hayvan_sil(self, id_str):
        """ID'si verilen hayvanı siler."""
        try:
            self.hayvanlar.delete_one({"_id": ObjectId(id_str)})
            return True
        except:
            return False

    def hayvan_guncelle(self, id_str, yeni_veriler):
        """ID'si verilen hayvanın bilgilerini günceller."""
        # yeni_veriler = {"ad": "Yeni Ad", "yas": "5"} gibi sözlük olmalı
        self.hayvanlar.update_one(
            {"_id": ObjectId(id_str)},
            {"$set": yeni_veriler}
        )

    # --- KULLANICI İŞLEMLERİ ---

    def giris_kontrol(self, adi, sifre):
        """Kullanıcı adı ve şifre kontrolü yapar."""
        # Şimdilik "admin" ve "1234" sabit olsun.
        # İleride burayı veritabanından çekecek şekilde güncelleyebiliriz.
        if adi == "admin" and sifre == "12345":
            return True
        return False


# --- TEST BLOĞU ---
# Bu dosya tek başına çalıştırıldığında burası çalışır.
if __name__ == "__main__":
    db = DbManager()
    # Test için bir kayıt ekleyelim (İstersen yorumu kaldırıp dene)
    # db.hayvan_ekle("Test Boncuk", "Kedi", "2", "Dişi")

    print("Mevcut Kayıtlar:")
    print(db.hayvanlari_getir())