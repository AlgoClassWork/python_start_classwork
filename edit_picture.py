import os
import PyQt5
pyqt_path = os.path.dirname(PyQt5.__file__)
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.join(pyqt_path, "Qt5", "plugins", "platforms")

# Импорты 
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QListWidget, QLabel,
    )

# Создание приложение
app = QApplication([])
window = QWidget()
window.setWindowTitle('Редактор изображений')
window.resize(800, 500)

# Запуск приложения
window.show()
app.exec()
