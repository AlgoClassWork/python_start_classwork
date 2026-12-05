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

# Разметка интерфейса
main_line = QHBoxLayout()
list_line = QVBoxLayout()
list_btn_line1 = QHBoxLayout()
list_btn_line2 = QHBoxLayout()

main_line.addWidget(description_field)

main_line.addLayout(list_line)
list_line.addWidget(film_list)
list_line.addLayout(list_btn_line1)
list_btn_line1.addWidget(add_film_btn)
list_btn_line1.addWidget(del_film_btn)

list_line.addWidget(genre_list)
list_line.addWidget(search_field)
list_line.addLayout(list_btn_line2)
list_btn_line2.addWidget(add_genre_btn)
list_btn_line2.addWidget(del_genre_btn)
list_line.addWidget(search_btn)

window.setLayout(main_line)

# Запуск приложения
window.show()
app.exec()
