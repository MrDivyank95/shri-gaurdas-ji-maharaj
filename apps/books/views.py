from django.shortcuts import render, get_object_or_404

from .models import Book


def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/list.html', {'books': books})


def book_detail(request, slug):
    book = get_object_or_404(Book, slug=slug)
    return render(request, 'books/detail.html', {'book': book})
