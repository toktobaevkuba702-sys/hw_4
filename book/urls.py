from django.urls import path
from . import views

urlpatterns = [
    path('about/', views.about),
    path('writers/', views.favorite_writers),
    path('datetime/', views.current_datetime),

    path('books/', views.book_list, name='book_list'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),

    path('books/add/', views.book_create, name='book_create'),
    path('books/<int:pk>/edit/', views.book_update, name='book_update'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),
]
