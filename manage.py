#!/usr/bin/env python
import os
import sys
# У Linux/macOS дозволяє запускати: ./manage.py runserver
# manage.py — твій головний інструмент керування проєктом.

# Через нього ти:
# запускаєш сервер
# робиш міграції
# створюєш суперкористувача
# запускаєш shell
# виконуєш кастомні команди

# python manage.py runserver    # запустити сервер
# python manage.py migrate      # застосувати міграції БД

# Це CLI-інтерфейс до Django-ядра.
# manage.py — це не просто “файл для запуску команд”. Це точка входу в Django-інфраструктуру.
# Фактично — це bootstrap-файл, який ініціалізує середовище застосунку.

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'db_django_proj.settings')
            # Системна логіка (інфраструктура)
            # Django не знає, який файл settings використовувати.
            # Тому ми встановлюємо environment variable:
            # DJANGO_SETTINGS_MODULE = 'db_django_proj.settings'
            # Це означає: # Коли Django стартує — він імпортує саме цей модуль як конфігурацію.
            # Що відбувається в памʼяті? # Django читає змінну середовища # Імпортує db_django_proj.settings # Виконує весь код у settings.py # Формує глобальний конфіг-об’єкт
            # Якщо цього рядка не буде — Django не знатиме:
            # яка база даних
            # які додатки встановлені
            # які middleware
            # які шаблони
            # Тобто без цього — проєкт не існує.
    try:
        from django.core.management import execute_from_command_line
                    # Це імпорт ядра менеджмент-команд Django.
                    # Тут підключається вся система команд:
                    # runserver
                    # makemigrations
                    # migrate
                    # createsuperuser
                    # collectstatic
                    # shell
                    # твої кастомні команди
    except ImportError as exc:
                    # Якщо Django не встановлений
                    # except ImportError as exc:
                    # Це захист від ситуації:
                    # ти не активувала venv
                    # Django не встановлений
                    # неправильний PYTHONPATH
                    # Це системна перевірка інфраструктури.
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)
                    # Що таке sys.argv?
                    # Якщо ти запускаєш:
                    # python manage.py runserver 8000
                    # Тоді:
                    # sys.argv = [
                    #     'manage.py',
                    #     'runserver',
                    #     '8000'
                    # ]
                    # Django аналізує аргументи і визначає:
                    # яку команду викликати
                    # які параметри передані


if __name__ == '__main__':
    main()
