from django.urls import path
from . import views

app_name = 'app' # Sirve como "namespace" para referenciar las rutas dinámicamente

urlpatterns = [
    path('', views.index, name='index'),
    path('list/', views.list, name='list'),
    path('detail/<int:article_pk>/', views.detail, name='detail'), # Ruta dinámica que acepta un número entero (ID del article)
    path('read/', views.read, name='read'),
    path('create/', views.create, name='create'),
    path('update/<int:article_pk>/', views.update, name='update'),
    path('delete/<int:article_pk>/', views.delete, name='delete'),
]