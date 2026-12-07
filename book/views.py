from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from datetime import datetime
from .models import Book
from .forms import BookForm


def about(request):
    return HttpResponse("Привет! Меня зовут Кубаныч, я backend-разработчик.")


def favorite_writers(request):
    return HttpResponse("Мои любимые писатели: Лев Толстой, Александр Пушкин.")


def current_datetime(request):
    now = datetime.now()
    return HttpResponse(f"Текущая дата и время: {now}")


def book_list(request):
    books = Book.objects.all()
    return render(request, 'book/book_list.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'book/book_detail.html', {'book': book})


def book_create(request):
    form = BookForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('/books/')
    return render(request, 'book/book_form.html', {'form': form})


def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, request.FILES or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('/books/')
    return render(request, 'book/book_form.html', {'form': form})


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('/books/')
    return render(request, 'book/book_confirm_delete.html', {'book': book})
