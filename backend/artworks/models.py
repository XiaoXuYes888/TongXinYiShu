# -*- coding: utf-8 -*-
from django.db import models


class Category(models.Model):
    name = models.CharField('分类名称', max_length=100)
    description = models.TextField('分类描述', blank=True, default='')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '作品分类'
        verbose_name_plural = '作品分类'
        ordering = ['name']

    def __str__(self):
        return self.name


class Artwork(models.Model):
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('published', '已发布'),
        ('archived', '已归档'),
    ]

    title = models.CharField('作品标题', max_length=200)
    artist_name = models.CharField('作者姓名', max_length=100)
    artist_age = models.PositiveIntegerField('作者年龄')
    description = models.TextField('作品描述', blank=True, default='')
    image = models.ImageField('作品图片', upload_to='artworks/%Y/%m/')
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL,
        null=True, blank=True, verbose_name='所属分类'
    )
    status = models.CharField(
        '展示状态', max_length=20,
        choices=STATUS_CHOICES,
        default='published'
    )
    likes = models.PositiveIntegerField('点赞数', default=0)
    views = models.PositiveIntegerField('浏览数', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '艺术作品'
        verbose_name_plural = '艺术作品'
        ordering = ['-created_at']

    def __str__(self):
        return self.title + ' - ' + self.artist_name + '(' + str(self.artist_age) + '岁)'