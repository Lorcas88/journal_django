from django.urls import path
from . import views

app_name = 'app' # Sirve como "namespace" para referenciar las rutas dinámicamente

urlpatterns = [
    path('', views.index, name='index'),
    path('list/', views.list, name='list'),
    path('detail/<int:post_pk>/', views.detail, name='detail'), # Ruta dinámica que acepta un número entero (ID del post)
    path('read/', views.read, name='read'),
    path('create/', views.create, name='create'),
    path('update/<int:post_pk>/', views.detail, name='update'),
    path('delete/<int:post_pk>/', views.detail, name='delete'),
]