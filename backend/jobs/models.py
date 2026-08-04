# -*- coding: utf-8 -*-
from django.db import models


class JobPosition(models.Model):
    """招聘岗位"""
    TYPE_CHOICES = [
        ('full_time', '全职'),
        ('part_time', '兼职'),
        ('intern', '实习'),
    ]
    STATUS_CHOICES = [
        ('open', '招聘中'),
        ('closed', '已关闭'),
    ]

    title = models.CharField('岗位名称', max_length=200)
    department = models.CharField('所属部门', max_length=100, blank=True, default='')
    job_type = models.CharField('工作类型', max_length=20, choices=TYPE_CHOICES, default='full_time')
    salary_range = models.CharField('薪资范围', max_length=100, blank=True, default='', help_text='如：8000-12000')
    location = models.CharField('工作地点', max_length=200, default='北京市朝阳区')
    description = models.TextField('岗位描述')
    requirements = models.TextField('任职要求', blank=True, default='', help_text='每行一条要求')
    benefits = models.TextField('福利待遇', blank=True, default='', help_text='每行一条福利')
    status = models.CharField('状态', max_length=10, choices=STATUS_CHOICES, default='open')
    is_urgent = models.BooleanField('紧急招聘', default=False)
    sort_order = models.IntegerField('排序', default=0)
    contact_email = models.EmailField('联系邮箱', default='hr@tongxinart.com')
    published_at = models.DateTimeField('发布时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '招聘岗位'
        verbose_name_plural = '招聘岗位'
        ordering = ['sort_order', '-published_at']

    def __str__(self):
        return f'{self.title} ({self.get_job_type_display()})'

    def get_requirements_list(self):
        return [r.strip() for r in self.requirements.splitlines() if r.strip()]

    def get_benefits_list(self):
        return [b.strip() for b in self.benefits.splitlines() if b.strip()]
