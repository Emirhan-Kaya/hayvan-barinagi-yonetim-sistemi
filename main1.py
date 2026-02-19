import sys
from PyQt5.QtWidgets import QApplication

# Veritabanı ve Pencereleri Çağırıyoruz
from database.db_manager import DbManager
from ui.login_window import LoginWindow
from ui.main_window import MainWindow


class MainApp:
    def __init__(self):
        # 1. Veritabanı Bağlantısı
        self.db = DbManager()

        # 2. Uygulamayı Başlat
        self.oturum_acma_ekranini_goster()

    def oturum_acma_ekranini_goster(self):
        """Login penceresini oluşturur ve gösterir"""
        self.login_window = LoginWindow(self.db)

        # Sinyal Bağlantısı: Giriş başarılı olursa ana_pencereyi_ac fonksiyonuna git
        self.login_window.giris_basarili.connect(self.ana_pencereyi_ac)

        self.login_window.show()

    def ana_pencereyi_ac(self, rol_bilgisi):
        """Ana pencereyi açar"""
        print(f"Sistem '{rol_bilgisi}' yetkisiyle açılıyor...")

        # Login penceresini kapat
        self.login_window.close()

        # Ana pencereyi oluştur
        self.main_window = MainWindow(self.db, rol=rol_bilgisi)

        # --- DÜZELTME BURASI ---
        # Ana pencereden "cikis_sinyali" gelirse, "oturumu_kapat" fonksiyonunu çalıştır
        self.main_window.cikis_sinyali.connect(self.oturumu_kapat)

        self.main_window.show()

    def oturumu_kapat(self):
        """Ana pencere kapandığında tekrar login ekranını açar"""
        print("Oturum kapatıldı, Login ekranına dönülüyor...")

        # Ana pencere zaten kendi içindeki kodla (self.close()) kapanıyor.
        # Bizim yapmamız gereken tekrar Login penceresini çağırmak.
        self.oturum_acma_ekranini_goster()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    program = MainApp()
    sys.exit(app.exec_())