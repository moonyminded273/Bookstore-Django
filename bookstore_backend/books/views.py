from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from .models import Book
from .serializers import BookSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def get_all_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True, context={'request': request})
    return Response(serializer.data)


@api_view(['GET', 'DELETE'])
@permission_classes([AllowAny])
def book_detail(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({'detail': 'Book not found.'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = BookSerializer(book, context={'request': request})
        return Response(serializer.data)

    if not request.user or not request.user.is_authenticated:
        return Response({'detail': 'Authentication required.'}, status=status.HTTP_401_UNAUTHORIZED)
    book.delete()
    return Response({'message': 'Book deleted successfully.'}, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_book(request):
    data = request.data.dict() if hasattr(request.data, 'dict') else dict(request.data)

    book = Book()
    book.title = data.get('title', '')
    book.description = data.get('description', '')
    book.category = data.get('category', 'other')
    book.trending = data.get('trending', False)
    if isinstance(book.trending, str):
        book.trending = book.trending.lower() in ('true', '1', 'yes')
    book.old_price = data.get('oldPrice') or data.get('old_price') or None
    book.new_price = data.get('newPrice') or data.get('new_price') or 0
    book.stock = int(data.get('stock', 10))

    if 'coverImage' in request.FILES:
        book.cover_image_file = request.FILES['coverImage']
        book.cover_image = ''
    elif 'coverImage' in data:
        book.cover_image = data['coverImage']

    book.save()
    serializer = BookSerializer(book, context={'request': request})
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_book(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({'detail': 'Book not found.'}, status=status.HTTP_404_NOT_FOUND)

    data = request.data.dict() if hasattr(request.data, 'dict') else dict(request.data)

    book.title = data.get('title', book.title)
    book.description = data.get('description', book.description)
    book.category = data.get('category', book.category)

    trending = data.get('trending', book.trending)
    if isinstance(trending, str):
        trending = trending.lower() in ('true', '1', 'yes')
    book.trending = trending

    book.old_price = data.get('oldPrice') or data.get('old_price') or book.old_price
    book.new_price = data.get('newPrice') or data.get('new_price') or book.new_price

    if 'stock' in data:
        book.stock = int(data['stock'])

    if 'coverImage' in request.FILES:
        book.cover_image_file = request.FILES['coverImage']
        book.cover_image = ''
    elif 'coverImage' in data and data['coverImage']:
        book.cover_image = data['coverImage']

    book.save()
    serializer = BookSerializer(book, context={'request': request})
    return Response(serializer.data)