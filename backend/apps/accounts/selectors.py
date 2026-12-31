"""Account read helpers."""
from django.contrib.auth import get_user_model

User = get_user_model()


def user_by_email(email: str):
    return User.objects.filter(email__iexact=email.strip()).first()
