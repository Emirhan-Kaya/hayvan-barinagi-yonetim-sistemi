import pymongo
import random
import os

# --- AYARLAR ---
DB_URI = "mongodb://localhost:27017/"
DB_NAME = "BarinakDB" # Eğer projenin ana kodunda 'BatiDB' veya başka bir isim kullanıyorsan burayı da ona göre düzeltmelisin.


# --- OTOMATİK RESİM TARAMA SİSTEMİ ---
def resimleri_bul():
    """
    assets/animals klasöründeki tüm resimleri tarar
    ve otomatik olarak kedi/köpek listelerine ayırır.
    """
    # Proje klasörünü ve resim yolunu bul
    current_dir = os.getcwd()
    resim_klasoru = os.path.join(current_dir, "assets", "animals")

    kedi_resimleri = []
    kopek_resimleri = []

    # Klasör var mı diye kontrol et
    if not os.path.exists(resim_klasoru):
        print(f"UYARI: '{resim_klasoru}' klasörü bulunamadı!")
        print("Lütfen 'assets' içine 'animals' klasörü açıp resimleri koyduğundan emin ol.")
        return [], []

    # Klasördeki tüm dosyaları tek tek oku
    dosyalar = os.listdir(resim_klasoru)

    for dosya in dosyalar:
        # Dosya ismini küçült (Büyük/küçük harf hatası olmasın)
        isim = dosya.lower()

        # Sadece resim dosyalarını al (.jpg, .png)
        if isim.endswith((".jpg", ".jpeg", ".png")):
            if "kedi" in isim:
                kedi_resimleri.append(dosya)
            elif "kopek" in isim:
                kopek_resimleri.append(dosya)

    print(f"📂 Klasör Tarandı: {len(kedi_resimleri)} Kedi, {len(kopek_resimleri)} Köpek resmi bulundu.")
    return kedi_resimleri, kopek_resimleri


# --- VERİ ÜRETME ---
isimler = ["Pamuk", "Duman", "Karabaş", "Boncuk", "Zeytin", "Limon", "Paşa",
           "Mia", "Gölge", "Tarçın", "Badem", "Fıstık", "Şans", "Garip", "Benek",
           "Gofret", "Karamel", "Bulut", "Gece", "Şimşek", "Rex", "Kont", "Lady"]

turler = ["Kedi", "Köpek"]
cinsiyetler = ["Dişi", "Erkek"]
durumlar = ["Sahiplendirilmeyi Bekliyor", "Sahiplendirildi", "Tedavide"]

kedi_cinsleri = ["Tekir", "British Shorthair", "Scottish Fold", "Van Kedisi", "Ankara Kedisi", "Siyam", "Persian", "Maine Coon"]
kopek_cinsleri = ["Golden Retriever", "Alman Kurdu", "Terrier", "Husky", "Kangal", "Rottweiler", "Bulldog", "Pug", "Chihuahua"]


def rastgele_veri_uret():
    # Önce resimleri klasörden otomatik bulalım
    kedi_listesi, kopek_listesi = resimleri_bul()

    try:
        client = pymongo.MongoClient(DB_URI)
        db = client[DB_NAME]
        col = db["hayvanlar"]

        # Eski verileri temizle
        col.delete_many({})
        print("Eski veriler temizlendi, yenileri ekleniyor...")

        yeni_kayitlar = []

        # 40 Tane Rastgele Hayvan Oluştur
        for _ in range(40):
            secilen_tur = random.choice(turler)
            secilen_resim = ""
            secilen_cins = ""

            # Türe göre Resim ve Cins seçimi
            if secilen_tur == "Kedi":
                # Kedi Cinsi Seç
                secilen_cins = random.choice(kedi_cinsleri)
                # Kedi Resmi Seç (Varsa)
                if kedi_listesi:
                    secilen_resim = random.choice(kedi_listesi)
            else:
                # Köpek Cinsi Seç
                secilen_cins = random.choice(kopek_cinsleri)
                # Köpek Resmi Seç (Varsa)
                if kopek_listesi:
                    secilen_resim = random.choice(kopek_listesi)

            hayvan = {
                "ad": random.choice(isimler),
                "tur": secilen_tur,
                "cins": secilen_cins,  # [YENİ] Cins bilgisi veritabanına ekleniyor
                "yas": str(random.randint(1, 15)),
                "cinsiyet": random.choice(cinsiyetler),
                "durum": random.choice(durumlar),
                "resim": secilen_resim
            }
            yeni_kayitlar.append(hayvan)

        col.insert_many(yeni_kayitlar)
        print(f"✅ Başarılı! Toplam {len(yeni_kayitlar)} adet hayvan (Cins bilgileriyle birlikte) veritabanına eklendi.")

    except Exception as e:
        print(f"❌ Veritabanı Hatası: {e}")


if __name__ == "__main__":
    rastgele_veri_uret()