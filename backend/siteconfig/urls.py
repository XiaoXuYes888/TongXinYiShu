from django.urls import path
from .views import SiteConfigView, SiteAssetsView, SiteBannerListView, SiteStatListView

urlpatterns = [
    path('', SiteConfigView.as_view(), name='siteconfig-detail'),
    path('assets/', SiteAssetsView.as_view(), name='siteconfig-assets'),
    path('banners/', SiteBannerListView.as_view(), name='siteconfig-banners'),
    path('stats/', SiteStatListView.as_view(), name='siteconfig-stats'),
]
