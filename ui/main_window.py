from PyQt5.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
                             QPushButton, QLabel, QStackedWidget, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal

# --- SAYFALARIMIZI İÇE AKTARIYORUZ ---
from ui.dashboard_page import DashboardPage
from ui.animals_page import AnimalsPage


class MainWindow(QMainWindow):
    cikis_sinyali = pyqtSignal()

    # [GÜNCELLEME 1] Artık 'rol' parametresi alıyor (Varsayılan: admin)
    def __init__(self, db, rol="admin"):
        super().__init__()
        self.db = db
        self.kullanici_rolu = rol  # Rolü hafızaya at (admin veya misafir)

        self.setWindowTitle(f"PAW PAL - Barınak Yönetim Sistemi ({self.kullanici_rolu.upper()})")
        self.setGeometry(100, 100, 1100, 650)

        self.init_ui()
        self.style_ui()

        # [GÜNCELLEME 2] Eğer misafirse kısıtlamaları uygula
        if self.kullanici_rolu == "misafir":
            self.kisitlamalari_uygula()

    def init_ui(self):
        # --- ANA YAPI ---
        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        self.main_layout = QHBoxLayout()
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        main_widget.setLayout(self.main_layout)

        # --- 1. SOL MENÜ (SIDEBAR) ---
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(230)
        self.sidebar_layout = QVBoxLayout()
        self.sidebar.setLayout(self.sidebar_layout)

        # Menü Başlığı
        menu_title = QLabel("🐾 PAW PAL")
        menu_title.setAlignment(Qt.AlignCenter)
        menu_title.setFixedHeight(80)
        menu_title.setStyleSheet("font-size: 22px; font-weight: bold; color: white; border-bottom: 1px solid #34495e;")
        self.sidebar_layout.addWidget(menu_title)

        # Menü Butonları
        self.btn_dashboard = QPushButton("Ana Sayfa")
        self.btn_animals = QPushButton("Hayvanlar")
        self.btn_health = QPushButton("Sağlık Takibi")
        self.btn_adopt = QPushButton("Sahiplendirme")

        buttons = [self.btn_dashboard, self.btn_animals, self.btn_health,
                   self.btn_adopt]

        for btn in buttons:
            btn.setCursor(Qt.PointingHandCursor)
            self.sidebar_layout.addWidget(btn)

        self.sidebar_layout.addStretch()

        # Çıkış Butonu
        self.btn_exit = QPushButton("Çıkış Yap")
        self.btn_exit.setObjectName("btnExit")
        self.btn_exit.setCursor(Qt.PointingHandCursor)
        self.btn_exit.clicked.connect(self.cikis_yap)
        self.sidebar_layout.addWidget(self.btn_exit)

        # --- AYRAÇ (DIVIDER) ---
        self.divider = QFrame()
        self.divider.setFixedWidth(1)
        self.divider.setStyleSheet("background-color: rgba(44, 62, 80, 0.25);")

        # --- 2. SAĞ İÇERİK ALANI ---
        self.content_area = QStackedWidget()

        # Sayfa 0: Dashboard (Ana Sayfa)
        self.page_dashboard = DashboardPage(self.db)
        self.content_area.addWidget(self.page_dashboard)

        # Sayfa 1: Hayvanlar Sayfası
        # [GÜNCELLEME 3] Rol bilgisini buraya da gönderiyoruz!
        self.page_animals = AnimalsPage(self.db, self.kullanici_rolu)
        self.content_area.addWidget(self.page_animals)

        # Sayfa 2, 3, 4: Diğerleri
        self.content_area.addWidget(QLabel("Sağlık Sayfası (Sadece Yönetici)"))
        self.content_area.addWidget(QLabel("Sahiplendirme Sayfası (Sadece Yönetici)"))


        # --- BUTON BAĞLANTILARI ---
        self.btn_dashboard.clicked.connect(lambda: self.content_area.setCurrentIndex(0))
        self.btn_animals.clicked.connect(lambda: self.content_area.setCurrentIndex(1))
        self.btn_health.clicked.connect(lambda: self.content_area.setCurrentIndex(2))
        self.btn_adopt.clicked.connect(lambda: self.content_area.setCurrentIndex(3))

        # --- BİRLEŞTİRME ---
        self.main_layout.addWidget(self.sidebar)
        self.main_layout.addWidget(self.divider)
        self.main_layout.addWidget(self.content_area)

    def kisitlamalari_uygula(self):
        """Misafirler için yasaklı butonları gizle"""
        # Sağlık, Sahiplendirme butonlarını gizliyoruz
        self.btn_health.hide()
        self.btn_adopt.hide()

    def cikis_yap(self):
        self.cikis_sinyali.emit()
        self.close()

    def style_ui(self):
        self.setStyleSheet("""
            QMainWindow { background-color: #ecf0f1; }

            QFrame { background-color: #2c3e50; border: none; }

            QPushButton {
                background-color: transparent;
                color: #bdc3c7;
                text-align: left;
                padding: 15px 20px;
                border: none;
                font-size: 15px;
                border-left: 4px solid transparent;
            }
            QPushButton:hover {
                background-color: #34495e;
                color: white;
                border-left: 4px solid #3498db;
            }

            #btnExit {
                background-color: #c0392b;
                color: white;
                text-align: center;
                margin: 20px;
                border-radius: 5px;
            }
            #btnExit:hover {
                background-color: #e74c3c;
            }
        """)