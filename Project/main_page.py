import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QSizePolicy, QStackedWidget
)
from styles import *
from Pages.home_page import HomePage
from Pages.production_page import ProductionPage
from Pages.tf_management_page import TFManagementPage
from Pages.production_data_page import ProductionDataPage


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cutting Machine - Home Page")
        self.setStyleSheet(MAIN_WINDOW_STYLE)

        main_layout = QVBoxLayout(self)

        # -------------------------
        # Top Bar
        # -------------------------
        topbar = QWidget()
        topbar.setStyleSheet(TOPBAR_STYLE)
        topbar.setFixedHeight(80)
        topbar_layout = QHBoxLayout(topbar)

        # Stacked Widget for pages
        self.stack = QStackedWidget()
        self.pages = {
            "Home": HomePage(),
            "Production": ProductionPage(),
            "TF Management": TFManagementPage(),
            "Production Data": ProductionDataPage()
        }

        for page in self.pages.values():
            self.stack.addWidget(page)

        # Default page: Home
        self.stack.setCurrentWidget(self.pages["Home"])

        # -------------------------
        # Top bar buttons with active state
        # -------------------------
        self.top_buttons = {}
        for name in ["Home", "Production", "TF Management", "Production Data"]:
            btn = QPushButton(name)
            btn.setFixedHeight(60)
            btn.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
            btn.setStyleSheet(TOPBAR_BUTTON_STYLE)
            topbar_layout.addWidget(btn)
            self.top_buttons[name] = btn

            # Connect with lambda capturing current name
            btn.clicked.connect(lambda checked, n=name: self.activate_top_button(n))
        self.activate_top_button("Home")

        main_layout.addWidget(topbar)

        # -------------------------
        # Content Layout (Sidebar + Stack)
        # -------------------------
        content_layout = QHBoxLayout()

        # Sidebar
        sidebar = QWidget()
        sidebar.setStyleSheet(SIDEBAR_STYLE)
        sidebar.setFixedWidth(180)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setSpacing(10)
        sidebar_layout.setContentsMargins(10, 10, 10, 10)

        # -------------------------
        # Sidebar Buttons Logic
        # -------------------------
        self.sidebar_buttons = {}
        for name, color in SIDEBAR_BUTTON_COLORS.items():
            btn = QPushButton(name)
            btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
            btn.setStyleSheet(SIDEBAR_BUTTON_STYLE.format(bg=color))
            sidebar_layout.addWidget(btn)
            self.sidebar_buttons[name] = btn

        # -------------------------
        # Initial Button States
        # -------------------------
        for name, btn in self.sidebar_buttons.items():
            if name not in ["Restore", "Rest"]:
                btn.setDisabled(True)
                btn.setStyleSheet(SIDEBAR_BUTTON_STYLE.format(bg="#A0A0A0"))

        # -------------------------
        # Enable all buttons after clicking Restore or Rest
        # -------------------------
        def enable_all_buttons():
            for name, btn in self.sidebar_buttons.items():
                btn.setDisabled(False)
                btn.setStyleSheet(SIDEBAR_BUTTON_STYLE.format(bg=SIDEBAR_BUTTON_COLORS[name]))

        self.sidebar_buttons["Restore"].clicked.connect(enable_all_buttons)
        self.sidebar_buttons["Rest"].clicked.connect(enable_all_buttons)

        content_layout.addWidget(sidebar, 0)
        content_layout.addWidget(self.stack, 1)

        main_layout.addLayout(content_layout)

    # -------------------------
    # Method to handle top bar active button
    # -------------------------
    def activate_top_button(self, name):
        for bname, b in self.top_buttons.items():
            if bname == name:
                b.setStyleSheet(TOPBAR_BUTTON_ACTIVE_STYLE)
            else:
                b.setStyleSheet(TOPBAR_BUTTON_STYLE)
        self.stack.setCurrentWidget(self.pages[name])


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.showMaximized()
    sys.exit(app.exec())
