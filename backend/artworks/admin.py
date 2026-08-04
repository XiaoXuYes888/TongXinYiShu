# -*- coding: utf-8 -*-
from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display

from .models import Category, Artwork


@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ['id', 'name', 'description', 'artwork_count', 'created_at']
    search_fields = ['name']
    list_display_links = ['id', 'name']
    list_per_page = 20

    @display(description='作品数量')
    def artwork_count(self, obj):
        return obj.artwork_set.count()


@admin.register(Artwork)
class ArtworkAdmin(ModelAdmin):
    list_display = ['id', 'title', 'artist_name', 'artist_age', 'category', 'get_status', 'likes', 'views', 'created_at']
    list_filter = ['status', 'category', 'artist_age', 'created_at']
    search_fields = ['title', 'artist_name', 'description']
    list_editable = []
    list_display_links = ['id', 'title']
    readonly_fields = ['likes', 'views', 'created_at', 'updated_at']
    list_per_page = 20
    date_hierarchy = 'created_at'

    @display(description='展示状态', label=True)
    def get_status(self, obj):
        status_map = {
            'draft': ('草稿', 'secondary'),
            'published': ('已发布', 'success'),
            'archived': ('已归档', 'info'),
        }
        return status_map.get(obj.status, (obj.status, 'info'))

    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'artist_name', 'artist_age', 'category', 'image')
        }),
        ('详细描述', {
            'fields': ('description',),
            'classes': ('collapse',),
        }),
        ('展示状态', {
            'fields': ('status',)
        }),
        ('统计数据', {
            'fields': ('likes', 'views', 'created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
