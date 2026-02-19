import os
from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton,
                             QVBoxLayout, QHBoxLayout, QMessageBox, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal

class LoginWindow(QWidget):
    #  Sinyal artık 'str' (yazı) taşıyacak.
    # Bu sayede "admin" veya "misafir" bilgisini gönderebileceğiz.
    giris_basarili = pyqtSignal(str)

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Kullanıcı Girişi")
        self.resize(600, 450)

        # CSS hedeflemesi için ID
        self.setObjectName("LoginPenceresi")

        # ⚠️ ARKA PLAN RESMİ İÇİN GEREKLİ AYAR
        self.setAttribute(Qt.WA_StyledBackground, True)

        self.init_ui()
        self.style_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)
        main_layout.addStretch()

        center_layout = QHBoxLayout()
        center_layout.addStretch()

        # --- GİRİŞ KUTUSU ---
        self.login_container = QFrame()
        self.login_container.setMinimumWidth(340)

        form_layout = QVBoxLayout()
        self.login_container.setLayout(form_layout)

        # Başlık
        self.baslik = QLabel("PAW PAL")
        self.baslik.setAlignment(Qt.AlignCenter)
        form_layout.addWidget(self.baslik)

        alt_baslik = QLabel("Barınak Yönetim Sistemi")
        alt_baslik.setObjectName("AltBaslik")
        alt_baslik.setAlignment(Qt.AlignCenter)
        form_layout.addWidget(alt_baslik)

        form_layout.addSpacing(30)

        # Kullanıcı Adı
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Kullanıcı Adı")
        self.input_user.setMinimumHeight(45)
        form_layout.addWidget(self.input_user)

        form_layout.addSpacing(10)

        # Şifre
        self.input_pass = QLineEdit()
        self.input_pass.setPlaceholderText("Şifre")
        self.input_pass.setEchoMode(QLineEdit.Password)
        self.input_pass.setMinimumHeight(45)
        form_layout.addWidget(self.input_pass)

        form_layout.addSpacing(25)

        # --- GİRİŞ BUTONU ---
        self.btn_login = QPushButton("Giriş Yap")
        self.btn_login.setCursor(Qt.PointingHandCursor)
        self.btn_login.clicked.connect(self.kontrol_et)
        self.btn_login.setMinimumHeight(50)
        form_layout.addWidget(self.btn_login)

        form_layout.addSpacing(10)  # İki buton arası boşluk

        # --- MİSAFİR BUTONU ---
        self.btn_guest = QPushButton("Misafir Olarak Devam Et")
        self.btn_guest.setObjectName("btnGuest")  # CSS için özel isim
        self.btn_guest.setCursor(Qt.PointingHandCursor)
        self.btn_guest.clicked.connect(self.misafir_girisi)  # Direkt giriş fonksiyonu
        self.btn_guest.setMinimumHeight(45)
        form_layout.addWidget(self.btn_guest)

        center_layout.addWidget(self.login_container)
        center_layout.addStretch()
        main_layout.addLayout(center_layout)
        main_layout.addStretch()

    def style_ui(self):
        # resim yolu
        resim_url = "C:/Users/emrhn/OneDrive/Masaüstü/pawpal_gorsel/images.jpg"

        # Dosya kontrolü (Terminal için)
        if os.path.exists(resim_url):
            print(f"✅ Arka plan resmi yüklendi: {resim_url}")
        else:
            print(f"❌ UYARI: Resim bulunamadı! Yol: {resim_url}")

        self.setStyleSheet(f"""
            /* ANA PENCERE */
            #LoginPenceresi {{
                background-color: #2b2b2b;
                border-image: url('{resim_url}') 0 0 0 0 stretch stretch;
            }}

            /* ORTA KUTU */
            QFrame {{
                background-color: rgba(0, 0, 0, 0.60); 
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }}

            /* YAZILAR */
            QLabel {{
                font-size: 32px;
                font-weight: bold;
                color: #ffffff;
                font-family: 'Segoe UI', sans-serif;
                background-color: transparent;
            }}
            #AltBaslik {{
                font-size: 16px;
                font-weight: normal;
                color: #bdc3c7;
                margin-bottom: 10px;
            }}

            /* INPUTLAR */
            QLineEdit {{
                padding: 5px 15px;
                border-radius: 10px;
                background-color: rgba(255, 255, 255, 0.1);
                border: 1px solid #555;
                color: white;
                font-size: 14px;
            }}
            QLineEdit:focus {{
                border: 2px solid #3498db;
                background-color: rgba(255, 255, 255, 0.2);
            }}

            /* GENEL BUTONLAR (Giriş Yap Butonu) */
            QPushButton {{
                background-color: #3498db;
                color: white;
                border-radius: 10px;
                font-weight: bold;
                font-size: 16px;
            }}
            QPushButton:hover {{
                background-color: #2980b9;
            }}
            QPushButton:pressed {{
                background-color: #1abc9c;
            }}

            /* MİSAFİR BUTONU İÇİN ÖZEL STİL */
            #btnGuest {{
                background-color: #27ae60; /* Yeşil renk */
                border: 1px solid #2ecc71;
            }}
            #btnGuest:hover {{
                background-color: #2ecc71;
            }}
        """)

    def kontrol_et(self):
        kadi = self.input_user.text()
        sifre = self.input_pass.text()

        if self.db.giris_kontrol(kadi, sifre):
            print("Yönetici Girişi Yapıldı.")
            #  Sinyalle beraber "admin" bilgisini gönderiyoruz
            self.giris_basarili.emit("admin")
            self.close()
        else:
            QMessageBox.warning(self, "Hata", "Kullanıcı adı veya şifre yanlış!")

    def misafir_girisi(self):
        """Şifre sormadan ana sayfayı açar"""
        print("Misafir Girişi Yapıldı.")
        # Sinyalle beraber "misafir" bilgisini gönderiyoruz
        self.giris_basarili.emit("misafir")
        self.close()