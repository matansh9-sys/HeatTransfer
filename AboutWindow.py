from PySide6.QtWidgets import QWidget, QLabel, QPushButton


class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About - Heat Transfer")
        self.setFixedSize(420, 220)
        self.title = QLabel("Heat Transfer Simulation", self)
        self.title.setGeometry(20, 15, 380, 32)
        self.title.setStyleSheet("font-size: 20px; font-weight: bold;")
        self.info = QLabel("Practical Programming - Afeka\n"
                           "Simulation of heat conduction between two bodies.\n"
                           "Python, PySide6 and Matplotlib.\n"
                           "Version 1.0", self)
        self.info.setGeometry(20, 58, 380, 95)
        self.info.setWordWrap(True)
        self.close_button = QPushButton("Close", self)
        self.close_button.setGeometry(150, 170, 120, 32)
        self.close_button.clicked.connect(self.hide)
