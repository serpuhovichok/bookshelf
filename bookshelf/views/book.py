from django.shortcuts import render
from books.models import Book
from django.http import HttpRequest, HttpResponseNotFound, HttpResponse, JsonResponse


def get_book(book_id: int) -> Book | None:
    try:
        return Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        return None


def book_details_view(request: HttpRequest, id: int) -> HttpResponse:
    book = get_book(id)

    if book is None:
        return HttpResponseNotFound()

    context = {
        'book': book
    }

    return render(request, template_name='book.html', context=context)


def book_details_json_view(request, id: int) -> JsonResponse | HttpResponseNotFound:
    book = get_book(id)

    if book is None:
        return HttpResponseNotFound()

    result = {
            'author_full_name': book.author_full_name,
            'year_of_publishing': book.year_of_publishing,
            'copies_printed': book.copies_printed,
            'short_description': book.short_description,
        }

    return JsonResponse(result)
