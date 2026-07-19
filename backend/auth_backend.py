from django.contrib.auth.backends import ModelBackend
from django.conf import settings


class AdminOnlyBackend(ModelBackend):
    """Only allows the configured admin email to authenticate."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        user = super().authenticate(request, username=username, password=password, **kwargs)
        if user and user.email == settings.ADMIN_EMAIL:
            return user
        return None
