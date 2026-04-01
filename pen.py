import sys
import time
from pynput import keyboard
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtGui import QPainter, QPen, QColor, QBrush
from PyQt5.QtCore import Qt, pyqtSignal, QObject, QRect


class SignalHelper(QObject):
    toggle_signal = pyqtSignal()
    clear_signal = pyqtSignal()
    size_up_signal = pyqtSignal()
    size_down_signal = pyqtSignal()
    color_signal = pyqtSignal(object)
    exit_signal = pyqtSignal()


class ScreenPen(QWidget):
    def __init__(self):
        super().__init__()
        # 🚀 THE MAGIC FLAG: Qt.WindowDoesNotAcceptFocus
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.X11BypassWindowManagerHint
            | Qt.WindowDoesNotAcceptFocus
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_TransparentForMouseEvents, True)

        self.pen_active = False
        self.lines = []
        self.current_line = []
        self.last_alt_time = 0  # अब हम Alt का टाइम ट्रैक करेंगे
        self.pen_width = 3
        self.current_color = QColor(255, 0, 0)  # Default: Red

        self.signals = SignalHelper()
        self.signals.toggle_signal.connect(self.toggle_mode)
        self.signals.clear_signal.connect(self.clear_screen)
        self.signals.size_up_signal.connect(self.increase_size)
        self.signals.size_down_signal.connect(self.decrease_size)
        self.signals.color_signal.connect(self.change_color)
        self.signals.exit_signal.connect(self.close_app)

        self.listener = keyboard.Listener(on_press=self.on_press)
        self.listener.start()

        # Giant Canvas for Multi-Monitor
        total_rect = QRect()
        for screen in QApplication.screens():
            total_rect = total_rect.united(screen.geometry())

        self.setGeometry(total_rect)
        self.show()

    def on_press(self, key):
        try:
            # 🔥 ALL-ALT LOGIC: Single for Toggle, Double for Clear
            if key == keyboard.Key.alt_l or key == keyboard.Key.alt_r:
                current_time = time.time()
                # 0.4 सेकंड के अंदर दो बार दबाने पर Clear
                if current_time - self.last_alt_time < 0.4:
                    self.signals.clear_signal.emit()
                    self.last_alt_time = 0  # Reset
                else:
                    self.signals.toggle_signal.emit()
                    self.last_alt_time = current_time

            # Size and Color Controls
            elif hasattr(key, "char") and key.char is not None:
                if key.char == "=":
                    self.signals.size_up_signal.emit()
                elif key.char == "-":
                    self.signals.size_down_signal.emit()
                elif key.char.lower() == "r":
                    self.signals.color_signal.emit(QColor(255, 0, 0))
                elif key.char.lower() == "b":
                    self.signals.color_signal.emit(QColor(0, 0, 255))
                elif key.char.lower() == "y":
                    self.signals.color_signal.emit(QColor(255, 255, 0))

            # Exit App (Esc)
            elif key == keyboard.Key.esc:
                self.signals.exit_signal.emit()
        except Exception:
            pass

    def toggle_mode(self):
        self.pen_active = not self.pen_active
        self.setAttribute(Qt.WA_TransparentForMouseEvents, not self.pen_active)
        self.setCursor(Qt.CrossCursor if self.pen_active else Qt.ArrowCursor)
        if self.pen_active:
            self.activateWindow()
            self.raise_()
        self.update()
        print(
            f"Pen: {'ON' if self.pen_active else 'OFF'} | Color: {self.current_color.name()} | Size: {self.pen_width}px"
        )

    def change_color(self, color):
        self.current_color = color
        print(f"Color changed to: {color.name()}")

    def increase_size(self):
        self.pen_width = min(20, self.pen_width + 1)
        self.update()

    def decrease_size(self):
        self.pen_width = max(1, self.pen_width - 1)
        self.update()

    def clear_screen(self):
        self.lines = []
        self.current_line = []
        self.update()
        print("Screen Cleared by Double ALT!")

    def close_app(self):
        self.listener.stop()
        QApplication.quit()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        painter.setRenderHint(QPainter.HighQualityAntialiasing, True)
        painter.setRenderHint(QPainter.SmoothPixmapTransform, True)

        if self.pen_active:
            painter.fillRect(self.rect(), QBrush(QColor(0, 0, 0, 1)))

        for points, color, width in self.lines:
            if len(points) > 1:
                pen = QPen(color, width, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
                painter.setPen(pen)
                painter.drawPolyline(*points)

        if self.current_line and len(self.current_line) > 1:
            pen = QPen(
                self.current_color,
                self.pen_width,
                Qt.SolidLine,
                Qt.RoundCap,
                Qt.RoundJoin,
            )
            painter.setPen(pen)
            painter.drawPolyline(*self.current_line)

    def mousePressEvent(self, event):
        if self.pen_active and event.button() == Qt.LeftButton:
            self.current_line = [event.pos()]
            self.update()

    def mouseMoveEvent(self, event):
        if self.pen_active and (event.buttons() & Qt.LeftButton):
            self.current_line.append(event.pos())
            self.update()

    def mouseReleaseEvent(self, event):
        if self.pen_active and event.button() == Qt.LeftButton:
            if self.current_line:
                self.lines.append(
                    (self.current_line, self.current_color, self.pen_width)
                )
                self.current_line = []
            self.update()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pen = ScreenPen()
    print("🎨 ALL-ALT PEN READY:")
    print("- Single Alt : Toggle Pen")
    print("- Double Alt : Clear Screen")
    print("- R/B/Y      : Colors")
    print("- = / -      : Size")
    print("- Esc        : Exit")
    sys.exit(app.exec_())
