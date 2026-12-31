"""Account business logic."""
from rest_framework_simplejwt.tokens import RefreshToken

from apps.accounts.serializers import UserSerializer


def token_response(user):
    refresh = RefreshToken.for_user(user)
    return {
        "access_token": str(refresh.access_token),
        "refresh_token": str(refresh),
        "token_type": "bearer",
        "user": UserSerializer(user).data,
    }
