from django.urls import path
from demo_app.views import all_demo

# Дочірні urls.py
urlpatterns = [
    path('', all_demo, name='all_demo'),
]

# demo_mo — один об'єкт з колекції ✓
# demo_mo.name — поле конкретного об'єкта ✓
# demo_mo.is_visible — правильна назва поля ✓
#
#
# Зараз картина така:
# ```
# urls.py (головний)
# ├── /admin/  → admin.site.urls
# ├── /demo/   → demo_app/urls.py → all_demo view → DemoModel → шаблон
# └── /books/  → books/urls.py   → all_records view → Book → шаблон