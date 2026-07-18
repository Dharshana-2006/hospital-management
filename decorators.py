"""
A small helper decorator so every Admin Module view is restricted to
staff accounts only, and non-staff/anonymous users are sent to the
Admin login page instead of Django's default login page.
"""
from django.contrib.auth.decorators import user_passes_test


def staff_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and user.is_staff,
        login_url='accounts:admin_login',
    )(view_func)
