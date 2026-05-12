from django.conf import settings
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'token': str(refresh.access_token),  # "token" key matches frontend localStorage.getItem('token')
    }


@api_view(['POST'])
@permission_classes([AllowAny])
def admin_login(request):
    """
    POST /api/auth/admin
    Body: { username, password }
    Returns: { token } — stored in localStorage by the React admin
    """
    username = request.data.get('username', '')
    password = request.data.get('password', '')

    # Check against Django's user system
    user = authenticate(request, username=username, password=password)

    if user is not None and user.is_staff:
        tokens = get_tokens_for_user(user)
        return Response(tokens, status=status.HTTP_200_OK)

    # Fallback: check env-configured admin credentials (for quick dev setup)
    admin_username = getattr(settings, 'ADMIN_USERNAME', 'admin')
    admin_password = getattr(settings, 'ADMIN_PASSWORD', 'admin123')

    if username == admin_username and password == admin_password:
        # Get or use the superuser account
        from django.contrib.auth.models import User
        try:
            user = User.objects.get(username=admin_username)
        except User.DoesNotExist:
            user = User.objects.create_superuser(
                username=admin_username,
                password=admin_password,
                email=f'{admin_username}@bookstore.com'
            )
        tokens = get_tokens_for_user(user)
        return Response(tokens, status=status.HTTP_200_OK)

    return Response(
        {'detail': 'Invalid credentials or insufficient permissions.'},
        status=status.HTTP_401_UNAUTHORIZED
    )
