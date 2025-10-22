from django.urls import path
from book.views import *


urlpatterns = [
    path('', BookListView.as_view(), name='book-list'),
    path('create/', BookCreateView.as_view(), name='book-create'),
    path('<int:id>/', BookDetailView.as_view(), name='book-detail'),
    path('<int:id>/update/', BookUpdateView.as_view(), name='book-update'),
]


