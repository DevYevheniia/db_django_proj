from pathlib import Path

# settings.py — мозок проекту. Тут живуть всі налаштування: база даних,
# встановлені додатки, секретний ключ, мова, часовий пояс.
# Системна логіка — вся інфраструктура конфігурується тут.



# Блок 1 — Шляхи
BASE_DIR = Path(__file__).resolve().parent.parent
# __file__ — це сам файл settings.py. .resolve() — перетворює відносний шлях на абсолютний. .parent.parent — піднімається на два рівні вгору.
# Тобто: settings.py → db_django_proj/ → db_django_proj/ — і ми отримуємо корінь проекту.
# Навіщо: всі інші шляхи в проекті будуються відносно BASE_DIR. Це гарантує що проект працює на будь-якій машині незалежно від того де він лежить.


# Блок 2 — Безпека
SECRET_KEY = 'django-insecure-xyh-is4^9$4+o*ts%$w*_jbk=)0jkl0kk7mka+m20p$6uus2q_'
DEBUG = True
ALLOWED_HOSTS = []
# SECRET_KEY — використовується для підпису сесій, CSRF токенів, паролів. Якщо зловмисник отримає цей ключ — він може підробити будь-який запит від імені будь-якого користувача. Це як майстер-ключ від усього будинку.
# DEBUG = True — в режимі дебагу Django показує повний traceback помилки прямо в браузері. Включаючи структуру бази даних, змінні середовища, шляхи файлів. На production це катастрофа.
# ALLOWED_HOSTS = [] — порожній список означає що в debug режимі Django відповідає на будь-який домен. На production сервері без правильного налаштування — вразливість.
# python# settings.py
# from dotenv import load_dotenv

# Ми вже обговорювали — це перше що треба виправити. Зроби це прямо зараз:
# import os
#
# load_dotenv()
#
# SECRET_KEY = os.getenv('SECRET_KEY')
# DEBUG = os.getenv('DEBUG') == 'True'
# bash# .env файл
# SECRET_KEY=django-insecure-xyh-is4^9$4+o*ts%$w*_jbk=)0jkl0kk7mka+m20p$6uus2q_
# DEBUG=True


# Блок 3 — INSTALLED_APPS
INSTALLED_APPS = [
    'django.contrib.admin',      # готова адмін-панель
    'django.contrib.auth',       # система авторизації
    'django.contrib.contenttypes', # система типів контенту
    'django.contrib.sessions',   # сесії користувачів
    'django.contrib.messages',   # flash-повідомлення
    'django.contrib.staticfiles', # CSS, JS, зображення
    'demo_app.apps.DemoAppConfig',# потрібно додати після створення нової app, назва DemoAppConfig лежить в apps.py
    'polls.apps.PollsConfig', # ./manage.py startapp polls - теж нова app як і demo_app.
    'books.apps.BooksConfig', # ./manage.py startapp books - теж саме що і polls, demo_app

    # Обов'язково після створення зробити ./manage.py makemigrations
    #
]
# Бізнес-логіка: кожен рядок — це готовий модуль функціональності. auth дає тобі реєстрацію, логін, ролі користувачів безкоштовно з коробки. На Flask ти б писала це сама.
# Логіка даних: кожен додаток зі списку створює свої таблиці в базі даних. Саме тому після створення проекту одразу потрібна команда migrate.


# Блок 4 — MIDDLEWARE
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
# **Аналогія:** це як контрольно-пропускні пункти на заводі. Кожен HTTP запит проходить через **весь список зверху вниз** перш ніж потрапити до твого коду. І назад — знизу вгору.
# ```
# Запит → Security → Sessions → Common → CSRF → Auth → Messages → XFrame → View
# Відповідь ← Security ← Sessions ← Common ← CSRF ← Auth ← Messages ← XFrame ←
# Системна логіка кожного:
# SecurityMiddleware — HTTPS заголовки, захист від атак.
# SessionMiddleware — відстежує користувача між запитами.
# CsrfViewMiddleware — захист від підробки форм.
# AuthenticationMiddleware — прикріплює об'єкт користувача до кожного запиту.
# Важливо: порядок має значення. SessionMiddleware обов'язково вище за AuthenticationMiddleware — бо Auth залежить від Sessions.




# Блок 5 — URLs та Templates
ROOT_URLCONF = 'db_django_proj.urls'
    # Каже Django де шукати головний файл маршрутизації. Точка входу для всіх URL.

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',   # Це вибір рушія шаблонів. Django підтримує кілька рушіїв — за замовчуванням свій власний. Альтернатива — Jinja2 (більш потужний, але складніший).
                                                                        # Аналогія: це як вибір мови для документів — Word або Google Docs. Обидва працюють, але мають різний синтаксис.
        'DIRS': [],
                # Список папок де Django шукає глобальні шаблони. Зараз порожній.
                # В реальному проекті сюди додають:
                # python'DIRS': [BASE_DIR / 'templates'],
                # Це папка для шаблонів які належать всьому проекту — базовий base.html, сторінка 404, email шаблони.
        'APP_DIRS': True,
                # Каже Django **автоматично** шукати шаблони в папці `templates/` всередині кожного додатку.
                # ```
                # books/
                # └── templates/
                #     └── books/
                #         └── book_list.html  ← Django знайде автоматично
                # Важливо: не можна використовувати APP_DIRS: True разом з кастомним loaders в OPTIONS одночасно.
                # # викличе помилку:
                # 'APP_DIRS': True,
                # 'OPTIONS': {
                #     'loaders': [...]  # кастомний завантажувач шаблонів
                # }
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
            'string_if_invalid': 'INVALID: %s',  # ← окремий ключ в OPTIONS потрібний для визначеня помилок в дурацьких html
        },
                # 'OPTIONS' Це функції які автоматично додають дані в кожен шаблон без твого втручання.
                # Аналогія: як офіціант який автоматично приносить хліб і воду до будь-якого замовлення — не треба просити щоразу.
                # Кожен процесор:
                # request — додає об'єкт request в шаблон. Можеш використовувати {{ request.user }} в будь-якому HTML.
                # auth — додає {{ user }} і {{ perms }}. Завдяки цьому в шаблоні можна писати:
                # html{% if user.is_authenticated %}
                #     Привіт, {{ user.username }}!
                # {% endif %}
                # messages — додає {{ messages }}. Це flash-повідомлення — "Збережено успішно!", "Помилка!" які зникають після показу.
    },
]
                # Загальне:
                # Запит приходить
                # ↓
                # context_processors додають request, user, messages автоматично
                # ↓
                # view додає свої дані (books, demo_model)
                # ↓
                # все разом передається в шаблон
                # ↓
                # BACKEND рендерить HTML
                # ↓
                # якщо змінна не знайдена → string_if_invalid показує помилку
                # Головний принцип: context_processors — це невидима інфраструктура. якщо зламається  то зламається багато речей одночасно і не одразу зрозуміло чому. + адмін-панель перестане розпізнавати користувача, система прав доступу зламається, кнопки які мають бачити тільки адміни — побачать всі.

WSGI_APPLICATION = 'db_django_proj.wsgi.application'
    # Логіка представлення:
    # APP_DIRS: True означає що Django автоматично шукає HTML шаблони в папці templates/
    # всередині кожного додатку.
    # DIRS: [] — додаткові папки для пошуку шаблонів, поки порожньо.


# Блок 6 — База даних
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
    # Логіка даних: зараз використовується SQLite — це файлова база даних,
    # ідеальна для розробки. Весь файл db.sqlite3 — це і є вся твоя база.
    # На production замінюється на PostgreSQL просто зміною ENGINE і додаванням параметрів підключення.


# Блок 7 — Паролі
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'}, # пароль ≠ імені
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'}, # мінімум 8 символів
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'}, # не "password123"
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'}, # не лише цифри
]
    # Бізнес-логіка: це правила предметної області для безпеки паролів.
    # Django перевіряє їх автоматично при реєстрації користувача.
    # Validators — це найнижчий рівень захисту.
    # Потрібно ще:
    # ізоляція
    # багаторівневий захист
    # мінімізація поверхні атаки


# Блок 8 — Інтернаціоналізація
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True # Відповідає за переклад тексту (Internationalization)
USE_TZ = True
USE_L10N = True # Відповідає за форматування чисел, дат та часу відповідно до регіону (Localization).
    # USE_TZ = True — всі дати зберігаються в UTC в базі даних і конвертуються
    # для користувача. Критично важливо для міжнародних проектів.
    # Якщо вимкнути — отримаєш хаос з часовими поясами.


STATIC_URL = 'static/'
    # Що це: це URL-префікс через який браузер запитує статичні файли.
    # Коли браузер бачить в HTML:
    # html<link href="/static/css/style.css">
    # ```
    # Django знає — "все що починається з `/static/` — це не view, це файл, віддай його напряму".
    #
    # **Три типи файлів які тут живуть:**
    # - CSS — стилі
    # - JavaScript — логіка на фронті
    # - Зображення — логотипи, іконки
    #
    # **Логіка представлення:** статика не проходить через Middleware і Views — вона віддається напряму. Це шви
