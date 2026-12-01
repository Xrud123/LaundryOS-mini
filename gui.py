import sys
from PySide6 import QtCore, QtWidgets, QtGui
from PySide6.QtGui import QPixmap, QImage, QIcon

class MyWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("LaundryOS")
        self.setWindowIcon(QIcon("app_icon.png"))
        self.setMinimumSize(820, 600)
        self.setStyleSheet("""
            QWidget {
                color: #20283a;
                font-family: "Segoe UI", Arial, sans-serif;
                font-size: 13px;
            }
            QWidget#root { background: #f5f7fb; }
            QFrame#sidebar { background: #17233c; }
            QLabel#brand { color: #ffffff; font-size: 22px; font-weight: 700; }
            QLabel#brand_caption {
                color: #93a2bd; font-size: 10px; font-weight: 600;
                letter-spacing: 1px;
            }
            QLabel#nav_caption {
                color: #71809c; font-size: 10px; font-weight: 700;
                padding: 18px 0 7px;
            }
            QPushButton#nav_button {
                color: #aab6cb; background: transparent; border: 0;
                border-radius: 9px; text-align: left; padding: 11px 12px;
                font-size: 13px;
            }
            QPushButton#nav_button:hover { background: #24324e; color: #ffffff; }
            QPushButton#nav_active {
                color: #ffffff; background: #344b77; border: 0;
                border-radius: 9px; text-align: left; padding: 11px 12px;
                font-size: 13px; font-weight: 600;
            }
            QFrame#local_badge {
                background: #202f4b; border: 1px solid #30415f;
                border-radius: 12px;
            }
            QLabel#muted { color: #8290a8; font-size: 11px; }
            QLabel#page_title { color: #19243a; font-size: 25px; font-weight: 700; }
            QLabel#section_title { color: #20283a; font-size: 16px; font-weight: 700; }
            QLabel#eyebrow {
                color: #536fa9; font-size: 10px; font-weight: 700;
                letter-spacing: 1px;
            }
            QFrame#surface {
                background: #ffffff; border: 1px solid #e8ecf3;
                border-radius: 14px;
            }
            QFrame#hero {
                background: #eaf0ff; border: 1px solid #e1e9ff;
                border-radius: 16px;
            }
            QLabel#hero_title { color: #1d2b49; font-size: 21px; font-weight: 700; }
            QLabel#hero_copy { color: #65728a; font-size: 12px; }
            QLabel#tile_title { color: #263149; font-size: 14px; font-weight: 700; }
            QLabel#tile_copy { color: #7a8598; font-size: 11px; }
            QLabel#number { color: #24395f; font-size: 25px; font-weight: 700; }
            QLabel#status {
                color: #9a6a22; background: #fff3dc; border-radius: 8px;
                padding: 5px 8px; font-size: 10px; font-weight: 600;
            }
        """)

        root = QtWidgets.QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        sidebar = QtWidgets.QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(218)
        side_layout = QtWidgets.QVBoxLayout(sidebar)
        side_layout.setContentsMargins(18, 24, 18, 18)
        side_layout.setSpacing(5)

        brand = QtWidgets.QLabel("LaundryOS")
        brand.setObjectName("brand")
        side_layout.addWidget(brand)
        caption = QtWidgets.QLabel("LAUNDRY MANAGEMENT")
        caption.setObjectName("brand_caption")
        side_layout.addWidget(caption)
        side_layout.addSpacing(28)

        nav_caption = QtWidgets.QLabel("MENU")
        nav_caption.setObjectName("nav_caption")
        side_layout.addWidget(nav_caption)
        for text, active in (
            ("01   Dashboard", True),
            ("02   Cards", False),
            ("03   Credits", False),
            ("04   Equipment", False),
        ):
            button = QtWidgets.QPushButton(text)
            button.setObjectName("nav_active" if active else "nav_button")
            button.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            side_layout.addWidget(button)

        side_layout.addStretch()
        local_badge = QtWidgets.QFrame()
        local_badge.setObjectName("local_badge")
        badge_layout = QtWidgets.QVBoxLayout(local_badge)
        badge_layout.setContentsMargins(12, 12, 12, 12)
        badge_layout.setSpacing(5)
        local_title = QtWidgets.QLabel("●  Local mode")
        local_title.setStyleSheet("color: #c8d6ed; font-size: 11px; font-weight: 600;")
        badge_layout.addWidget(local_title)
        local_copy = QtWidgets.QLabel("Data is stored on this device")
        local_copy.setObjectName("muted")
        local_copy.setWordWrap(True)
        badge_layout.addWidget(local_copy)
        side_layout.addWidget(local_badge)
        root.addWidget(sidebar)

        scroll = QtWidgets.QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        root.addWidget(scroll)

        content = QtWidgets.QWidget()
        content.setObjectName("root")
        scroll.setWidget(content)
        layout = QtWidgets.QVBoxLayout(content)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(20)

        header = QtWidgets.QHBoxLayout()
        title = QtWidgets.QLabel("Dashboard")
        title.setObjectName("page_title")
        header.addWidget(title)
        header.addStretch()
        date = QtWidgets.QLabel(QtCore.QDate.currentDate().toString("dd.MM.yyyy"))
        date.setObjectName("muted")
        header.addWidget(date)
        layout.addLayout(header)

        hero = QtWidgets.QFrame()
        hero.setObjectName("hero")
        hero_layout = QtWidgets.QVBoxLayout(hero)
        hero_layout.setContentsMargins(22, 20, 22, 20)
        hero_layout.setSpacing(8)
        eyebrow = QtWidgets.QLabel("LAUNDRYOS  /  LOCAL SYSTEM")
        eyebrow.setObjectName("eyebrow")
        hero_layout.addWidget(eyebrow)
        hero_title = QtWidgets.QLabel("Laundry management, made simple")
        hero_title.setObjectName("hero_title")
        hero_title.setWordWrap(True)
        hero_layout.addWidget(hero_title)
        hero_copy = QtWidgets.QLabel(
            "Cards, credits, and daily operations — all in one clear interface."
        )
        hero_copy.setObjectName("hero_copy")
        hero_copy.setWordWrap(True)
        hero_layout.addWidget(hero_copy)
        layout.addWidget(hero)

        section_title = QtWidgets.QLabel("System features")
        section_title.setObjectName("section_title")
        layout.addWidget(section_title)

        features = QtWidgets.QHBoxLayout()
        features.setSpacing(12)
        feature_data = (
            ("01", "Access cards", "Identify and manage laundry cards"),
            ("02", "Credit balance", "Top up, deduct, and reset credits"),
            ("03", "Equipment", "Machine integration is coming later"),
        )
        for number, name, description in feature_data:
            card = QtWidgets.QFrame()
            card.setObjectName("surface")
            card_layout = QtWidgets.QVBoxLayout(card)
            card_layout.setContentsMargins(15, 15, 15, 15)
            card_layout.setSpacing(8)
            number_label = QtWidgets.QLabel(number)
            number_label.setObjectName("number")
            card_layout.addWidget(number_label)
            name_label = QtWidgets.QLabel(name)
            name_label.setObjectName("tile_title")
            name_label.setWordWrap(True)
            card_layout.addWidget(name_label)
            description_label = QtWidgets.QLabel(description)
            description_label.setObjectName("tile_copy")
            description_label.setWordWrap(True)
            card_layout.addWidget(description_label)
            card_layout.addStretch()
            features.addWidget(card, 1)
        layout.addLayout(features)

        status_card = QtWidgets.QFrame()
        status_card.setObjectName("surface")
        status_layout = QtWidgets.QHBoxLayout(status_card)
        status_layout.setContentsMargins(17, 14, 17, 14)
        status_layout.setSpacing(12)
        status_text_layout = QtWidgets.QVBoxLayout()
        status_text_layout.setSpacing(4)
        status_title = QtWidgets.QLabel("Project status")
        status_title.setObjectName("tile_title")
        status_text_layout.addWidget(status_title)
        status_copy = QtWidgets.QLabel("Prototype • local database")
        status_copy.setObjectName("tile_copy")
        status_text_layout.addWidget(status_copy)
        status_layout.addLayout(status_text_layout)
        status_layout.addStretch()
        status = QtWidgets.QLabel("EARLY VERSION")
        status.setObjectName("status")
        status_layout.addWidget(status)
        layout.addWidget(status_card)
        layout.addStretch()