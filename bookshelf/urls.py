from django.contrib import admin
from django.urls import path
from bookshelf.views.book_list import book_list_view, book_list_json_view
from bookshelf.views.book import book_details_view, book_details_json_view


urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', book_list_view),
    path('api/books/', book_list_json_view),
    path('books/<int:id>/', book_details_view),
    path('api/books/<int:id>/', book_details_json_view)
]
