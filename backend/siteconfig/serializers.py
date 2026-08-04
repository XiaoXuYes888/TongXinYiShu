from rest_framework import serializers
from .models import SiteConfig, SiteBanner, SiteStat


class SiteConfigSerializer(serializers.ModelSerializer):
    """前台只读序列化：返回站点配置（单例）。"""
    logo_url = serializers.SerializerMethodField()
    favicon_url = serializers.SerializerMethodField()
    wechat_qr_url = serializers.SerializerMethodField()

    class Meta:
        model = SiteConfig
        fields = [
            'site_name', 'site_name_en', 'slogan', 'slogan_en',
            'logo_url', 'favicon_url', 'primary_color',
            'customer_service_phone', 'customer_service_email',
            'recruitment_email', 'address', 'address_en', 'work_hours', 'work_hours_en',
            'wechat_qr_url', 'wechat_id', 'weibo_url', 'douyin_url', 'xiaohongshu_url',
            'icp_record', 'copyright_text',
        ]

    def _abs_url(self, file_field):
        if not file_field:
            return ''
        try:
            return file_field.url
        except Exception:
            return ''

    def get_logo_url(self, obj):
        return self._abs_url(obj.logo)

    def get_favicon_url(self, obj):
        return self._abs_url(obj.favicon)

    def get_wechat_qr_url(self, obj):
        return self._abs_url(obj.wechat_qr)


class SiteBannerSerializer(serializers.ModelSerializer):
    image_url_resolved = serializers.SerializerMethodField()

    class Meta:
        model = SiteBanner
        fields = ['id', 'title', 'subtitle', 'image_url_resolved', 'link', 'sort_order']

    def get_image_url_resolved(self, obj):
        return obj.resolve_image()


class SiteStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteStat
        fields = ['id', 'number', 'label', 'label_en', 'sort_order']
