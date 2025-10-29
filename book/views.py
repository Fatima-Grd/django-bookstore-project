from rest_framework.permissions import AllowAny, IsAdminUser
#from rest_framework.views import APIView
#from rest_framework.response import Response
from rest_framework import generics
from book.models import Book
#from book.serializers import BookSerializer
from rest_framework.permissions import IsAuthenticated
from book.serializers import BookListSerializer, BookDetailSerializer
from book.permissions import IsBookOwner
from book.pagination import BookListPagination

class BookListView(generics.ListAPIView):
    permission_classes = [AllowAny]
    serializer_class = BookListSerializer
    pagination_class = BookListPagination


    def get_queryset(self):
       #return Book.objects.filter(author=self.request.user)
        return Book.objects.all()


class BookCreateView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BookDetailSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class BookDetailView(generics.RetrieveAPIView):
    permission_classes = [AllowAny]
    serializer_class = BookDetailSerializer
    queryset = Book.objects.all()
    lookup_field = 'id'


class BookUpdateView(generics.UpdateAPIView):
    permission_classes = [IsAuthenticated, IsBookOwner]
    serializer_class = BookDetailSerializer
    queryset = Book.objects.all()
    lookup_field = 'id'




