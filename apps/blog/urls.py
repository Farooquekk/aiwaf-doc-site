from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.index, name='index'),
    path('my-posts/', views.my_posts, name='my_posts'),
    path('new/', views.post_create, name='post_create'),
    path('<slug:slug>/edit/', views.post_edit, name='post_edit'),
    path('<slug:slug>/', views.detail, name='detail'),
]
