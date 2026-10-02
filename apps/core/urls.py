from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('demo/', views.demo, name='demo'),
    path('roadmap/', views.roadmap, name='roadmap'),
    path('community/', views.community, name='community'),
]
