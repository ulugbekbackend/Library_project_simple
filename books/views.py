from .serializers import BookSerializer
from .models import Book

from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

# class BookListApiView(generics.ListAPIView):
#     queryset=Book.objects.all()
#     serializer_class=BookSerializer

class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookListApiView(APIView):
    def get(self, request):
        books=Book.objects.all()
        serializer=BookSerializer(books, many=True).data
        data={
            'status':'All books list',
            'books':serializer,
        }
        return Response(data=data)

class BookDetailApiView(generics.RetrieveAPIView):
    queryset= Book.objects.all()
    serializer_class=BookSerializer

class BookUpdateApiView(generics.UpdateAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer

class BookDeleteApiView(generics.DestroyAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer

class BookCreateApiView(generics.CreateAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer

class BookListCreateApiView(generics.ListCreateAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer

class BookDetailUpdateDeleteApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer