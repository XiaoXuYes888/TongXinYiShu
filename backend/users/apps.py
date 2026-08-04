# -*- coding: utf-8 -*-
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
    verbose_name = '用户管理'

    def ready(self):
        from django.contrib.auth.models import User
        from django.contrib.auth.models import Group
        # Override User model field verbose_name to Chinese
        for field in User._meta.fields:
            if field.name == 'username':
                field.verbose_name = '用户名'
            elif field.name == 'password':
                field.verbose_name = '密码'
            elif field.name == 'email':
                field.verbose_name = '邮箱'
            elif field.name == 'first_name':
                field.verbose_name = '名'
            elif field.name == 'last_name':
                field.verbose_name = '姓'
            elif field.name == 'is_staff':
                field.verbose_name = '工作人员状态'
            elif field.name == 'is_active':
                field.verbose_name = '有效'
            elif field.name == 'is_superuser':
                field.verbose_name = '超级用户状态'
            elif field.name == 'last_login':
                field.verbose_name = '最近登录'
            elif field.name == 'date_joined':
                field.verbose_name = '加入日期'
        for field in User._meta.many_to_many:
            if field.name == 'groups':
                field.verbose_name = '用户组'
            elif field.name == 'user_permissions':
                field.verbose_name = '用户权限'
        Group._meta.verbose_name = '用户组'
        Group._meta.verbose_name_plural = '用户组'