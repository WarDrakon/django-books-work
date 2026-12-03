from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'year', 'genre', 'price']
        labels = {
            'title': 'Назва',
            'author': 'Автор',
            'year': 'Рік',
            'genre': 'Жанр',
            'price': 'Ціна (грн)',
        }
        widgets = {
            'price': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
            'year': forms.NumberInput(attrs={'min': '0'}),
        }
