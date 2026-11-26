from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PySide6.QtWidgets import QSlider, QDoubleSpinBox
from PySide6.QtCore import Qt
from Body import Body


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.left_temperature = 200.0
        self.right_temperature = 0.0
        self.time = 0.0
        self.dt = 0.1
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer - Simulation")
        self.setFixedSize(660, 460)
        self.title = QLabel("HEAT CONDUCTION", self)
        self.title.setGeometry(20, 10, 620, 35)
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_name = QLabel("Body 1", self)
        self.left_name.setGeometry(95, 54, 135, 25)
        self.left_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right_name = QLabel("Body 2", self)
        self.right_name.setGeometry(430, 54, 135, 25)
        self.right_name.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # A gray connector represents the thermal link between the bodies.
        self.connector = QLabel(self)
        self.connector.setGeometry(230, 155, 200, 26)
        self.connector.setStyleSheet("background-color: #8e99a6;")

        self.left_body_color = QLabel(self)
        self.left_body_color.setGeometry(95, 82, 135, 170)
        self.right_body_color = QLabel(self)
        self.right_body_color.setGeometry(430, 82, 135, 170)
        self.left_body_color.setStyleSheet("background-color: red;")
        self.right_body_color.setStyleSheet("background-color: black;")

        self.time_label = QLabel("Time: 0.0 s", self)
        self.time_label.setGeometry(20, 412, 620, 30)
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)



if __name__ == "__main__":
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()
