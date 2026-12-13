import json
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

window.resize(800,500)
window.setWindowTitle('Фильмы')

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

window.setStyleSheet("""
    QWidget {
        background-color: #f8f9fa;
        color: #1f2937;
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 20px;
    }

    QTextEdit, QListWidget, QLineEdit {
        background-color: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 6px;
        padding: 6px 8px;
        selection-background-color: #dbeafe;
        selection-color: #111827;
    }

    QTextEdit:focus, QListWidget:focus, QLineEdit:focus {
        border: 1px solid #9ca3af;
    }

    QListWidget::item {
        padding: 5px 6px;
        border-radius: 4px;
    }

    QListWidget::item:hover {
        background-color: #f3f4f6;
    }

    QListWidget::item:selected {
        background-color: #e5e7eb;
        color: #111827;
    }

    QPushButton {
        background-color: #ffffff;
        border: 1px solid #d1d5db;
        border-radius: 6px;
        padding: 6px 10px;
        color: #1f2937;
    }

    QPushButton:hover {
        background-color: #f3f4f6;
        border-color: #9ca3af;
    }

    QPushButton:pressed {
        background-color: #e5e7eb;
    }
""")

# Функционал приложения
def update_film():
    file = open('films.json', 'w', encoding='utf-8')
    json.dump(films, file, ensure_ascii=False)

def show_film():
    film = film_list.selectedItems()[0].text()
    description_field.setText(films[film]['описание'])
    genre_list.clear()
    genre_list.addItems(films[film]['жанры'])

def add_film():
    film, ok = QInputDialog().getText(window, 'Добавить фильм', 'Название фильма:')
    if film:
        films[film] = {'описание':'', 'жанры':[]}
        film_list.addItem(film)
        update_film()

def update_description():
    if film_list.selectedItems():
        film = film_list.selectedItems()[0].text()
        films[film]['описание'] = description_field.toPlainText()
        update_film()

def del_film():
    if film_list.selectedItems():
        film = film_list.selectedItems()[0].text()
        del films[film]
        film_list.clear()
        genre_list.clear()
        description_field.clear()
        film_list.addItems(films)
        update_film()

def add_genre():
    if film_list.selectedItems():
        film = film_list.selectedItems()[0].text()
        genre = search_field.text()
        if genre:
            films[film]['жанры'].append(genre)
            genre_list.addItem(genre)
            search_field.clear()
            update_film()

def del_genre():
    if film_list.selectedItems() and genre_list.selectedItems():
        film = film_list.selectedItems()[0].text()
        genre = genre_list.selectedItems()[0].text()
        films[film]['жанры'].remove(genre)
        genre_list.clear()
        genre_list.addItems(films[film]['жанры'])
        update_film()

def search():
    genre = search_field.text()
    if search_btn.text() == 'Поиск':
        filtred_films = {}

        for film in films:
            if genre in films[film]['жанры']:
                filtred_films[film] = films[film]

        film_list.clear()
        genre_list.clear()
        description_field.clear()
        search_field.clear()

        film_list.addItems(filtred_films)
        search_btn.setText('Сброс')
    else:
        film_list.clear()
        genre_list.clear()
        description_field.clear()
        search_field.clear()
        film_list.addItems(films)
        search_btn.setText('Поиск')


# Подписки на события
film_list.itemClicked.connect(show_film)
add_film_btn.clicked.connect(add_film)
del_film_btn.clicked.connect(del_film)
description_field.textChanged.connect(update_description)
add_genre_btn.clicked.connect(add_genre)
del_genre_btn.clicked.connect(del_genre)
search_btn.clicked.connect(search)

# Запуск приложения
file = open('films.json', 'r', encoding='utf-8')
films = json.load(file)

film_list.addItems(films)

window.show()
app.exec()
