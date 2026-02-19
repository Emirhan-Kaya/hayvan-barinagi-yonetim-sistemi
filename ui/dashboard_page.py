import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QFrame, QScrollArea, QPushButton, QSizePolicy)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QCursor


class DashboardPage(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db

        self.column_layouts = {
            "toplam": None,
            "sahiplenilen": None,
            "tedavi": None
        }

        self.init_ui()
        # Verileri yüklemeyi başlatıyoruz ama hata olursa çökmeyecek
        try:
            self.verileri_yukle()
        except Exception as e:
            print(f"BAŞLANGIÇTA VERİ YÜKLEME HATASI: {e}")

    def init_ui(self):
        # Sayfanın Ana Dikey Düzeni
        page_layout = QVBoxLayout()
        page_layout.setContentsMargins(20, 20, 20, 20)
        page_layout.setSpacing(20)
        self.setLayout(page_layout)

        # --- A) ÜST BAR ---
        top_bar = QHBoxLayout()
        page_title = QLabel("Genel Durum Paneli")
        page_title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2c3e50;")
        top_bar.addWidget(page_title)
        top_bar.addStretch()

        self.btn_yenile = QPushButton("Verileri Yenile")
        self.btn_yenile.setCursor(Qt.PointingHandCursor)
        self.btn_yenile.setStyleSheet("""
            QPushButton {
                background-color: #34495e; color: white; padding: 8px 15px;
                border-radius: 5px; font-weight: bold;
            }
            QPushButton:hover { background-color: #2c3e50; }
        """)
        self.btn_yenile.clicked.connect(self.verileri_yukle)
        top_bar.addWidget(self.btn_yenile)

        page_layout.addLayout(top_bar)

        # --- B) SÜTUNLAR ALANI ---
        columns_layout = QHBoxLayout()
        columns_layout.setSpacing(20)

        col_total = self.create_column_structure("Toplam Misafir", "#3498db", "toplam")
        columns_layout.addWidget(col_total)

        col_adopted = self.create_column_structure("Sahiplendirilen", "#27ae60", "sahiplenilen")
        columns_layout.addWidget(col_adopted)

        col_health = self.create_column_structure("Tedavi Gereken", "#e74c3c", "tedavi")
        columns_layout.addWidget(col_health)

        page_layout.addLayout(columns_layout)

    def create_column_structure(self, title, color, layout_key):
        column_frame = QFrame()
        column_frame.setStyleSheet("background-color: transparent;")
        column_layout = QVBoxLayout()
        column_layout.setContentsMargins(0, 0, 0, 0)
        column_layout.setSpacing(10)
        column_frame.setLayout(column_layout)

        # Header
        header_card = QFrame()
        header_card.setFixedHeight(100)
        header_card.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                border-top-left-radius: 15px; border-top-right-radius: 15px;
                border-bottom-left-radius: 5px; border-bottom-right-radius: 5px;
            }}
        """)
        header_layout = QVBoxLayout()
        header_card.setLayout(header_layout)

        lbl_title = QLabel(title)
        lbl_title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        lbl_title.setStyleSheet("color: white;")
        lbl_title.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(lbl_title)

        lbl_count = QLabel("0")
        lbl_count.setObjectName(f"count_{layout_key}")
        lbl_count.setFont(QFont("Segoe UI", 24, QFont.Bold))
        lbl_count.setStyleSheet("color: rgba(255,255,255,0.9);")
        lbl_count.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(lbl_count)

        column_layout.addWidget(header_card)

        # Scroll Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        # --- MODERN KAYDIRMA ÇUBUĞU TASARIMI ---
        scroll.setStyleSheet("""
                    /* Scroll Alanının Kendisi */
                    QScrollArea { 
                        border: none; 
                        background-color: transparent; 
                    }

                    /* DİKEY ÇUBUK GÖVDESİ */
                    QScrollBar:vertical {
                        border: none;
                        background-color: rgba(0, 0, 0, 0.03); /* Çok silik bir yol izi */
                        width: 10px; /* Genişlik (İnce olsun) */
                        margin: 0px; 
                        border-radius: 5px; /* Köşeleri yuvarla */
                    }

                    /* TUTAMAÇ (Hareket Eden Kısım) */
                    QScrollBar::handle:vertical {
                        background-color: #bdc3c7; /* Açık Gri */
                        min-height: 30px; /* Tutamaç çok küçülmesin */
                        border-radius: 5px; /* Tam yuvarlak kenarlar */
                        margin: 2px; /* Kenarlardan biraz boşluk bırak (yüziyor gibi dursun) */
                    }

                    /* ÜSTÜNE GELİNCE (Hover) */
                    QScrollBar::handle:vertical:hover {
                        background-color: #7f8c8d; /* Biraz daha koyulaşsın */
                    }

                    /* TIKLAYINCA (Pressed) */
                    QScrollBar::handle:vertical:pressed {
                        background-color: #34495e; /* Tıklayınca koyu mavi/gri */
                    }

                    /* OK İŞARETLERİNİ GİZLE (Modern tasarımlarda ok olmaz) */
                    QScrollBar::sub-line:vertical, QScrollBar::add-line:vertical {
                        height: 0px;
                        background: none;
                    }

                    /* TUTAMACIN DIŞINDA KALAN ALAN */
                    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                        background: none;
                    }
                """)

        scroll_content = QWidget()
        scroll_content.setStyleSheet("background-color: transparent;")
        scroll_layout = QVBoxLayout()
        scroll_layout.setAlignment(Qt.AlignTop)
        scroll_layout.setSpacing(10)
        scroll_content.setLayout(scroll_layout)

        scroll.setWidget(scroll_content)
        column_layout.addWidget(scroll)

        self.column_layouts[layout_key] = scroll_layout
        return column_frame

    def create_mini_card(self, animal_data):
        card = QFrame()
        card.setFixedHeight(80)
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                border: 1px solid #dfe6e9;
            }
            QFrame:hover {
                border: 1px solid #3498db;
                background-color: #fdfdfd;
            }
        """)

        layout = QHBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        card.setLayout(layout)

        # --- RESİM ALANI ---
        lbl_img = QLabel()
        lbl_img.setFixedSize(60, 60)

        # Verileri Al
        ad = animal_data.get("ad", "?")
        resim_dosyasi = animal_data.get("resim", "")  # Veritabanındaki dosya adı

        # Resim Yolunu Oluştur
        current_dir = os.getcwd()  # Proje klasörü
        tam_yol = os.path.join(current_dir, "assets", "animals", resim_dosyasi).replace("\\", "/")

        resim_var_mi = False

        # Eğer veritabanında resim kayıtlıysa ve dosya gerçekten bilgisayarda varsa
        if resim_dosyasi and os.path.exists(tam_yol):
            resim_var_mi = True
            lbl_img.setText("")  # Yazıyı sil
            # CSS ile resmi yuvarlak yapıp çerçeveye sığdırıyoruz
            lbl_img.setStyleSheet(f"""
                border: none;
                background-color: #ecf0f1;
                border-radius: 30px; /* Tam yuvarlak */
                border-image: url('{tam_yol}') 0 0 0 0 stretch stretch;
            """)

        # Eğer resim yoksa (Yedek Plan: Baş Harf)
        if not resim_var_mi:
            bas_harf = ad[0].upper() if ad else "?"
            lbl_img.setText(bas_harf)
            lbl_img.setFont(QFont("Arial", 20, QFont.Bold))
            lbl_img.setAlignment(Qt.AlignCenter)
            lbl_img.setStyleSheet("color: #7f8c8d; background-color: #ecf0f1; border-radius: 30px; border: none;")

        layout.addWidget(lbl_img)

        # --- BİLGİ ALANI ---
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)

        lbl_name = QLabel(ad)
        lbl_name.setStyleSheet(
            "font-weight: bold; font-size: 14px; border: none; color: #2d3436; background: transparent;")

        tur = animal_data.get("tur", "Bilinmiyor")
        yas = animal_data.get("yas", "?")
        lbl_detail = QLabel(f"{tur} • {yas} Yaş")
        lbl_detail.setStyleSheet("color: #636e72; font-size: 12px; border: none; background: transparent;")

        info_layout.addWidget(lbl_name)
        info_layout.addWidget(lbl_detail)
        info_layout.addStretch()

        layout.addLayout(info_layout)

        return card

    def verileri_yukle(self):
        try:
            self.temizle_layout(self.column_layouts["toplam"])
            self.temizle_layout(self.column_layouts["sahiplenilen"])
            self.temizle_layout(self.column_layouts["tedavi"])

            # 1. TÜM HAYVANLAR
            tum_hayvanlar = list(self.db.hayvanlar.find())
            self.header_sayi_guncelle("count_toplam", self.db.hayvanlar.count_documents({}))
            for h in tum_hayvanlar:
                self.column_layouts["toplam"].addWidget(self.create_mini_card(h))

            # 2. SAHİPLENDİRİLENLER
            sahiplenilenler = list(self.db.hayvanlar.find({"durum": "Sahiplendirildi"}))
            self.header_sayi_guncelle("count_sahiplenilen", len(sahiplenilenler))
            for h in sahiplenilenler:
                self.column_layouts["sahiplenilen"].addWidget(self.create_mini_card(h))

            # 3. TEDAVİ GEREKENLER
            hastalar = list(self.db.hayvanlar.find({"durum": "Tedavide"}))
            self.header_sayi_guncelle("count_tedavi", len(hastalar))
            for h in hastalar:
                self.column_layouts["tedavi"].addWidget(self.create_mini_card(h))

            print("Veriler başarıyla yenilendi.")

        except Exception as e:
            # Hata olsa bile program çökmesin, hatayı yazsın
            print(f"KRİTİK HATA: {e}")

    def temizle_layout(self, layout):
        if layout is not None:
            while layout.count():
                item = layout.takeAt(0)
                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()

    def header_sayi_guncelle(self, label_name, count):
        label = self.findChild(QLabel, label_name)
        if label:
            label.setText(str(count))