from bookshelf.views.book_list import get_books
from books.models import Book
import pytest
import dataclasses


@dataclasses.dataclass
class BookData:
    title: str = 'Some Title'
    author_full_name: str = 'Some Author'
    year_of_publishing: int = 2025
    copies_printed: int = 100
    short_description: str = 'Some book by Some Author'


@pytest.mark.django_db
def create_book() -> int:
    book = BookData()
    db_book = Book(
        title=book.title,
        author_full_name=book.author_full_name,
        year_of_publishing=book.year_of_publishing,
        copies_printed=book.copies_printed,
        short_description=book.short_description
    )
    db_book.save()
    return db_book.id


@pytest.mark.django_db
def test__get_books__success():
    create_book()
    default_book = BookData()

    result_list = get_books()
    assert len(result_list) == 1

    assert result_list[0].title == default_book.title


@pytest.mark.django_db
def test__get_books__empty_result():
    result_list = get_books()

    assert len(result_list) == 0