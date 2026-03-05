from django.shortcuts import render
from demo_app.models import DemoModel
# цей додаток знає лише про себе. це добре. в бук є вразливість, бо додаток бук знає не лише про себе, а ще й про demo_app, але demo_app не знає про бук
# `views.py` — знаходиться між даними і шаблоном. Отримує запит, дістає дані з моделі, передає в шаблон.
def all_demo(request):
    return render(request, 'all_records.html', {
        'demo_model': DemoModel.objects.filter(is_visible=True)
    })
