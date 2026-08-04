# -*- coding: utf-8 -*-
from rest_framework import serializers
from .models import JobPosition


class JobPositionSerializer(serializers.ModelSerializer):
    job_type_display = serializers.CharField(source='get_job_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    requirements_list = serializers.SerializerMethodField()
    benefits_list = serializers.SerializerMethodField()

    class Meta:
        model = JobPosition
        fields = [
            'id', 'title', 'department', 'job_type', 'job_type_display',
            'salary_range', 'location', 'description', 'requirements',
            'requirements_list', 'benefits', 'benefits_list',
            'status', 'status_display', 'is_urgent',
            'contact_email', 'published_at', 'updated_at',
        ]
        read_only_fields = ['id', 'published_at', 'updated_at']

    def get_requirements_list(self, obj):
        return obj.get_requirements_list()

    def get_benefits_list(self, obj):
        return obj.get_benefits_list()
