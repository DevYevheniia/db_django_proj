from django.db import models
from django.db.models.fields import TextField
# Завжди додавай __str__ якщо модель має:
#- поле name, title, username, email
# — тобто будь-яке поле яке ідентифікує об'єкт для людини

class DemoModel(models.Model):
            # Python-клас. зараз це абстракція
            # який наслідує models.Model
            # Django реєструє його як ORM-модель . CREATE TABLE demo_app_demomodel (...)
            # при makemigrations створюється SQL-таблиця
            # Модель автоматично:
            # реєструється в app registry
            # бере участь у міграціях
            # тобто:
            # Описує таблицю в БД
            # Створює Python-клас для роботи з даними
            # Включає модель у систему міграцій
                        # при makemigrations
                        # читає models.py
                        # порівнює з попереднім станом
                        # генерує SQL-інструкції
                        #
                        # при migrate
                        # виконує SQL у базі
                        # створює або змінює таблиці

            # отримує менеджер .objects
    name = models.CharField(max_length=100, null=False, verbose_name='Назва')
            # У БД буде:
            # VARCHAR(100) NOT NULL

            # ORM. Поле стає атрибутом об’єкта:
            # name
    description = models.TextField(verbose_name='Опис')
            # TEXT у БД. Немає max_length.
            # Опис може бути будь-якої довжини.
    created_at = models.DateTimeField(auto_now_add=True)
            # Django при INSERT автоматично ставить timezone.now().
            # Фіксується момент створення.
            # Використовується для:
            # сортування
            # аудиту
            # аналітики
    edited_at = models.DateTimeField(auto_now=True)
            # Оновлюється при кожному save().
            # Дає відповідь на питання - коли востаннє змінювали запис?

        # Обидва timestamp залежать від:
            # USE_TZ = True
            # TIME_ZONE = ...
            # Інакше можуть бути проблеми при масштабуванні.

    is_visible = models.BooleanField(default=False)
            # BooleanField — це колонка в БД типу TRUE / FALSE.
            # У пам’яті Django це звичайний Python bool.
            # У базі даних — зазвичай boolean або tinyint(1) (залежить від СУБД).
            # Модель тепер підтримує сценарій:
            # Об’єкт існує в системі, але не відображається на сайті.
            # Це патерн “чернетка / публікація”.
            # Замість того щоб:
            # видаляти запис
            # або ховати його в шаблоні
            # ти керуєш станом через БД.
            # якщо забудеш фільтр is_visible=True у QuerySet — дані “витечуть” у UI

    def __str__(self):
        return f'{self.name}  (created:{self.created_at}, edited:{self.edited_at})'

        # Модель залежить від:
            # settings (timezone)
            # app registry
            # database connection
            # migrations system

            # А від моделі залежать:
            # views
            # forms
            # admin
            # serializers
            # бізнес-логіка