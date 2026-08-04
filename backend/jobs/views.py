# -*- coding: utf-8 -*-
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import JobPosition
from .serializers import JobPositionSerializer


class JobPositionViewSet(viewsets.ReadOnlyModelViewSet):
    """前台只展示招聘中的岗位"""
    serializer_class = JobPositionSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return JobPosition.objects.filter(status='open')
