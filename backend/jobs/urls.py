# -*- coding: utf-8 -*-
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobPositionViewSet

router = DefaultRouter()
router.register(r'list', JobPositionViewSet, basename='job')

urlpatterns = [
    path('', include(router.urls)),
]
