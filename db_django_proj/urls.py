
from django.contrib import admin
from django.urls import path, include
#`urls.py` (головний) — диспетчер всього проекту. Приймає запит і передає відповідальність далі. Ніколи не обробляє логіку сам.
# urls.py — таблиця маршрутизації. Як рецепшн в офісі — приймає запит і
# направляє до потрібного відділу. Логіка представлення — визначає які URL існують в твоєму додатку.
# include — новий імпорт. Це функція яка каже "передай керування іншому urls.py". Без неї підключити дочірні маршрути неможливо.

urlpatterns = [
    path('admin/', admin.site.urls),
    path('demo/', include('demo_app.urls')),
    path('books/', include('books.urls')),
]

# **`path('admin/', admin.site.urls)`** — вбудована адмін-панель. `admin.site.urls` — це вже готовий список маршрутів від Django, тому `include` не потрібен.
#
# **`path('demo/', include('demo_app.urls'))`** — коли запит починається з `/demo/` — Django передає його в `demo_app/urls.py` і більше не обробляє сам.
#
# **`path('books/', include('books.urls'))`** — те саме для `/books/`.

### запит проходить через два рівні
# ```
# Користувач → /books/
# ↓
# db_django_proj/urls.py бачить 'books/' → передає в books/urls.py
# ↓
# books/urls.py бачить '' (порожньо після 'books/') → викликає all_records
# ↓
# all_records повертає HTML
# ```
# ```
# Користувач → /demo/
# ↓
# db_django_proj/urls.py бачить 'demo/' → передає в demo_app/urls.py
# ↓
# demo_app/urls.py бачить '' → викликає all_demo
# ↓
# all_demo повертає HTML