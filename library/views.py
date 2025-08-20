from django.shortcuts import render
from rest_framework import generics
from .models import Books
from .serializers import BookSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.

# class BookListApiView(generics.ListAPIView):
#     queryset = Books.objects.all()
#     serializer_class = BookSerializer


class BookListApiView(APIView):
    def get(self, request):
        books = Books.objects.all()
        serializer_data = BookSerializer(books, many=True).data
        info = {
            'status':'all books have been shown',
            'books list':serializer_data
        }
        return Response(info, status=status.HTTP_200_OK)



class BookDetailApiView(generics.RetrieveAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer
    lookup_field = 'id'

class BookDeleteApiView(generics.DestroyAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer

class BookUpdateApiView(generics.UpdateAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer

class BookCreateApiView(generics.CreateAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer

class BookMixedApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer

class Bookdetailapiview(generics.RetrieveAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer
    lookup_field = 'pk'

# class BookDeleteApiViev(generics.DestroyAPIView):
#     queryset = Books.objects.all()
#     serializer_class = BookSerializer

class BookDeleteApiViev(APIView):
    def get(self, request, pk):
        book = Books.objects.get(id=pk)
        serializer_data = BookSerializer(book).data
        info = {
            'status':'Book successfuly',
            'book':serializer_data

        }
        return Response(info)

class BookUpdateApiViev(generics.UpdateAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer

# class BookCreateApiViev(generics.CreateAPIView):
#     queryset = Books.objects.all()
#     serializer_class = BookSerializer

class BookCreateApiViev(APIView):
    def post(self, request):
        data = request.data
        serializer = BookSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status':'this book is saved to database',
                'book info':data
            }
            return Response(info)


class BookMixedApiViev(generics.RetrieveUpdateDestroyAPIView):
    queryset = Books.objects.all()
    serializer_class = BookSerializer