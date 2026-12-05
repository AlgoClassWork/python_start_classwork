import os
import PyQt5
# Чтобы работал PyQt5
pyqt_path = os.path.dirname(PyQt5.__file__)
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.join(pyqt_path, "Qt5", "plugins", "platforms")


from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QVBoxLayout, QHBoxLayout,
    QTextEdit, QListWidget,
    QPushButton, QLineEdit,
    QInputDialog
)

# Создание интерфейса
app = QApplication([])
window = QWidget()

description_field = QTextEdit()

film_list = QListWidget()
add_film_btn = QPushButton('Добавить фильм')
del_film_btn = QPushButton('Удалить фильм')

genre_list = QListWidget()
add_genre_btn = QPushButton('Добавить жанр')
del_genre_btn = QPushButton('Удалить жанр')

search_field = QLineEdit()
search_btn = QPushButton('Поиск')

# Запуск приложения
window.show()
app.exec()
