from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from books.models import Book


def get_books() -> list[Book]:
    books = []
    for book in Book.objects.all():
        books.append(book)
    return books


def book_list_view(request) -> HttpResponse:
    context = {
        "books": get_books(),
    }
    return render(request, template_name='book_list.html', context=context)


def book_list_json_view(request) -> JsonResponse:
    result = dict()
    for book in get_books():
        result[book.id] = {
                'author_full_name': book.author_full_name,
                'year_of_publishing': book.year_of_publishing,
                'copies_printed': book.copies_printed,
                'short_description': book.short_description,
            }

    return JsonResponse(result)
