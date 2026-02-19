import os
import shutil
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QLineEdit,
                             QComboBox, QSpinBox, QPushButton, QLabel,
                             QFileDialog, QMessageBox, QHBoxLayout)
from PyQt5.QtCore import Qt


class AddAnimalDialog(QDialog):
    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.secilen_resim_yolu = ""  # Kullanıcının seçtiği dosya yolu

        self.setWindowTitle("Yeni Hayvan Ekle")
        self.setFixedSize(400, 500)
        self.setStyleSheet("""
            QDialog { background-color: #f5f6fa; }
            QLabel { font-size: 14px; font-weight: bold; color: #2c3e50; }
            QLineEdit, QComboBox, QSpinBox {
                padding: 8px; border: 1px solid #bdc3c7; border-radius: 5px; background: white;
            }
            QPushButton {
                padding: 10px; border-radius: 5px; font-weight: bold; color: white;
            }
        """)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Başlık
        baslik = QLabel("Hayvan Bilgileri")
        baslik.setStyleSheet("font-size: 18px; color: #34495e; margin-bottom: 10px;")
        baslik.setAlignment(Qt.AlignCenter)
        layout.addWidget(baslik)

        # Form Alanı
        form_layout = QFormLayout()
        form_layout.setSpacing(15)

        # 1. Ad
        self.input_ad = QLineEdit()
        self.input_ad.setPlaceholderText("Örn: Pamuk")
        form_layout.addRow("İsim:", self.input_ad)

        # 2. Tür
        self.input_tur = QComboBox()
        self.input_tur.addItems(["Kedi", "Köpek"])
        form_layout.addRow("Tür:", self.input_tur)

        # 3. Cins (Irk)
        self.input_cins = QLineEdit()
        self.input_cins.setPlaceholderText("Örn: Tekir, Golden...")
        form_layout.addRow("Cins:", self.input_cins)

        # 4. Yaş
        self.input_yas = QSpinBox()
        self.input_yas.setRange(0, 25)
        form_layout.addRow("Yaş:", self.input_yas)

        # 5. Cinsiyet
        self.input_cinsiyet = QComboBox()
        self.input_cinsiyet.addItems(["Dişi", "Erkek"])
        form_layout.addRow("Cinsiyet:", self.input_cinsiyet)

        # 6. Durum
        self.input_durum = QComboBox()
        self.input_durum.addItems(["Sahiplendirilmeyi Bekliyor", "Tedavide"])
        form_layout.addRow("Durum:", self.input_durum)

        layout.addLayout(form_layout)

        # --- RESİM SEÇME ---
        resim_layout = QHBoxLayout()
        self.lbl_resim_durum = QLabel("Resim Seçilmedi")
        self.lbl_resim_durum.setStyleSheet("color: #e74c3c; font-weight: normal;")

        btn_resim_sec = QPushButton("Fotoğraf Seç")
        btn_resim_sec.setStyleSheet("background-color: #3498db;")
        btn_resim_sec.setCursor(Qt.PointingHandCursor)
        btn_resim_sec.clicked.connect(self.resim_sec)

        resim_layout.addWidget(self.lbl_resim_durum)
        resim_layout.addWidget(btn_resim_sec)
        layout.addLayout(resim_layout)

        layout.addStretch()

        # --- KAYDET BUTONU ---
        self.btn_kaydet = QPushButton("KAYDET")
        self.btn_kaydet.setStyleSheet("background-color: #27ae60; font-size: 16px; margin-top: 20px;")
        self.btn_kaydet.setCursor(Qt.PointingHandCursor)
        self.btn_kaydet.clicked.connect(self.kaydet)
        layout.addWidget(self.btn_kaydet)

    def resim_sec(self):
        dosya, _ = QFileDialog.getOpenFileName(self, "Resim Seç", "", "Resim Dosyaları (*.jpg *.jpeg *.png)")
        if dosya:
            self.secilen_resim_yolu = dosya
            dosya_adi = os.path.basename(dosya)
            self.lbl_resim_durum.setText(f"Seçildi: {dosya_adi}")
            self.lbl_resim_durum.setStyleSheet("color: #27ae60;")

    def kaydet(self):
        ad = self.input_ad.text().strip()
        tur = self.input_tur.currentText()
        cins = self.input_cins.text().strip()
        yas = str(self.input_yas.value())
        cinsiyet = self.input_cinsiyet.currentText()
        durum = self.input_durum.currentText()

        if not ad:
            QMessageBox.warning(self, "Eksik Bilgi", "Lütfen bir isim giriniz!")
            return

        # Resmi Proje Klasörüne Kopyala
        kaydedilecek_resim_adi = ""
        if self.secilen_resim_yolu:
            try:
                # Hedef klasör: assets/animals
                hedef_klasor = os.path.join(os.getcwd(), "assets", "animals")
                if not os.path.exists(hedef_klasor):
                    os.makedirs(hedef_klasor)

                # Dosya adını al ve kopyala
                dosya_adi = os.path.basename(self.secilen_resim_yolu)
                hedef_yol = os.path.join(hedef_klasor, dosya_adi)
                shutil.copy(self.secilen_resim_yolu, hedef_yol)

                kaydedilecek_resim_adi = dosya_adi
            except Exception as e:
                print(f"Resim kopyalama hatası: {e}")

        # Veritabanına Kaydet
        yeni_hayvan = {
            "ad": ad,
            "tur": tur,
            "cins": cins,
            "yas": yas,
            "cinsiyet": cinsiyet,
            "durum": durum,
            "resim": kaydedilecek_resim_adi
        }

        self.db.hayvanlar.insert_one(yeni_hayvan)
        QMessageBox.information(self, "Başarılı", "Hayvan sisteme eklendi!")
        self.accept()  # Pencereyi kapat ve onaylandı sinyali gönder