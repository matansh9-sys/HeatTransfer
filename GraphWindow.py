from PySide6.QtWidgets import QWidget, QLabel, QComboBox, QPushButton
from PySide6.QtGui import QPixmap
import matplotlib.pyplot as plt
import os


class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.fig, self.ax = plt.subplots(1, 1, figsize=(5.6, 3.8), dpi=100)
        # Close the separate Matplotlib window; keep its Figure for the QLabel.
        plt.close(self.fig)
        self.setupUI()
        self.clear_graph()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer - Graphs")
        self.setFixedSize(765, 455)
        self.setStyleSheet("""
            QWidget { background-color: #edf1f6; color: #203247; font-size: 13px; }
            QComboBox, QPushButton { background-color: white; padding: 5px; }
        """)
        self.graph_label = QLabel(self)
        self.graph_label.setGeometry(10, 10, 560, 380)
        self.body_label = QLabel("Temperature history", self)
        self.body_label.setGeometry(585, 20, 170, 30)
        self.body_choice = QComboBox(self)
        self.body_choice.setGeometry(585, 54, 170, 32)
        self.body_choice.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw", self)
        self.draw_button.setGeometry(585, 100, 170, 36)
        self.draw_button.clicked.connect(self.draw_graph)
        self.clear_button = QPushButton("Clear", self)
        self.clear_button.setGeometry(585, 146, 170, 36)
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button = QPushButton("Export to CSV", self)
        self.export_button.setGeometry(585, 192, 170, 36)
        self.export_button.clicked.connect(self.export_csv)
        self.status_label = QLabel("Run a simulation before drawing.", self)
        self.status_label.setGeometry(15, 395, 735, 45)
        self.status_label.setWordWrap(True)

    def draw_graph(self):
        if len(self.main_window.time_history) == 0:
            self.status_label.setText("No simulation data yet.")
            return
        if self.body_choice.currentText() == "Body 1":
            self.ax.plot(self.main_window.time_history,
                         self.main_window.body1_temp_history,
                         color="red", label="Body 1")
        else:
            self.ax.plot(self.main_window.time_history,
                         self.main_window.body2_temp_history,
                         color="blue", label="Body 2")
        self.ax.legend()
        self.show_graph()
        self.status_label.setText("Curve added. Select another body or click Clear.")

    def clear_graph(self):
        self.ax.clear()
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Temperature [°C]")
        self.ax.set_title("Heat conduction between two bodies")
        self.show_graph()
        self.status_label.setText("Graph cleared. Simulation data is unchanged.")

    def show_graph(self):
        # Save the graph as an image and show it inside the Qt window.
        self.fig.savefig("heat_transfer_graph.png")
        self.graph_label.setPixmap(QPixmap("heat_transfer_graph.png"))

    def export_csv(self):
        if len(self.main_window.time_history) == 0:
            self.status_label.setText("No simulation data to export.")
            return
        try:
            with open("heat_transfer_results.csv", "w") as file:
                file.write("Time [s],Temperature 1 [C],Temperature 2 [C]\n")
                for i in range(len(self.main_window.time_history)):
                    time = self.main_window.time_history[i]
                    temperature1 = self.main_window.body1_temp_history[i]
                    temperature2 = self.main_window.body2_temp_history[i]
                    file.write(f"{time:.3f},{temperature1:.6f},{temperature2:.6f}\n")
        except OSError:
            self.status_label.setText("Cannot save the CSV. Close it in Excel and try again.")
            return
        # This is the Windows file-opening method shown in Lesson 4.
        try:
            os.startfile("heat_transfer_results.csv")
            self.status_label.setText("CSV saved and opened with the default application.")
        except (AttributeError, OSError):
            self.status_label.setText("CSV saved as heat_transfer_results.csv. Open it manually.")
