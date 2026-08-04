# -*- coding: utf-8 -*-
from django import forms
from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import display

from django.db import models
from .models import Teacher, Course, CourseSchedule, Enrollment, ParentReview


@admin.register(Teacher)
class TeacherAdmin(ModelAdmin):
    list_display = ['id', 'name', 'title', 'specialties', 'get_status', 'get_home_show', 'sort_order', 'created_at']
    search_fields = ['name', 'title', 'bio', 'specialties']
    list_display_links = ['id', 'name']
    list_editable = ['sort_order']
    list_filter = ['is_active', 'show_on_home', 'created_at']
    list_per_page = 20

    @display(description='状态', label=True)
    def get_status(self, obj):
        return ('启用', 'success') if obj.is_active else ('停用', 'danger')

    @display(description='首页展示', label=True)
    def get_home_show(self, obj):
        return ('展示', 'success') if obj.show_on_home else ('隐藏', 'secondary')

    fieldsets = (
        ('基本信息', {'fields': ('name', 'title', 'avatar', 'color')}),
        ('详细信息', {'fields': ('bio', 'specialties'), 'classes': ('collapse',)}),
        ('状态管理', {'fields': ('is_active', 'show_on_home', 'sort_order')}),
    )


class SimpleTimeInput(forms.TimeInput):
    input_type = 'time'

class CourseScheduleInline(TabularInline):
    model = CourseSchedule
    extra = 1
    fields = ['weekday', 'start_time', 'end_time', 'custom_date', 'time_desc', 'teacher', 'room', 'is_active']
    formfield_overrides = {
        models.TimeField: {'widget': SimpleTimeInput(format='%H:%M')},
    }


@admin.register(Course)
class CourseAdmin(ModelAdmin):
    list_display = ['id', 'name', 'get_category', 'get_level', 'get_age_group', 'teacher', 'price', 'get_enrollment', 'get_status', 'is_featured']
    list_filter = ['category', 'level', 'age_group', 'status', 'is_featured']
    search_fields = ['name', 'teacher__name', 'description']
    list_display_links = ['id', 'name']
    list_editable = []
    readonly_fields = ['current_students', 'created_at']
    list_per_page = 20
    date_hierarchy = 'created_at'
    inlines = [CourseScheduleInline]

    @display(description='分类', label=True)
    def get_category(self, obj):
        cat_map = {
            'painting': ('绘画', 'info'),
            'handcraft': ('手工', 'success'),
            'calligraphy': ('书法', 'warning'),
            'clay': ('陶艺', 'primary'),
            'creative': ('创意美术', 'danger'),
            'sketch': ('素描', 'secondary'),
        }
        return cat_map.get(obj.category, (obj.category, 'info'))

    @display(description='级别', label=True)
    def get_level(self, obj):
        level_map = {
            'basic': ('基础班', 'info'),
            'intermediate': ('进阶班', 'success'),
            'advanced': ('高级班', 'warning'),
            'special': ('特色班', 'danger'),
        }
        return level_map.get(obj.level, (obj.level, 'info'))

    @display(description='年龄段', label=True)
    def get_age_group(self, obj):
        return (obj.get_age_group_display(), 'info')

    @display(description='报名情况', label=True)
    def get_enrollment(self, obj):
        es = obj.enrollment_status
        count = f'{obj.current_students}/{obj.max_students}'
        if es == 'full':
            return (f'{count} 已满员', 'danger')
        if es == 'hot':
            return (f'{count} 火热', 'warning')
        return (count, 'success')

    @display(description='状态', label=True)
    def get_status(self, obj):
        status_map = {
            'open': ('报名中', 'success'),
            'full': ('已满员', 'danger'),
            'closed': ('已截止', 'secondary'),
        }
        return status_map.get(obj.status, (obj.status, 'info'))

    fieldsets = (
        ('基本信息', {'fields': ('name', 'category', 'level', 'age_group', 'age_min', 'age_max', 'teacher', 'teachers', 'cover')}),
        ('课程详情', {'fields': ('description', 'goals', 'schedule', 'duration', 'total_lessons')}),
        ('价格与名额', {'fields': ('price', 'original_price', 'max_students', 'hot_threshold', 'current_students')}),
        ('状态管理', {'fields': ('status', 'is_featured')}),
        ('时间信息', {'fields': ('created_at',), 'classes': ('collapse',)}),
    )


@admin.register(Enrollment)
class EnrollmentAdmin(ModelAdmin):
    list_display = ['id', 'child_name', 'child_age', 'course', 'teacher', 'parent_phone', 'user', 'get_status', 'created_at']
    list_filter = ['status', 'course', 'course__category', 'created_at']
    search_fields = ['child_name', 'parent_phone', 'user__username', 'course__name']
    list_display_links = ['id', 'child_name']
    list_editable = []
    readonly_fields = ['created_at']
    list_per_page = 20
    date_hierarchy = 'created_at'

    @display(description='状态', label=True)
    def get_status(self, obj):
        status_map = {
            'pending': ('待确认', 'warning'),
            'confirmed': ('已确认', 'success'),
            'cancelled': ('已取消', 'danger'),
        }
        return status_map.get(obj.status, (obj.status, 'info'))

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        course = obj.course
        if obj.status == 'confirmed':
            confirmed_count = course.enrollments.filter(status='confirmed').count()
            if confirmed_count >= course.max_students and course.status != 'full':
                course.status = 'full'
                course.save(update_fields=['status'])
        elif obj.status == 'cancelled' and course.status == 'full':
            confirmed_count = course.enrollments.filter(status='confirmed').count()
            if confirmed_count < course.max_students:
                course.status = 'open'
                course.save(update_fields=['status'])

    fieldsets = (
        ('孩子信息', {'fields': ('child_name', 'child_age')}),
        ('报名信息', {'fields': ('course', 'user', 'teacher', 'parent_phone')}),
        ('状态', {'fields': ('status',)}),
        ('留言', {'fields': ('message',), 'classes': ('collapse',)}),
        ('时间', {'fields': ('created_at',), 'classes': ('collapse',)}),
    )


@admin.register(CourseSchedule)
class CourseScheduleAdmin(ModelAdmin):
    formfield_overrides = {
        models.TimeField: {'widget': SimpleTimeInput(format='%H:%M')},
    }
    list_display = ['id', 'course', 'get_time_display', 'teacher', 'room', 'get_status']
    list_filter = ['weekday', 'is_active', 'course']
    search_fields = ['course__name', 'teacher__name']
    list_display_links = ['id', 'course']
    list_per_page = 20

    @display(description='时间安排')
    def get_time_display(self, obj):
        time_parts = []
        if obj.custom_date:
            time_parts.append(obj.custom_date)
        elif obj.weekday is not None:
            time_parts.append(obj.get_weekday_display())
        if obj.time_desc:
            time_parts.append(obj.time_desc)
        elif obj.start_time and obj.end_time:
            time_parts.append(str(obj.start_time)[:5] + '-' + str(obj.end_time)[:5])
        return ' '.join(time_parts) if time_parts else '-'

    @display(description='状态', label=True)
    def get_status(self, obj):
        return ('启用', 'success') if obj.is_active else ('停用', 'danger')

    fieldsets = (
        ('课程信息', {'fields': ('course', 'teacher')}),
        ('时间安排', {
            'fields': ('weekday', 'custom_date', 'start_time', 'end_time', 'time_desc'),
            'description': '可以选择固定的星期几，也可以填写自定义时间（如"每周六"、"隔周三"、"协商安排"等）。时间段可以选择开始/结束时间，或直接填写描述。',
        }),
        ('教室与状态', {'fields': ('room', 'is_active')}),
    )


@admin.register(ParentReview)
class ParentReviewAdmin(ModelAdmin):
    list_display = ['id', 'parent_name', 'child_info', 'get_rating', 'content_preview', 'get_status', 'sort_order', 'created_at']
    list_filter = ['rating', 'is_active', 'created_at']
    search_fields = ['parent_name', 'child_info', 'content']
    list_display_links = ['id', 'parent_name']
    list_editable = ['sort_order']
    list_per_page = 20

    @display(description='评分', label=True)
    def get_rating(self, obj):
        if obj.rating >= 5:
            return (f'\u2605 {obj.rating}\u5206', 'success')
        elif obj.rating >= 4:
            return (f'\u2605 {obj.rating}\u5206', 'info')
        return (f'\u2605 {obj.rating}\u5206', 'warning')

    @display(description='评价内容')
    def content_preview(self, obj):
        return obj.content[:40] + '...' if len(obj.content) > 40 else obj.content

    @display(description='状态', label=True)
    def get_status(self, obj):
        return ('显示', 'success') if obj.is_active else ('隐藏', 'secondary')

    fieldsets = (
        ('基本信息', {'fields': ('parent_name', 'child_info', 'rating')}),
        ('评价内容', {'fields': ('content', 'photo')}),
        ('显示控制', {'fields': ('is_active', 'sort_order')}),
    )