from django.contrib import admin
from django.contrib import messages
from django.urls import reverse
from django.shortcuts import redirect
from unfold.admin import ModelAdmin
from unfold.widgets import UnfoldAdminColorInputWidget, UnfoldAdminImageFieldWidget

from .models import SiteConfig, SiteAsset, SiteBanner, SiteStat


@admin.register(SiteConfig)
class SiteConfigAdmin(ModelAdmin):
    """站点配置（单例）：后台只允许编辑唯一一条记录。"""

    list_display = ['site_name', 'customer_service_phone', 'address', 'work_hours', 'updated_at']
    list_per_page = 20

    fieldsets = (
        ('品牌 / 基本信息', {
            'description': '站点名称、口号、Logo、图标和主题色。所有页面都会读取这里的配置。',
            'fields': ('site_name', 'site_name_en', 'slogan', 'slogan_en', 'logo', 'favicon', 'primary_color'),
        }),
        ('联系信息', {
            'description': '展示在页脚「联系我们」和反馈页的联系方式。',
            'fields': ('customer_service_phone', 'customer_service_email', 'recruitment_email', 'address', 'address_en', 'work_hours', 'work_hours_en'),
        }),
        ('社交 / 关注', {
            'description': '微信二维码、公众号 ID 及外部社交平台链接。',
            'fields': ('wechat_qr', 'wechat_id', 'weibo_url', 'douyin_url', 'xiaohongshu_url'),
        }),
        ('备案 / 法律', {
            'description': '网站底部展示的备案号和版权信息。',
            'fields': ('icp_record', 'copyright_text'),
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    readonly_fields = ['created_at', 'updated_at']

    # 强制指定 widget：
    # - logo/favicon/wecahat_qr 用 unfold 图片字段 widget，自带预览
    # - primary_color 用 HTML5 颜色选择器，避免手输错误色号（如 #fff6b6b）
    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name in ('logo', 'favicon', 'wechat_qr'):
            kwargs['widget'] = UnfoldAdminImageFieldWidget(
                attrs={'class': 'admin-image-field-with-preview'}
            )
            return db_field.formfield(**kwargs)
        if db_field.name == 'primary_color':
            kwargs['widget'] = UnfoldAdminColorInputWidget()
            return db_field.formfield(**kwargs)
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    # 单例：禁止新增、删除
    def has_add_permission(self, request):
        return not SiteConfig.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        # 进入列表页时，直接跳转到唯一配置记录的编辑页
        obj = SiteConfig.get_solo()
        return redirect(reverse('admin:siteconfig_siteconfig_change', args=[obj.pk]))

    def response_change(self, request, obj):
        # 保存后留在编辑页，而不是跳回列表
        messages.success(request, '站点配置已保存')
        return redirect(reverse('admin:siteconfig_siteconfig_change', args=[obj.pk]))


@admin.register(SiteAsset)
class SiteAssetAdmin(ModelAdmin):
    """站点素材库：后台可维护页面背景图等。前端按 key 读取。"""

    list_display = ['key', 'description', 'get_preview', 'updated_at']
    search_fields = ['key', 'description']
    list_display_links = ['key']
    list_editable = ['description']
    list_per_page = 50
    ordering = ['key']

    fieldsets = (
        ('基本信息', {'fields': ('key', 'description')}),
        ('图片', {'fields': ('image', 'image_url')}),
        ('时间', {'fields': ('updated_at',), 'classes': ('collapse',)}),
    )
    readonly_fields = ['updated_at']

    def get_preview(self, obj):
        from django.utils.html import format_html
        url = SiteAsset.resolve(obj.key) if obj.key else ''
        if url:
            return format_html('<img src="{}" style="max-height:60px;max-width:120px;object-fit:cover;border-radius:4px;" />', url)
        return '-'
    get_preview.short_description = '预览'

@admin.register(SiteBanner)
class SiteBannerAdmin(ModelAdmin):
    list_display = ['title', 'get_preview', 'link', 'is_active', 'sort_order', 'updated_at']
    list_filter = ['is_active']
    search_fields = ['title', 'subtitle']
    list_display_links = ['title']
    list_editable = ['sort_order', 'is_active']
    list_per_page = 30
    fieldsets = (
        ('文案', {'fields': ('title', 'subtitle', 'link')}),
        ('图片', {'fields': ('image', 'image_url')}),
        ('状态', {'fields': ('is_active', 'sort_order')}),
    )

    def get_preview(self, obj):
        from django.utils.html import format_html
        url = obj.resolve_image()
        if url:
            return format_html('<img src="{}" style="max-height:50px;max-width:120px;object-fit:cover;border-radius:4px;" />', url)
        return '-'
    get_preview.short_description = '预览'


@admin.register(SiteStat)
class SiteStatAdmin(ModelAdmin):
    list_display = ['id', 'number', 'label', 'label_en', 'is_active', 'sort_order']
    list_display_links = ['id']
    list_editable = ['number', 'label', 'label_en', 'is_active', 'sort_order']
    list_per_page = 20
    fieldsets = (
        ('内容', {'fields': ('number', 'label', 'label_en')}),
        ('状态', {'fields': ('is_active', 'sort_order')}),
    )
