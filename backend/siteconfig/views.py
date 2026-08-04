from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SiteConfig, SiteAsset, SiteBanner, SiteStat, ASSET_DEFAULTS
from .serializers import SiteConfigSerializer, SiteBannerSerializer, SiteStatSerializer


class SiteConfigView(generics.RetrieveAPIView):
    """前台站点配置（只读，无需登录）。"""
    serializer_class = SiteConfigSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        return SiteConfig.get_solo()


class SiteAssetsView(APIView):
    """站点素材库（背景图等），按 key 返回 {key: url}。

    解析顺序：上传文件 > 外链 > ASSET_DEFAULTS。前端用 asset(key) 取值，
    缺失的 key 会拿到空字符串。
    """
    permission_classes = [AllowAny]

    def get(self, request):
        # 数据库里配置过的 key
        result = {}
        for asset in SiteAsset.objects.all():
            result[asset.key] = SiteAsset.resolve(asset.key)
        # 补齐默认 key（确保前端拿得到兜底外链）
        for key in ASSET_DEFAULTS:
            result.setdefault(key, SiteAsset.resolve(key))
        return Response(result)


class SiteBannerListView(generics.ListAPIView):
    """首页轮播（只读，按 sort_order 返回启用项）。"""
    serializer_class = SiteBannerSerializer
    pagination_class = None
    permission_classes = [AllowAny]

    def get_queryset(self):
        return SiteBanner.objects.filter(is_active=True)


class SiteStatListView(generics.ListAPIView):
    """首页统计数字（只读，按 sort_order 返回启用项）。"""
    serializer_class = SiteStatSerializer
    pagination_class = None
    permission_classes = [AllowAny]

    def get_queryset(self):
        return SiteStat.objects.filter(is_active=True)
