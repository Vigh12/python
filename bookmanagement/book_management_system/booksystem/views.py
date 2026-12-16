from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Books
class BooksListView(ListView):
    model = Books
    template_name = "books/books_list.html"
    context_object_name = "books"


class BooksCreateView(CreateView):
    model = Books
    fields = [
        'book_name',
        'book_author',
        'publishing_year',
        'publisher',
    ]

    template_name = 'books/books_form.html'
    success_url = reverse_lazy('books_list')


class BooksUpdateView(UpdateView):
    model = Books
    fields = [
        'book_name',
        'book_author',
        'publishing_year',
        'publisher',
    ]
    template_name = 'books/books_form.html'
    success_url = reverse_lazy('books_list')

class BooksDeleteView(DeleteView):

    model = Books

    template_name = 'books/books_delete.html'

    success_url = reverse_lazy('books_list')