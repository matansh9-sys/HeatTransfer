from pathlib import Path

from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PySide6.QtWidgets import QSlider, QDoubleSpinBox
from PySide6.QtCore import Qt, QTimer
from Body import Body
from GraphWindow import GraphWindow
from About import AboutWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.left_temperature = 200.0
        self.right_temperature = 0.0
        self.time = 0.0
        self.dt = 0.1
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)
        self.setupUI()
        self.graph_window = GraphWindow(self)
        self.about_window = AboutWindow()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer - Simulation")
        self.setFixedSize(660, 460)
        self.title = QLabel("HEAT CONDUCTION", self)
        self.title.setObjectName("simulationTitle")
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
        self.connector.setObjectName("thermalConnector")
        self.connector.setGeometry(230, 155, 200, 26)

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

        self.conductance_label = QLabel("Thermal conductance", self)
        self.conductance_label.setGeometry(242, 78, 176, 24)
        self.conductance_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.conductance_input = QDoubleSpinBox(self)
        self.conductance_input.setGeometry(265, 105, 130, 32)
        self.conductance_input.setDecimals(2)
        self.conductance_input.setRange(0.01, 1000)
        self.conductance_input.setValue(250)
        self.conductance_input.setSuffix(" W/°C")

        self.left_mass_label = QLabel("Mass", self)
        self.left_mass_label.setGeometry(20, 293, 83, 30)
        self.left_mass_input = QDoubleSpinBox(self)
        self.left_mass_input.setGeometry(103, 293, 145, 30)
        self.left_mass_input.setRange(0.1, 100)
        self.left_mass_input.setValue(1)
        self.left_mass_input.setSuffix(" kg")

        self.left_heat_label = QLabel("Specific heat", self)
        self.left_heat_label.setGeometry(20, 332, 83, 30)
        self.left_heat_input = QDoubleSpinBox(self)
        self.left_heat_input.setGeometry(103, 332, 145, 30)
        self.left_heat_input.setRange(10, 10000)
        self.left_heat_input.setValue(1000)
        self.left_heat_input.setSuffix(" J/(kg·°C)")

        self.right_mass_label = QLabel("Mass", self)
        self.right_mass_label.setGeometry(412, 293, 83, 30)
        self.right_mass_input = QDoubleSpinBox(self)
        self.right_mass_input.setGeometry(495, 293, 145, 30)
        self.right_mass_input.setRange(0.1, 100)
        self.right_mass_input.setValue(1)
        self.right_mass_input.setSuffix(" kg")

        self.right_heat_label = QLabel("Specific heat", self)
        self.right_heat_label.setGeometry(412, 332, 83, 30)
        self.right_heat_input = QDoubleSpinBox(self)
        self.right_heat_input.setGeometry(495, 332, 145, 30)
        self.right_heat_input.setRange(10, 10000)
        self.right_heat_input.setValue(1000)
        self.right_heat_input.setSuffix(" J/(kg·°C)")

        self.start_stop_button = QPushButton("Start", self)
        self.start_stop_button.setGeometry(270, 293, 120, 30)
        self.start_stop_button.setCheckable(True)
        self.start_stop_button.toggled.connect(self.start_stop_button_method)

        self.graph_button = QPushButton("Graphs", self)
        self.graph_button.setGeometry(270, 332, 120, 30)
        self.graph_button.clicked.connect(self.open_graph_window)
        self.about_button = QPushButton("About", self)
        self.about_button.setGeometry(270, 371, 120, 30)
        self.about_button.clicked.connect(self.open_about_window)
        self.time_label = QLabel("Time: 0.0 s", self)
        self.time_label.setGeometry(20, 412, 620, 30)
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)
        self.update_display()

    def left_temperature_changed(self, value):
        if not self.start_stop_button.isChecked():
            self.left_temperature = value / 100
            self.update_display()

    def right_temperature_changed(self, value):
        if not self.start_stop_button.isChecked():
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

    def start_stop_button_method(self, checked):
        if checked:
            self.body1 = Body(self.left_mass_input.value(),
                              self.left_heat_input.value(), self.left_temperature)
            self.body2 = Body(self.right_mass_input.value(),
                              self.right_heat_input.value(), self.right_temperature)
            self.conductance = self.conductance_input.value()
            self.time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [self.body1.temperature]
            self.body2_temp_history = [self.body2.temperature]

            # אני מבין שלפתרון הנומרי שעשיתי צריך הסבר, שכן היה לי מאוד קשה לחשוב עליו
            # אז נעזרתי ב-AI כדי להגיע לפתרון. מבחינה נומרית, השתמשתי בשיטת אוילר
            # המפורשת לחישוב שינוי הטמפרטורה של שני הגופים. מכיוון שצעד זמן גדול
            # ביחס לקצב מעבר החום עלול לגרום לחצייה של טמפרטורת שיווי המשקל ולתנודות
            # שאינן פיזיקליות, חילקתי את צעד הזמן למספר צעדי משנה המחושב לפי מקדם
            # מעבר החום וקיבולי החום של הגופים. באופן זה ניתן למנוע את חציית שיווי
            # המשקל מבלי לשנות את קצב עדכון הממשק הגרפי. בנוסף, חישבתי את כמות החום
            # המועברת לשני הגופים לפני עדכון הטמפרטורות שלהם, כדי לשמור על מאזן האנרגיה במערכת.
            # Divide a timer interval into smaller steps if the heat transfer is fast.
            # This prevents a numerical step from overshooting thermal equilibrium.
            capacity1 = self.body1.mass * self.body1.specific_heat
            capacity2 = self.body2.mass * self.body2.specific_heat
            self.steps = int(self.conductance * self.dt * (1 / capacity1 + 1 / capacity2)) + 1
            self.set_inputs_enabled(False)
            self.start_stop_button.setText("Stop")
            self.update_display()
            self.timer.start(100)
        else:
            self.timer.stop()
            self.set_inputs_enabled(True)
            self.start_stop_button.setText("Start")

    def set_inputs_enabled(self, enabled):
        self.left_slider.setEnabled(enabled)
        self.right_slider.setEnabled(enabled)
        self.left_mass_input.setEnabled(enabled)
        self.right_mass_input.setEnabled(enabled)
        self.left_heat_input.setEnabled(enabled)
        self.right_heat_input.setEnabled(enabled)
        self.conductance_input.setEnabled(enabled)

    def timer_method(self):
        step_time = self.dt / self.steps
        for i in range(self.steps):
            temperature1 = self.body1.temperature
            temperature2 = self.body2.temperature
            # Calculate BOTH heat flows using the temperatures before the update.
            heat_flow1 = self.conductance * (temperature2 - temperature1)
            heat_flow2 = self.conductance * (temperature1 - temperature2)
            heat1 = heat_flow1 * step_time
            heat2 = heat_flow2 * step_time
            self.left_temperature = self.body1.add_heat(heat1)
            self.right_temperature = self.body2.add_heat(heat2)

        self.time = self.time + self.dt
        self.time_history.append(self.time)
        self.body1_temp_history.append(self.left_temperature)
        self.body2_temp_history.append(self.right_temperature)

        self.left_slider.setValue(int(round(self.left_temperature * 100)))
        self.right_slider.setValue(int(round(self.right_temperature * 100)))
        self.update_display()

    def open_graph_window(self):
        self.graph_window.show()

    def open_about_window(self):
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def closeEvent(self, event):
        self.timer.stop()
        self.graph_window.close()
        self.about_window.close()


if __name__ == "__main__":
    app = QApplication()
    stylesheet = Path(__file__).with_name("style.qss")
    app.setStyleSheet(stylesheet.read_text(encoding="utf-8"))
    window = HeatTransfer()
    window.show()
    app.exec()
