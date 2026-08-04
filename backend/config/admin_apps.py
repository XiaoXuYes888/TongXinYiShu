from django.contrib.admin.apps import AdminConfig


class CustomAdminConfig(AdminConfig):
    verbose_name = '后台管理'
