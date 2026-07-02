import sys
import math
import ctypes
import pyautogui

pyautogui.FAILSAFE = False
from PySide6.QtCore  import Qt,QTimer
from PySide6.QtGui import QColor, QPainter, QPen, QBrush
from PySide6.QtWidgets import  (
    QApplication,
    QWidget,
    QPushButton,
    QLabel,
    QVBoxLayout,
)


ES_CONTINUOUS =0X80000000
ES_SYSTEM_REQUIRED = 0X00000001
ES_DISPLAY_REQUIRED =0X00000002

class CircleWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.ui_angle = 0
        self.mouse_angle = 0
        self.running = False

        self.ui_timer = QTimer()
        self.ui_timer.timeout.connect(self.update_ui)

        self.mouse_timer = QTimer()
        self.mouse_timer.timeout.connect(self.mov_mouse_orbit)

        self.setFixedSize(160, 160)


    def start(self):
        self.running = True 
        self.ui_angle = 0

        try:
            ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
            )
        except Exception:
            pass 

        self.ui_timer.start(15)


    def stop(self):
        self.running = False
        self.ui_timer.stop()
        self.mouse_timer.stop()
        self.ui_angle = 0
        self.mouse_angle = 0

        try:
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        except Exception:
            pass
        self.update()

    def update_ui(self):
        if not self.running:
            return
        
        self.ui_angle += 2

        if self.ui_angle >=360:
            self.ui_angle = 0
            self.ui_timer.stop()

            self.start_x, self.start_y = pyautogui.position()
            self.mouse_angle =0 
            self.mouse_timer.start(10)

        self.update()

    def mov_mouse_orbit(self):
        if not self.running:
            return
        
        radius = 30 
        rad = math.radians(self.mouse_angle)

        x = self.start_x + int(radius * math.cos(rad))
        y = self.start_y + int(radius * math.sin(rad))

        pyautogui.moveTo(x,y, _pause=False)
        self.mouse_angle += 12

        if self.mouse_angle >=360:
            self.mouse_timer.stop()
            pyautogui.moveTo(self.start_x,self.start_y,_pause=False)


            pyautogui.press('f15')

            self.ui_timer.start(15)

        self.update()

    def paintEvent(self, event):
        painter =QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        center_x = self.width() / 2
        center_y = self.height() / 2
        radius = 45

        pen = QPen(QColor("#2A2F3A"),3)
        painter.setPen(pen)
        painter.drawEllipse(
            int(center_x - radius),
            int(center_y - radius),
            radius * 2,
            radius * 2,

        )

        if self.mouse_timer.isActive():
            angle_rad = math.radians(self.mouse_angle)
            dot_color = QColor("#EF4444")
        else:
            angle_rad = math.radians(self.ui_angle)
            dot_color = QColor("#4f8cff")

        dot_x = center_x + radius * math.cos(angle_rad)
        dot_y = center_y + radius * math.sin(angle_rad)

        painter.setBrush(QBrush(dot_color))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(int(dot_x - 5), int(dot_y -5), 10, 10)

        glow_color =QColor(dot_color.red(), dot_color.green(), dot_color.blue(),60)
        painter.setBrush(QBrush(glow_color))
        painter.drawEllipse(int(dot_x - 10), int(dot_y - 10), 20,20)



class MouseMover(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mouse Mover")
        self.setFixedSize(220,300)

        self.setStyleSheet("""
            QWidget{
               background-color:#0B1220;
               color:white;
               font-family:segoe UI;           
            }
            QPushButton {
                 border:none;
                 border-radius: 10px;
                 padding: 10px;
                 font-weight: bold;
                                     }
            QPushButton#startBtn { background-color: #2563EB;}
            QPushButton#startBtn:hover{ background-color: #1D4ED8; }
            QPushButton#stopBtn { background-color: #DC2626}
            QPushButton#stopBtn:hover{ background-color: #B91c1c; }
        """)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("Mouse Mover")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size:14px; color: #9CA3AF;")

        self.circle = CircleWidget()

        self.status = QLabel("Stopped")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status.setStyleSheet("color: #EF4444; font-size: 12px;")

        start_btn = QPushButton("Start")
        start_btn.setObjectName("startBtn")
        start_btn.clicked.connect(self.start)

        stop_btn = QPushButton("Stop")
        stop_btn.setObjectName("stopBtn")
        stop_btn.clicked.connect(self.stop)

        layout.addWidget(title)
        layout.addSpacing(10)
        layout.addWidget(self.circle)
        layout.addSpacing(10)
        layout.addWidget(self.status)
        layout.addSpacing(10)
        layout.addWidget(start_btn)
        layout.addWidget(stop_btn)

        self.setLayout(layout)

    def start(self):
        self.circle.start()
        self.status.setText("running")
        self.status.setStyleSheet("color: #10B981; font-size:12px;")

    def stop(self):
        self.circle.stop()
        self.status.setText("stopped")
        self.status.setStyleSheet("color:#EF4444; font-size:12px")

    def closeEvent(self,event):
        self.circle.stop()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MouseMover()
    window.show()
    sys.exit(app.exec())