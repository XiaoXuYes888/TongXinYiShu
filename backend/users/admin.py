# -*- coding: utf-8 -*-
from django import forms
from django.contrib import admin, messages
from django.contrib.auth.models import User, Group, Permission
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.hashers import make_password
from django.shortcuts import redirect, render
from django.urls import path, reverse
from django.utils.translation import gettext_lazy as _
from unfold.admin import ModelAdmin, StackedInline
from unfold.decorators import display
from unfold.widgets import UnfoldAdminCheckboxSelectMultipleWidget

from .models import UserProfile, Feedback


# ============================================
# Helper: Chinese permission label
# ============================================
ACTION_MAP = {
    'add': '新增',
    'change': '修改',
    'delete': '删除',
    'view': '查看',
}


def permission_label(obj):
    action = obj.codename.split('_')[0]
    action_cn = ACTION_MAP.get(action, action)
    ct = obj.content_type
    model_class = ct.model_class()
    model_cn = str(model_class._meta.verbose_name) if model_class else ct.model
    return f'{model_cn} - {action_cn}'


# ============================================
# Reset Password Form
# ============================================
class ResetPasswordForm(forms.Form):
    new_password = forms.CharField(
        label='新密码',
        widget=forms.PasswordInput(attrs={'class': 'vTextField', 'placeholder': '请输入新密码（至少6位）'}),
        min_length=6,
        help_text='请输入新密码，长度至少6位',
    )
    confirm_password = forms.CharField(
        label='确认密码',
        widget=forms.PasswordInput(attrs={'class': 'vTextField', 'placeholder': '请再次输入新密码'}),
        min_length=6,
        help_text='请再次输入新密码',
    )

    def clean(self):
        cleaned_data = super().clean()
        new_pwd = cleaned_data.get('new_password')
        confirm_pwd = cleaned_data.get('confirm_password')
        if new_pwd and confirm_pwd and new_pwd != confirm_pwd:
            raise forms.ValidationError('两次输入的密码不一致，请重新输入')
        return cleaned_data


class UserProfileInline(StackedInline):
    model = UserProfile
    can_delete = True
    verbose_name = '用户资料'
    verbose_name_plural = '用户资料'
    extra = 0
    fields = ['phone', 'role', 'avatar', 'child_name', 'child_age', 'is_vip', 'vip_expires_at']


# Unregister default User and Group admins first
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

try:
    admin.site.unregister(Group)
except admin.sites.NotRegistered:
    pass


# ============================================
# Group Form - checkbox permissions (all Chinese)
# ============================================
class GroupAdminForm(forms.ModelForm):
    permissions = forms.ModelMultipleChoiceField(
        label='权限',
        queryset=Permission.objects.select_related('content_type').order_by(
            'content_type__app_label', 'content_type__model', 'codename'
        ),
        widget=UnfoldAdminCheckboxSelectMultipleWidget,
        required=False,
    )

    class Meta:
        model = Group
        fields = ['name', 'permissions']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['permissions'].label_from_instance = permission_label


# ============================================
# User Form - checkbox groups & permissions (all Chinese)
# ============================================
class CustomUserChangeForm(forms.ModelForm):
    groups = forms.ModelMultipleChoiceField(
        label='用户组',
        queryset=Group.objects.all(),
        widget=UnfoldAdminCheckboxSelectMultipleWidget,
        required=False,
    )
    user_permissions = forms.ModelMultipleChoiceField(
        label='用户权限',
        queryset=Permission.objects.select_related('content_type').order_by(
            'content_type__app_label', 'content_type__model', 'codename'
        ),
        widget=UnfoldAdminCheckboxSelectMultipleWidget,
        required=False,
    )

    class Meta:
        model = User
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['user_permissions'].label_from_instance = permission_label


# ============================================
# Custom User Admin with Reset Password
# ============================================
class CustomUserAdmin(BaseUserAdmin, ModelAdmin):
    form = CustomUserChangeForm
    inlines = [UserProfileInline]
    list_display = ['id', 'username', 'email', 'get_phone', 'get_role', 'get_vip_status', 'is_active', 'is_staff', 'date_joined']
    list_filter = ['is_active', 'is_staff', 'is_superuser', 'profile__role', 'date_joined']
    search_fields = ['username', 'email', 'profile__phone', 'profile__child_name']
    list_display_links = ['id', 'username']
    list_per_page = 20
    date_hierarchy = 'date_joined'
    list_editable = ['is_active']
    actions = ['action_reset_password']

    @display(description='手机号')
    def get_phone(self, obj):
        return obj.profile.phone if hasattr(obj, 'profile') else '-'

    @display(description='角色', label=True)
    def get_role(self, obj):
        if hasattr(obj, 'profile'):
            role_map = {
                'parent': ('家长', 'info'),
                'teacher': ('教师', 'success'),
                'admin': ('管理员', 'warning'),
            }
            val = role_map.get(obj.profile.role, (obj.profile.role, 'info'))
            return val
        return '-'

    @display(description='VIP', label=True)
    def get_vip_status(self, obj):
        if hasattr(obj, 'profile') and obj.profile.is_vip:
            return ('VIP会员', 'success')
        return ('普通用户', 'secondary')

    fieldsets = (
        ('登录信息', {'fields': ('username',)}),
        ('个人信息', {'fields': ('email', 'first_name', 'last_name')}),
        ('权限设置', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',),
        }),
        ('重要日期', {'fields': ('last_login', 'date_joined'), 'classes': ('collapse',)}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2'),
        }),
    )

    # ---- 重置密码：自定义 URL ----
    def get_urls(self):
        custom_urls = [
            path(
                '<path:object_id>/reset-password/',
                self.admin_site.admin_view(self.reset_password_view),
                name='users_user_reset_password',
            ),
            path(
                'batch-reset-password/',
                self.admin_site.admin_view(self.batch_reset_password_view),
                name='users_user_batch_reset_password',
            ),
        ]
        return custom_urls + super().get_urls()

    def reset_password_view(self, request, object_id):
        user = self.get_object(request, object_id)
        if user is None:
            messages.error(request, f'用户不存在')
            return redirect('../')

        if request.method == 'POST':
            form = ResetPasswordForm(request.POST)
            if form.is_valid():
                new_password = form.cleaned_data['new_password']
                user.set_password(new_password)
                user.save()
                messages.success(request, f'已成功重置用户「{user.username}」的密码')
                return redirect('../../')
            else:
                for error in form.errors.values():
                    messages.error(request, error.as_text())
        else:
            form = ResetPasswordForm()

        context = {
            **self.admin_site.each_context(request),
            'title': f'重置密码 - {user.username}',
            'user_obj': user,
            'form': form,
            'opts': self.model._meta,
            'object_id': object_id,
            'has_view_permission': self.has_view_permission(request, user),
        }
        return render(request, 'admin/reset_password.html', context)

    # ---- 用户编辑页顶部按钮 ----
    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['reset_password_url'] = reverse(
            'admin:users_user_reset_password', args=[object_id]
        )
        return super().change_view(request, object_id, form_url, extra_context=extra_context)

    # ---- 重置密码：列表页 action ----
    @admin.action(description='重置所选用户的密码')
    def action_reset_password(self, request, queryset):
        selected = list(queryset.values_list('pk', flat=True))
        if len(selected) == 1:
            return redirect(
                reverse('admin:users_user_reset_password', args=[selected[0]])
            )
        # 多个用户时，跳转到批量重置页面
        from django.http import QueryDict
        ids = ','.join(str(pk) for pk in selected)
        return redirect(
            reverse('admin:users_user_batch_reset_password') + '?ids=' + ids
        )

    def batch_reset_password_view(self, request):
        ids_str = request.GET.get('ids', '') or request.POST.get('ids', '')
        ids = [int(x) for x in ids_str.split(',') if x.strip().isdigit()]
        queryset = User.objects.filter(pk__in=ids)

        if request.method == 'POST':
            new_password = request.POST.get('new_password', '').strip()
            confirm_password = request.POST.get('confirm_password', '').strip()
            if not new_password or len(new_password) < 6:
                messages.error(request, '密码长度至少6位')
            elif new_password != confirm_password:
                messages.error(request, '两次输入的密码不一致')
            else:
                count = 0
                for user in queryset:
                    user.set_password(new_password)
                    user.save()
                    count += 1
                messages.success(request, f'已成功重置 {count} 个用户的密码')
                return redirect('../')

        context = {
            **self.admin_site.each_context(request),
            'title': f'批量重置密码（{queryset.count()} 个用户）',
            'queryset': queryset,
            'ids': ids_str,
            'opts': self.model._meta,
        }
        return render(request, 'admin/batch_reset_password.html', context)


class CustomGroupAdmin(ModelAdmin):
    form = GroupAdminForm
    list_display = ['id', 'name', 'get_user_count', 'get_permissions_count']
    search_fields = ['name']
    list_display_links = ['id', 'name']
    list_per_page = 20

    @display(description='用户数')
    def get_user_count(self, obj):
        return obj.user_set.count()

    @display(description='权限数')
    def get_permissions_count(self, obj):
        return obj.permissions.count()

    fieldsets = (
        ('基本信息', {'fields': ('name',)}),
        ('权限设置', {'fields': ('permissions',)}),
    )


@admin.register(Feedback)
class FeedbackAdmin(ModelAdmin):
    list_display = ['id', 'name', 'phone', 'get_feedback_type', 'content_preview', 'created_at']
    list_filter = ['feedback_type', 'created_at']
    search_fields = ['name', 'phone', 'content']
    list_display_links = ['id', 'name']
    list_per_page = 20
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at']

    @display(description='反馈类型', label=True)
    def get_feedback_type(self, obj):
        type_map = {
            'course': ('课程建议', 'info'),
            'teaching': ('教学质量', 'warning'),
            'environment': ('环境设施', 'success'),
            'service': ('服务态度', 'primary'),
            'other': ('其他', 'secondary'),
        }
        return type_map.get(obj.feedback_type, (obj.feedback_type, 'info'))

    @display(description='反馈内容')
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content

    fieldsets = (
        ('基本信息', {'fields': ('name', 'phone', 'feedback_type')}),
        ('反馈内容', {'fields': ('content',)}),
        ('时间信息', {'fields': ('created_at',), 'classes': ('collapse',)}),
    )


# Register User and Group with custom admins
admin.site.register(User, CustomUserAdmin)
admin.site.register(Group, CustomGroupAdmin)