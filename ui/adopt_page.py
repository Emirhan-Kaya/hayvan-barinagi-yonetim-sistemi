import os
import datetime
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton, QComboBox, QTextEdit,
                             QTabWidget, QTableWidget, QTableWidgetItem,
                             QHeaderView, QMessageBox, QFrame, QFormLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap, QIcon


class AdoptPage(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db

        # Sayfa Ayarları
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setObjectName("AdoptPage")

        # Ana Düzen
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(20)
        self.setLayout(self.layout)

        # Başlık
        title = QLabel("Sahiplendirme Yönetimi")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2c3e50;")
        self.layout.addWidget(title)

        # Sekme Yapısı (Tab Widget)
        self.tabs = QTabWidget()
        self.layout.addWidget(self.tabs)

        # Sekmeleri Oluştur
        self.setup_tab_process()  # İşlem Yapma Sekmesi
        self.setup_tab_history()  # Geçmiş Sekmesi

        # Stil Dosyası
        self.style_ui()

        # Verileri Yükle
        self.hayvanlari_yukle()
        self.gecmisi_yukle()

    def setup_tab_process(self):
        """1. Sekme: Yeni Sahiplendirme İşlemi"""
        self.tab_process = QWidget()
        layout = QHBoxLayout()  # Yan yana iki panel
        self.tab_process.setLayout(layout)

        # --- SOL PANEL: Form Alanı ---
        form_frame = QFrame()
        form_frame.setObjectName("CardFrame")
        form_layout = QVBoxLayout()
        form_frame.setLayout(form_layout)

        lbl_info = QLabel("Yeni Yuva İşlemleri")
        lbl_info.setStyleSheet("font-size: 18px; font-weight: bold; color: #27ae60;")
        form_layout.addWidget(lbl_info)

        form_layout.addSpacing(20)

        # Hayvan Seçimi
        self.combo_animals = QComboBox()
        self.combo_animals.setMinimumHeight(45)
        self.combo_animals.currentIndexChanged.connect(self.on_animal_selected)
        form_layout.addWidget(QLabel("Sahiplendirilecek Hayvan:"))
        form_layout.addWidget(self.combo_animals)

        # Sahip Bilgileri Formu
        grid = QFormLayout()
        grid.setSpacing(15)

        self.input_ad = QLineEdit()
        self.input_ad.setPlaceholderText("Ad Soyad")
        grid.addRow("Sahip Adı:", self.input_ad)

        self.input_tel = QLineEdit()
        self.input_tel.setPlaceholderText("0555 ...")
        grid.addRow("Telefon:", self.input_tel)

        self.input_tc = QLineEdit()
        self.input_tc.setPlaceholderText("TC Kimlik No")
        grid.addRow("TC No:", self.input_tc)

        self.input_adres = QTextEdit()
        self.input_adres.setPlaceholderText("Açık adres giriniz...")
        self.input_adres.setMaximumHeight(80)
        grid.addRow("Adres:", self.input_adres)

        form_layout.addLayout(grid)
        form_layout.addStretch()

        # Kaydet Butonu
        self.btn_save = QPushButton("Sahiplendirmeyi Tamamla 🎉")
        self.btn_save.setCursor(Qt.PointingHandCursor)
        self.btn_save.setMinimumHeight(50)
        self.btn_save.clicked.connect(self.sahiplendirmeyi_kaydet)
        form_layout.addWidget(self.btn_save)

        layout.addWidget(form_frame, 60)  # Sol taraf %60 genişlikte

        # --- SAĞ PANEL: Önizleme ---
        preview_frame = QFrame()
        preview_frame.setObjectName("CardFrame")
        preview_layout = QVBoxLayout()
        preview_frame.setLayout(preview_layout)

        lbl_preview = QLabel("Seçilen Hayvan")
        lbl_preview.setAlignment(Qt.AlignCenter)
        lbl_preview.setStyleSheet("font-weight: bold; color: #7f8c8d;")
        preview_layout.addWidget(lbl_preview)

        # Resim Alanı
        self.lbl_img = QLabel()
        self.lbl_img.setFixedSize(250, 250)
        self.lbl_img.setAlignment(Qt.AlignCenter)
        self.lbl_img.setStyleSheet("background-color: #ecf0f1; border-radius: 15px; border: 2px dashed #bdc3c7;")
        preview_layout.addWidget(self.lbl_img, 0, Qt.AlignCenter)

        # Bilgi Alanı
        self.lbl_animal_info = QLabel("Lütfen soldan bir hayvan seçin.")
        self.lbl_animal_info.setAlignment(Qt.AlignCenter)
        self.lbl_animal_info.setStyleSheet("font-size: 14px; color: #2c3e50; margin-top: 10px;")
        preview_layout.addWidget(self.lbl_animal_info)

        preview_layout.addStretch()
        layout.addWidget(preview_frame, 40)  # Sağ taraf %40 genişlikte

        self.tabs.addTab(self.tab_process, "🏠 Sahiplendirme İşlemi")

    def setup_tab_history(self):
        """2. Sekme: Geçmiş Kayıtlar"""
        self.tab_history = QWidget()
        layout = QVBoxLayout()
        self.tab_history.setLayout(layout)

        # Tablo
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Hayvan Adı", "Tür", "Yeni Sahibi", "Telefon", "Tarih"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)  # Daha modern görünüm

        layout.addWidget(self.table)

        # Yenile Butonu
        btn_refresh = QPushButton("Listeyi Yenile")
        btn_refresh.setFixedWidth(150)
        btn_refresh.setStyleSheet("background-color: #34495e; color: white;")
        btn_refresh.clicked.connect(self.gecmisi_yukle)
        layout.addWidget(btn_refresh, 0, Qt.AlignRight)

        self.tabs.addTab(self.tab_history, "📜 Geçmiş Kayıtlar")

    def style_ui(self):
        self.setStyleSheet("""
            /* Sekme Tasarımı */
            QTabWidget::pane { 
                border: 1px solid #dfe6e9; 
                background: white; 
                border-radius: 10px;
                top: -1px; 
            }
            QTabBar::tab {
                background: #ecf0f1;
                border: 1px solid #bdc3c7;
                padding: 10px 20px;
                margin-right: 5px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
                color: #7f8c8d;
            }
            QTabBar::tab:selected {
                background: white;
                border-bottom-color: white;
                color: #2c3e50;
            }

            /* Kart Tasarımı */
            #CardFrame {
                background-color: white;
                border: 1px solid #bdc3c7;
                border-radius: 15px;
                padding: 10px;
            }

            /* Inputlar */
            QLineEdit, QComboBox, QTextEdit {
                padding: 8px;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                background-color: #f9f9f9;
            }
            QLineEdit:focus, QTextEdit:focus {
                border: 1px solid #3498db;
                background-color: white;
            }

            /* Tablo */
            QTableWidget {
                background-color: white;
                border: none;
                border-radius: 10px;
                font-size: 13px;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 8px;
                border: none;
                font-weight: bold;
            }

            /* Buton */
            QPushButton {
                border-radius: 8px;
                font-weight: bold;
            }
        """)

        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #27ae60; 
                color: white; 
                font-size: 16px;
                border-radius: 10px;
            }
            QPushButton:hover { background-color: #2ecc71; }
        """)

    def hayvanlari_yukle(self):
        """Sadece 'Sahiplendirilmeyi Bekliyor' durumundaki hayvanları combobox'a yükler"""
        self.combo_animals.clear()
        self.combo_animals.addItem("Seçiniz...", None)

        hayvanlar = self.db.hayvanlar.find({"durum": "Sahiplendirilmeyi Bekliyor"})
        for h in hayvanlar:
            # Combobox'a görünen adını ve arka planda tüm verisini (data) ekliyoruz
            display_text = f"{h.get('ad')} ({h.get('tur')} - {h.get('cins')})"
            self.combo_animals.addItem(display_text, h)

    def on_animal_selected(self):
        """Combobox değişince sağdaki resmi güncelle"""
        data = self.combo_animals.currentData()

        if not data:
            self.lbl_img.clear()
            self.lbl_img.setText("Resim Yok")
            self.lbl_animal_info.setText("Lütfen bir hayvan seçin.")
            return

        # Resmi Göster
        resim_adi = data.get("resim", "")
        if resim_adi:
            yol = os.path.join(os.getcwd(), "assets", "animals", resim_adi).replace("\\", "/")
            if os.path.exists(yol):
                pixmap = QPixmap(yol)
                self.lbl_img.setPixmap(pixmap.scaled(250, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                self.lbl_img.setStyleSheet("border: none; border-radius: 15px;")
            else:
                self.lbl_img.setText("Resim Dosyası Yok")
        else:
            self.lbl_img.setText("Resimsiz")

        # Bilgiyi Göster
        bilgi = f"{data.get('ad')} - {data.get('yas', '?')} Yaşında\n{data.get('cinsiyet')}"
        self.lbl_animal_info.setText(bilgi)
        self.lbl_animal_info.setStyleSheet("font-size: 16px; font-weight: bold; color: #2c3e50; margin-top: 10px;")

    def sahiplendirmeyi_kaydet(self):
        data = self.combo_animals.currentData()
        if not data:
            QMessageBox.warning(self, "Hata", "Lütfen bir hayvan seçin!")
            return

        sahip_ad = self.input_ad.text().strip()
        tel = self.input_tel.text().strip()

        if not sahip_ad or not tel:
            QMessageBox.warning(self, "Hata", "Lütfen Sahip Adı ve Telefon alanlarını doldurun!")
            return

        onay = QMessageBox.question(self, "Onay",
                                    f"{data.get('ad')} isimli hayvanı {sahip_ad} adlı kişiye sahiplendirmek üzeresiniz. Onaylıyor musunuz?",
                                    QMessageBox.Yes | QMessageBox.No)

        if onay == QMessageBox.Yes:
            # 1. Veritabanını Güncelle
            self.db.hayvanlar.update_one(
                {"_id": data["_id"]},
                {
                    "$set": {
                        "durum": "Sahiplendirildi",
                        "sahip_bilgisi": {
                            "ad": sahip_ad,
                            "tel": tel,
                            "tc": self.input_tc.text(),
                            "adres": self.input_adres.toPlainText(),
                            "tarih": datetime.datetime.now().strftime("%d-%m-%Y")
                        }
                    }
                }
            )

            QMessageBox.information(self, "Tebrikler!", "Sahiplendirme işlemi başarıyla tamamlandı!")

            # Formu Temizle ve Listeleri Yenile
            self.input_ad.clear()
            self.input_tel.clear()
            self.input_tc.clear()
            self.input_adres.clear()
            self.lbl_img.clear()
            self.lbl_animal_info.setText("...")

            self.hayvanlari_yukle()  # Combobox'tan düşsün
            self.gecmisi_yukle()  # Tabloya eklensin

    def gecmisi_yukle(self):
        """Sahiplendirilmiş hayvanları tabloya döker"""
        self.table.setRowCount(0)
        sahiplendirilenler = list(self.db.hayvanlar.find({"durum": "Sahiplendirildi"}))

        self.table.setRowCount(len(sahiplendirilenler))

        for row, h in enumerate(sahiplendirilenler):
            sahip = h.get("sahip_bilgisi", {})

            self.table.setItem(row, 0, QTableWidgetItem(h.get("ad")))
            self.table.setItem(row, 1, QTableWidgetItem(h.get("tur")))
            self.table.setItem(row, 2, QTableWidgetItem(sahip.get("ad", "-")))
            self.table.setItem(row, 3, QTableWidgetItem(sahip.get("tel", "-")))
            self.table.setItem(row, 4, QTableWidgetItem(sahip.get("tarih", "-")))