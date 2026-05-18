import os
import sys
# Input QT platform plugin path here (empty string means use default path) (remember to add \PyQt5\Qt5\plugins\platforms at the end)
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = r''

from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

class CoordPicker(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Python Canvas Coordinate Picker")
        self.layout = QVBoxLayout(self)
        
        # Input image path here (must be in PNG form)
        img_path = r""

        print(f"Image path: {img_path}")
        print(f"File exists: {os.path.exists(img_path)}")
        
        self.pixmap = QPixmap(img_path)
        print(f"Image loaded successfully: {not self.pixmap.isNull()}")

        self.label = QLabel()
        self.label.setPixmap(self.pixmap)
        self.label.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.label)
        
        self.resize(self.pixmap.width(), self.pixmap.height())

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            # Calculate relative coordinates of the image label
            x = event.pos().x() - self.label.pos().x()
            y = event.pos().y() - self.label.pos().y()
            print(f"Canvas Coordinates X: {x}, Y: {y}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = CoordPicker()
    win.show()
    sys.exit(app.exec_())
