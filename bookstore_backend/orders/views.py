import json
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from .models import Order
from .serializers import OrderSerializer
from books.models import Book


@api_view(['POST'])
@permission_classes([AllowAny])
def create_order(request):
    serializer = OrderSerializer(data=request.data)
    if serializer.is_valid():
        product_ids = request.data.get('productIds', [])

        # Check stock for all books first
        out_of_stock = []
        books_to_update = []

        for book_id in product_ids:
            try:
                book = Book.objects.get(pk=book_id)
                if book.stock <= 0:
                    out_of_stock.append(book.title)
                else:
                    books_to_update.append(book)
            except Book.DoesNotExist:
                pass

        # Reject if any book is out of stock
        if out_of_stock:
            return Response(
                {'detail': f'The following books are out of stock: {", ".join(out_of_stock)}'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Save the order
        order = serializer.save()

        # Reduce stock by 1 for each ordered book
        for book in books_to_update:
            book.stock -= 1
            book.save()

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_orders_by_email(request, email):
    orders = Order.objects.filter(email=email)
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_all_orders(request):
    orders = Order.objects.all()
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)