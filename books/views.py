from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView, DeleteView, DetailView, ListView, UpdateView,
)

from .forms import BookForm
from .models import Book


class BookListView(ListView):
    """R (list): список усіх книг."""
    model = Book
    template_name = 'books/products.html'
    context_object_name = 'products'
    ordering = ['title']


class BookDetailView(DetailView):
    """R (detail): сторінка однієї книги."""
    model = Book
    template_name = 'books/product_detail.html'
    context_object_name = 'product'


class BookCreateView(SuccessMessageMixin, CreateView):
    """C: додавання книги."""
    model = Book
    form_class = BookForm
    template_name = 'books/product_form.html'
    success_url = reverse_lazy('product_list')
    success_message = 'Книгу "%(title)s" додано!'
    extra_context = {'page_title': 'Додавання нової книги'}


class BookUpdateView(SuccessMessageMixin, UpdateView):
    """U: редагування книги."""
    model = Book
    form_class = BookForm
    template_name = 'books/product_form.html'
    success_url = reverse_lazy('product_list')
    success_message = 'Книгу "%(title)s" оновлено!'
    extra_context = {'page_title': 'Редагування книги'}


class BookDeleteView(DeleteView):
    """D: видалення книги з підтвердженням."""
    model = Book
    template_name = 'books/product_confirm_delete.html'
    context_object_name = 'product'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        title = self.object.title
        response = super().form_valid(form)
        messages.success(self.request, f'Книгу "{title}" видалено.')
        return response
