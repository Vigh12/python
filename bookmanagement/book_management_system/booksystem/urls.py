from django.urls import path
from .views import *

urlpatterns = [
    path(
        '',
        BooksListView.as_view(),
        name='books_list'
    ),
    path(
        'add/',
        BooksCreateView.as_view(),
        name='books_add'
    ),
    path(
        'edit/<int:pk>/',
        BooksUpdateView.as_view(),
        name='books_edit'
    ),
    path(
        'delete/<int:pk>/',
        BooksDeleteView.as_view(),
        name='books_delete'
    ),
]