import os

from django.core.wsgi import get_wsgi_application
        # Що це: імпортує фабричну функцію яка створює WSGI-сумісний об'єкт додатку. Це стандартний інтерфейс описаний в PEP 3333 — офіційному стандарті Python для веб-серверів.

        # wsgi.py — інтерфейс для синхронного production сервера (наприклад Nginx + Gunicorn).
        # Це "двері" через які реальний сервер спілкується з Django.

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'db_django_proj.settings')
        # os.environ — словник змінних середовища операційної системи.
        # setdefault — встановлює значення тільки якщо воно ще не встановлено. Не перезаписує існуюче.
        # 'DJANGO_SETTINGS_MODULE' — спеціальна змінна яку Django шукає при старті. Це відповідь на питання "який settings.py використовувати?"
        # 'db_django_proj.settings' — шлях до твого файлу налаштувань у форматі Python-імпорту.
        # Бізнес-логіка: це точка де вирішується яке середовище запускається. Development? Production? Staging? Просто змінюєш цю змінну:
        # python# на production сервері
        # os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'db_django_proj.settings_prod')

application = get_wsgi_application()
        # Що відбувається в цій одній строчці:
        #
        # Django читає DJANGO_SETTINGS_MODULE
        # Завантажує settings.py
        # Ініціалізує всі INSTALLED_APPS
        # Підключає MIDDLEWARE
        # Повертає готовий об'єкт який веб-сервер може викликати
        #
        # Аналогія: це як запустити двигун автомобіля. Одна дія — але всередині відбувається ціла послідовність процесів.

# application(environ, start_response)  # стандарт WSGI
# ```
#
# ---
#
# ### Системна логіка — де це використовується
# ```
# Розробка:     manage.py runserver  (wsgi.py не використовується)
# Production:   Gunicorn → wsgi.py → Django
# ```
#
# Тому в розробці ти ніколи не бачиш цей файл в дії — але без нього реальний деплой неможливий.
#
# ---
#
# ### Зв'язок з іншими файлами
# ```
# settings.py ← wsgi.py знає про нього через DJANGO_SETTINGS_MODULE
# asgi.py     ← брат-близнюк для асинхронного сервера
# manage.py   ← використовує ту ж змінну DJANGO_SETTINGS_MODULE


#############################################
# Питання для роздумів: ти бачиш що setdefault не перезаписує існуюче значення. Як ти думаєш — навіщо це зроблено саме так? В якому сценарії змінна
#
# В реальному проекті завжди є кілька середовищ:
# Development  → settings_dev.py     (DEBUG=True, SQLite)
# Staging      → settings_staging.py (як production але для тестів)
# Production   → settings_prod.py    (DEBUG=False, PostgreSQL)
#
# Сценарій
# Уяви що системний адміністратор налаштовує production сервер. Він заздалегідь прописує в операційній системі:
# bash# на сервері, до запуску Django
# export DJANGO_SETTINGS_MODULE=db_django_proj.settings_prod
# Потім запускається Django і доходить до рядка:
# pythonos.environ.setdefault('DJANGO_SETTINGS_MODULE', 'db_django_proj.settings')
# setdefault бачить — "змінна вже є, значення settings_prod" — і не чіпає її.
# Якби було просто os.environ['DJANGO_SETTINGS_MODULE'] = 'settings' — воно б перезаписало значення адміністратора і запустило б development налаштування на production сервері. Катастрофа.
#
# Простіша аналогія
# setdefault — це як табличка на дверях "якщо немає інших інструкцій — роби ось так". Але якщо інструкція вже є — поважай її.
#
# Головний висновок
# Один маленький метод setdefault замість = — це архітектурне рішення яке дозволяє зовнішньому середовищу керувати поведінкою додатку без зміни коду.
# Це принцип з 12 Factor App — стандарту побудови production додатків.
################################################

# Спочатку закриємо питання про DJANGO_SETTINGS_MODULE
# Ти запитала — коли змінна могла бути встановлена до виконання рядка в коді?
# Три реальних сценарії:

# 1. Системний адміністратор на сервері
# bash# адмін прописує в конфігурації сервера
# export DJANGO_SETTINGS_MODULE=db_django_proj.settings_prod
# # потім запускає Django — змінна вже є в системі
# gunicorn db_django_proj.wsgi
# 2. CI/CD pipeline — автоматичний деплой через GitHub Actions, Jenkins. Там змінні середовища прописуються в налаштуваннях pipeline до запуску коду.
# 3. Docker контейнер
# dockerfileENV DJANGO_SETTINGS_MODULE=db_django_proj.settings_prod
# Змінна встановлюється при збірці образу — ще до того як Python запускається.
################################################


