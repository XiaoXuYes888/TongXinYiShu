from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('parent', '家长'),
        ('teacher', '教师'),
        ('admin', '管理员'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='用户')
    phone = models.CharField('手机号', max_length=11, blank=True, default='')
    role = models.CharField('角色', max_length=20, choices=ROLE_CHOICES, default='parent')
    avatar = models.ImageField('头像', upload_to='avatars/', blank=True, default='')
    child_name = models.CharField('孩子姓名', max_length=50, blank=True, default='')
    child_age = models.PositiveIntegerField('孩子年龄', blank=True, null=True)
    is_vip = models.BooleanField('VIP会员', default=False)
    vip_expires_at = models.DateTimeField('VIP到期时间', blank=True, null=True)
    created_at = models.DateTimeField('注册时间', auto_now_add=True)

    class Meta:
        verbose_name = '用户信息'
        verbose_name_plural = '用户信息'

    def __str__(self):
        return self.user.username


class Feedback(models.Model):
    TYPE_CHOICES = [
        ('course', '课程建议'),
        ('teaching', '教学质量'),
        ('environment', '环境设施'),
        ('service', '服务态度'),
        ('other', '其他'),
    ]
    name = models.CharField('姓名', max_length=50)
    phone = models.CharField('联系电话', max_length=11, blank=True, default='')
    feedback_type = models.CharField('反馈类型', max_length=20, choices=TYPE_CHOICES, default='other')
    content = models.TextField('反馈内容')
    created_at = models.DateTimeField('提交时间', auto_now_add=True)

    class Meta:
        verbose_name = '意见反馈'
        verbose_name_plural = '意见反馈'
        ordering = ['-created_at']

    def __str__(self):
        return self.name + ' - ' + self.get_feedback_type_display()
