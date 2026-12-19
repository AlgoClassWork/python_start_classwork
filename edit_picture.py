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

# Элементы интерфейса
folder_btn = QPushButton('Папка')
files_list = QListWidget()

image_lable= QLabel('Здесь будет картинка!')
left_btn = QPushButton('Лево')
right_btn = QPushButton('Право')
mirror_btn = QPushButton('Зеркало')
sharp_btn = QPushButton('Резкость')
gray_btn = QPushButton('Ч/Б')

# Разметка интерфейса
main_line = QHBoxLayout()
left_line = QVBoxLayout()
right_line = QVBoxLayout()
btn_line = QHBoxLayout()

left_line.addWidget(folder_btn)
left_line.addWidget(files_list)

right_line.addWidget(image_lable)

btn_line.addWidget(left_btn)
btn_line.addWidget(right_btn)
btn_line.addWidget(mirror_btn)
btn_line.addWidget(sharp_btn)
btn_line.addWidget(gray_btn)

right_line.addLayout(btn_line)
main_line.addLayout(left_line)
main_line.addLayout(right_line)

window.setLayout(main_line)
# Запуск приложения
window.show()
app.exec()
