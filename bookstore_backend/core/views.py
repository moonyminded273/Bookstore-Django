from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.db.models import Sum

from books.models import Book
from orders.models import Order


@api_view(['GET'])
@permission_classes([AllowAny])
def admin_stats(request):
    total_books = Book.objects.count()
    trending_books = Book.objects.filter(trending=True).count()
    total_orders = Order.objects.count()
    total_sales = Order.objects.aggregate(total=Sum('total_price'))['total'] or 0

    return Response({
        'totalBooks': total_books,
        'totalSales': float(total_sales),
        'trendingBooks': trending_books,
        'totalOrders': total_orders,
    })