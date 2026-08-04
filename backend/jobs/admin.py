# -*- coding: utf-8 -*-
from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display
from .models import JobPosition


@admin.register(JobPosition)
class JobPositionAdmin(ModelAdmin):
    list_display = ['id', 'title', 'department', 'get_job_type', 'salary_range', 'location', 'get_status', 'is_urgent', 'sort_order', 'published_at']
    list_filter = ['job_type', 'status', 'is_urgent', 'published_at']
    search_fields = ['title', 'department', 'description', 'requirements']
    list_display_links = ['id', 'title']
    list_editable = ['sort_order']
    list_per_page = 20
    date_hierarchy = 'published_at'

    @display(description='类型', label=True)
    def get_job_type(self, obj):
        type_map = {
            'full_time': ('全职', 'success'),
            'part_time': ('兼职', 'info'),
            'intern': ('实习', 'warning'),
        }
        return type_map.get(obj.job_type, (obj.job_type, 'info'))

    @display(description='状态', label=True)
    def get_status(self, obj):
        return ('招聘中', 'success') if obj.status == 'open' else ('已关闭', 'secondary')

    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'department', 'job_type', 'salary_range', 'location'),
        }),
        ('岗位详情', {
            'fields': ('description', 'requirements', 'benefits'),
        }),
        ('状态管理', {
            'fields': ('status', 'is_urgent', 'sort_order', 'contact_email'),
        }),
    )
