from datetime import datetime

from django.http import Http404
from django.shortcuts import render

from books.models import Book


def books_view(request):
    template = 'books/books_list.html'
    books = Book.objects.all()
    context = {'books': books}
    return render(request, template, context)

def books_by_date(request, pub_date):
    template = 'books/books_by_date.html'
    # pub_date приходит как строка, например "2012-08-26"
    try:
        pub_date_obj = datetime.strptime(pub_date, '%Y-%m-%d').date()
    except ValueError:
        raise Http404('Некорректная дата')

    books = Book.objects.filter(pub_date=pub_date_obj)
    if not books.exists():
        raise Http404('На эту дату книг нет')

    dates = list(
        Book.objects.order_by('pub_date')
        .values_list('pub_date', flat=True)
        .distinct()
    )
    try:
        current_index = dates.index(pub_date_obj)
    except ValueError:
        raise Http404('Дата не найдена в списке публикаций')

    prev_date = dates[current_index - 1] if current_index > 0 else None
    next_date = dates[current_index + 1] if current_index + 1 < len(dates) else None

    return render(request, template, {
        'books': books,
        'prev_date': prev_date,
        'next_date': next_date,
        'pub_date': pub_date_obj,  # для отображения
    })