from django.contrib.auth.apps import AuthConfig


class CustomAuthConfig(AuthConfig):
    verbose_name = '系统管理'
