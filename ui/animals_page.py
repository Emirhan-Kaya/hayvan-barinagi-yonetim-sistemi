import os
from PyQt5.QtWidgets import (QWidget, QFrame, QLabel, QVBoxLayout, QGridLayout, QHBoxLayout)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

# Qt Designer'dan çevirdiğimiz dosyayı çağırıyoruz
from ui.animals_ui import Ui_Form

# Ekleme penceresini çağırıyoruz
from ui.add_animal_dialog import AddAnimalDialog


class AnimalsPage(QWidget):
    # [GÜNCELLEME 1] Artık rol parametresi alıyor
    def __init__(self, db, rol="admin"):
        super().__init__()
        self.db = db
        self.kullanici_rolu = rol  # Rol bilgisini kaydet
        self.kart_listesi = []

        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setObjectName("AnimalsPage")

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.ozellestir()
        self.baglantilar()

        # [GÜNCELLEME 2] Eğer misafirse "Ekle" butonunu gizle
        if self.kullanici_rolu == "misafir":
            self.ui.pushButton.hide()  # Butonu gizle

        # Gecikmeli yükleme (Çökme önleyici)
        QTimer.singleShot(100, self.verileri_yukle)

    def ozellestir(self):
        """Görsel düzenlemeler"""
        self.setStyleSheet("""
            #AnimalsPage {
                background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #ffffff, stop:1 #e3e8eb);
            }
        """)

        self.ui.scrollArea.setStyleSheet("background: transparent; border: none;")
        self.ui.scrollAreaWidgetContents.setStyleSheet("background: transparent;")

        self.ui.lineEdit.setPlaceholderText("İsim, Tür veya Cins ara... (Örn: Tekir)")
        self.ui.lineEdit.setMinimumHeight(45)
        self.ui.lineEdit.setStyleSheet("""
            QLineEdit {
                padding: 0px 20px; border: 2px solid #bdc3c7; border-radius: 20px;
                background-color: white; font-size: 14px; color: #2d3436;
            }
            QLineEdit:focus { border: 2px solid #3498db; }
        """)

        self.ui.pushButton.setText("+ Yeni Hayvan Ekle")
        self.ui.pushButton.setMinimumHeight(45)
        self.ui.pushButton.setCursor(Qt.PointingHandCursor)
        self.ui.pushButton.setStyleSheet("""
            QPushButton {
                background-color: #27ae60; color: white; padding: 0px 20px;
                border-radius: 20px; font-weight: bold; font-size: 14px;
            }
            QPushButton:hover { background-color: #2ecc71; }
        """)

        self.ui.scrollArea.verticalScrollBar().setStyleSheet("""
            QScrollBar:vertical {
                border: none; background: rgba(0,0,0,0.05); width: 14px; margin: 0px; border-radius: 7px;
            }
            QScrollBar::handle:vertical {
                background: #bdc3c7; min-height: 30px; border-radius: 7px; border: 2px solid transparent; background-clip: content-box;
            }
            QScrollBar::handle:vertical:hover { background: #7f8c8d; }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0px; }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background: none; }
        """)

        if self.ui.scrollAreaWidgetContents.layout() is None:
            self.grid_layout = QGridLayout(self.ui.scrollAreaWidgetContents)
        else:
            self.grid_layout = self.ui.scrollAreaWidgetContents.layout()

        self.grid_layout.setAlignment(Qt.AlignTop | Qt.AlignHCenter)
        self.grid_layout.setSpacing(25)
        self.grid_layout.setContentsMargins(20, 20, 20, 20)

    def baglantilar(self):
        self.ui.pushButton.clicked.connect(self.hayvan_ekle_penceresi)
        self.ui.lineEdit.textChanged.connect(self.arama_yap)

    def hayvan_ekle_penceresi(self):
        # Güvenlik önlemi: Misafir yanlışlıkla burayı tetiklerse bile açma
        if self.kullanici_rolu == "misafir":
            return

        dialog = AddAnimalDialog(self.db)
        if dialog.exec_():
            self.verileri_yukle()

    def verileri_yukle(self):
        while self.grid_layout.count():
            item = self.grid_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        self.kart_listesi = []

        try:
            hayvanlar = list(self.db.hayvanlar.find())
        except:
            return

        row = 0
        col = 0
        max_col = 4

        for h in hayvanlar:
            try:
                card = self.create_animal_card(h)

                ad = str(h.get('ad', '') or '')
                tur = str(h.get('tur', '') or '')
                cins = str(h.get('cins', '') or '')

                arama_metni = f"{ad.lower()} {tur.lower()} {cins.lower()}"
                self.kart_listesi.append({"widget": card, "text": arama_metni})
                self.grid_layout.addWidget(card, row, col)

                col += 1
                if col >= max_col:
                    col = 0
                    row += 1
            except:
                continue

    def arama_yap(self, text):
        aranan = text.lower()
        for item in self.kart_listesi:
            widget = item["widget"]
            veri = item["text"]
            if aranan in veri:
                widget.show()
            else:
                widget.hide()

    def create_animal_card(self, data):
        ad = str(data.get("ad", "İsimsiz") or "İsimsiz")
        tur = str(data.get("tur", "Bilinmiyor") or "Bilinmiyor")
        cins = str(data.get("cins", "") or "")
        durum = str(data.get("durum", "Bilinmiyor") or "Bilinmiyor")
        yas = str(data.get("yas", "?") or "?")
        cinsiyet = str(data.get("cinsiyet", "Bilinmiyor") or "Bilinmiyor")
        resim_adi = str(data.get("resim", "") or "")

        card = QFrame()
        card.setFixedSize(260, 380)

        card.setStyleSheet("""
            QFrame {
                background-color: white; 
                border-radius: 20px; 
                border: 1px solid #dfe6e9;
            }
            QFrame:hover {
                border: 2px solid #3498db; 
                background-color: #ffffff;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(5)
        card.setLayout(layout)

        # 1. RESİM
        lbl_img = QLabel()
        lbl_img.setFixedSize(230, 170)
        lbl_img.setAlignment(Qt.AlignCenter)

        resim_yuklendi = False
        if resim_adi:
            yol = os.path.join(os.getcwd(), "assets", "animals", resim_adi).replace("\\", "/")
            if os.path.exists(yol):
                lbl_img.setStyleSheet(
                    f"border: none; border-radius: 15px; border-image: url('{yol}') 0 0 0 0 stretch stretch;")
                resim_yuklendi = True

        if not resim_yuklendi:
            bas_harf = ad[0] if len(ad) > 0 else "?"
            lbl_img.setText(bas_harf)
            lbl_img.setFont(QFont("Arial", 40, QFont.Bold))
            lbl_img.setStyleSheet("background-color: #ecf0f1; border-radius: 15px; color: #7f8c8d; border: none;")

        layout.addWidget(lbl_img)

        # 2. İSİM
        lbl_ad = QLabel(ad)
        lbl_ad.setStyleSheet(
            "font-size: 20px; font-weight: bold; color: #2c3e50; border: none; background: transparent; margin-top: 5px;")
        lbl_ad.setAlignment(Qt.AlignCenter)
        layout.addWidget(lbl_ad)

        # 3. TÜR/CİNS
        bilgi_metni = f"{tur} • {cins}" if cins else tur
        lbl_detay = QLabel(bilgi_metni)
        lbl_detay.setStyleSheet("color: #7f8c8d; font-size: 13px; border: none; background: transparent;")
        lbl_detay.setAlignment(Qt.AlignCenter)
        layout.addWidget(lbl_detay)

        # 4. YAŞ/CİNSİYET
        row_layout = QHBoxLayout()

        if cinsiyet == "Erkek":
            cinsiyet_text = "♂ Erkek"
            cinsiyet_style = "color: #2980b9; background-color: #eaf2f8;"
        elif cinsiyet == "Dişi":
            cinsiyet_text = "♀ Dişi"
            cinsiyet_style = "color: #c0392b; background-color: #f9e7e7;"
        else:
            cinsiyet_text = "?"
            cinsiyet_style = "color: #7f8c8d; background-color: #f1f2f6;"

        lbl_cinsiyet = QLabel(cinsiyet_text)
        lbl_cinsiyet.setAlignment(Qt.AlignCenter)
        lbl_cinsiyet.setStyleSheet(
            f"border: none; border-radius: 8px; padding: 4px; font-weight: bold; font-size: 12px; {cinsiyet_style}")

        lbl_yas = QLabel(f"🎂 {yas} Yaş")
        lbl_yas.setAlignment(Qt.AlignCenter)
        lbl_yas.setStyleSheet(
            "border: none; border-radius: 8px; padding: 4px; font-weight: bold; font-size: 12px; color: #d35400; background-color: #fbeee6;")

        row_layout.addWidget(lbl_cinsiyet)
        row_layout.addWidget(lbl_yas)

        row_widget = QWidget()
        row_widget.setLayout(row_layout)
        row_widget.setStyleSheet("background: transparent; border: none;")
        layout.addWidget(row_widget)

        # 5. DURUM
        lbl_durum = QLabel(durum)
        lbl_durum.setAlignment(Qt.AlignCenter)
        renk = "#95a5a6"
        if durum == "Tedavide":
            renk = "#e74c3c"
        elif durum == "Sahiplendirildi":
            renk = "#27ae60"
        elif durum == "Sahiplendirilmeyi Bekliyor":
            renk = "#f39c12"

        lbl_durum.setStyleSheet(
            f"background-color: {renk}; color: white; padding: 6px 10px; border-radius: 15px; font-weight: bold; font-size: 12px; margin-top: 5px;")
        layout.addWidget(lbl_durum)
        layout.addStretch()

        return card