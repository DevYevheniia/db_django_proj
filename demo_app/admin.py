from django.contrib import admin

from demo_app.models import DemoModel

            # admin.site - Це singleton-об’єкт.  Він зберігає словник: model_class → ModelAdmin
            # І коли ти заходиш в /admin/:
            # Django будує інтерфейс на основі зареєстрованих моделей
            # Автоматично генерує CRUD

admin.site.register(DemoModel)
            # Django при старті читає INSTALLED_APPS
            # Імпортує кожен admin.py
            # Виконує код реєстрації
            # Додає модель до admin registry

# admin — це не просто “панель”.
#
# Це:
#
# динамічний UI
#
# який будується з метаданих моделі
#
# через reflection
#
# Django читає:
#
# поля
#
# verbose_name
#
# ForeignKey
#
# null / blank
#
# І будує форму автоматично.