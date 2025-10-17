
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.create_kino, name='create'),
    path('movies/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movies/<int:pk>/update/', views.update_kino, name='update_kino'),
    path('movies/<int:pk>/delete/', views.delete_kino, name='delete_kino'),
    path('search/', views.search, name='search'),
]