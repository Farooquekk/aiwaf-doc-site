from django.urls import path
from . import views

app_name = 'docs'

urlpatterns = [
    path('', views.index, name='index'),
    path('quickstart/', views.quickstart, name='quickstart'),
    path('docker/', views.docker_guide, name='docker'),
    path('flask/', views.flask_guide, name='flask'),
    path('fastapi/', views.fastapi_guide, name='fastapi'),
    path('django/',views.django_guide,name='django'),
    path('configuration/', views.configuration, name='configuration'),
    path('attacks/', views.attacks, name='attacks'),
]
