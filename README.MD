База данных
Создана база данных из трёх сущностей

User
id (int:11)
login (varchar:12)
password
role можно выбрать только из трёх вариатов:
'Пользователь',
'Администратор',
'Специалист'
Task
Category
Структура проекта
HelpDesk/
|-- Connection/
|   |--connect.py               # Поделючение к Базе Данных MySQL
|-- Controllers/
|   |--UserControiller.py       # Котероллер для работы с пользователями       
|   |--CategoryController.py    # Котероллер для работы с категориями       
|   |--TaskController.py        # Котероллер для работы с заявками
|-- Models/
|   |--Base.py                  # Базовый родительский класс для всех моделей       
|   |--User.py                  # Класс пользователей       
|   |--Task.py                  # Класс заявок       
|   |--Category.py              # Класс категорий заявок
...
       
Код в соотвесвии со структурой
Технологии
Python - основной язык программирования
Peewee - ORM для подключения к БД
MySQL - ситема управления базами данных
PyMySQL - библиотека для подключения к MySQL
bcrypt - библиотека для хешироваания паролей
Модели
User (Пользователи)
id - первичный ключ
login - логин уникальный, максимум 12 символов
password - хешированный пароль
role - роль пользователя:
'Пользователь',
'Администратор',
'Специалист'
is_active - при создании True, Альтернатива удаления
fullname - полное имя пользователя, максимум 150 символов
Task (Заявки)
...

Category (категорий)
...

KnowledgeBase (База Знаний)
id - первичный ключ
query - запрос пользователя в виде хэша
response - ответ на вопрос
text_query - текст вопроса для теста
Контроллеры
За работу с пользователями отвечает Controllers/UserController.py

# регистрация пользователя
from Controllers.UserController import UserController
UserController.registration(
        login='user',
        password='user'
    )
# вывод списка пользователей из БД
for row in UserController.get():
    print(row.id, row.login, row.password, row.role, row.is_active, row.fullname)

# аутентификация пользователя
UserController.auth('user','user')
За работу с Базой Знаний отвечает Controllers/KnowledgeBaseController.py

# вывод записей отвечает метод get()
from Controllers.KnowledgeBaseController import KnowledgeBaseController
for row in KnowledgeBaseController.get():
    print(
           row.id,
           row.query,
           row.response,
           row.text_query,
        )
# Удаление записей выполняет метод delete(id) оп id записи
KnowledgeBaseController.delete(9)
# Создание записи, создаётся хэш аргумента text_query, выполняется поиск этого хэша в тадлице
# если не найден то добавляется запись с новыми text_query и response, иначе пропуск
KnowledgeBaseController.add(
        text_query='Что такое файл ',
        response='это именованная область диска'
    )
Уставка
Все библиотеки указаны в файле requirements.txt
Полключение к БД в Connection/connect.py
Создать таблицы в БД с помощью консоли:
python Models/create_table.py