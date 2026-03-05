from django.urls import path
from books.views import all_records

# Дочірні urls.py
# `urls.py` (додатку books) — локальна карта маршрутів. Знає тільки про свій додаток(зараз знає ще й про demo_app. погана практика). Можна перенести в інший проект разом з додатком.
# path('', ...) — порожній рядок означає "нічого після префіксу". Тобто /books/ без нічого далі.
# name='all_records' — іменований маршрут. В шаблоні можна писати:

urlpatterns = [
    path('', all_records, name='all_records'),
]

#
# Зараз картина така:
# ```
# urls.py (головний)
# ├── /admin/  → admin.site.urls
# ├── /demo/   → demo_app/urls.py → all_demo view → DemoModel → шаблон
# └── /books/  → books/urls.py   → all_records view → Book → шаблон