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

        # The slider uses hundredths of a degree to display decimal temperatures.
        self.left_slider = QSlider(Qt.Orientation.Vertical, self)
        self.left_slider.setGeometry(47, 82, 30, 170)
        self.left_slider.setRange(0, 20000)
        self.left_slider.setSingleStep(100)
        self.left_slider.setPageStep(1000)
        self.left_slider.setValue(20000)
        self.right_slider = QSlider(Qt.Orientation.Vertical, self)
        self.right_slider.setGeometry(583, 82, 30, 170)
        self.right_slider.setRange(0, 20000)
        self.right_slider.setSingleStep(100)
        self.right_slider.setPageStep(1000)
        self.right_slider.setValue(0)

        self.left_temp_label = QLabel(self)
        self.left_temp_label.setGeometry(80, 255, 165, 30)
        self.left_temp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right_temp_label = QLabel(self)
        self.right_temp_label.setGeometry(415, 255, 165, 30)
        self.right_temp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.time_label = QLabel("Time: 0.0 s", self)
        self.time_label.setGeometry(20, 412, 620, 30)
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)
        self.update_display()

    def left_temperature_changed(self, value):
        self.left_temperature = value / 100
        self.update_display()

    def right_temperature_changed(self, value):
        self.right_temperature = value / 100
        self.update_display()

    def update_display(self):
        self.left_temp_label.setText(f"T1 = {self.left_temperature:.2f} °C")
        self.right_temp_label.setText(f"T2 = {self.right_temperature:.2f} °C")
        left_red = int(255 * self.left_temperature / 200)
        right_red = int(255 * self.right_temperature / 200)
        self.left_body_color.setStyleSheet(f"background-color: rgb({left_red}, 0, 0);")
        self.right_body_color.setStyleSheet(f"background-color: rgb({right_red}, 0, 0);")
        self.time_label.setText(f"Time: {self.time:.1f} s")



if __name__ == "__main__":
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()
