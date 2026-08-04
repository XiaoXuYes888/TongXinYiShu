from django.db import models
from django.conf import settings


class Teacher(models.Model):
    name = models.CharField('姓名', max_length=100)
    title = models.CharField('职称', max_length=100, blank=True, default='')
    bio = models.TextField('简介', blank=True, default='')
    specialties = models.CharField('专长', max_length=200, blank=True, default='')
    avatar = models.ImageField('头像', upload_to='teachers/', blank=True, default='')
    color = models.CharField('渐变色', max_length=100, default='linear-gradient(135deg, #ff9a9e, #fecfef)')
    is_active = models.BooleanField('是否启用', default=True)
    show_on_home = models.BooleanField('首页展示', default=False, help_text='勾选后该教师将展示在首页师资团队区域')
    sort_order = models.IntegerField('排序', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '教师信息'
        verbose_name_plural = '教师信息'
        ordering = ['sort_order', '-created_at']

    def __str__(self):
        return self.name

    def get_specialties_list(self):
        return [s.strip() for s in self.specialties.split(',') if s.strip()]


class Course(models.Model):
    CATEGORY_CHOICES = [
        ('painting', '绘画'), ('handcraft', '手工'), ('calligraphy', '书法'),
        ('clay', '陶艺'), ('creative', '创意美术'), ('sketch', '素描'),
    ]
    LEVEL_CHOICES = [
        ('basic', '基础班'), ('intermediate', '进阶班'),
        ('advanced', '高级班'), ('special', '特色班'),
    ]
    AGE_GROUP_CHOICES = [
        ('3-5', '3-5岁'), ('5-7', '5-7岁'), ('7-9', '7-9岁'),
        ('9-12', '9-12岁'), ('all', '全年龄段'),
    ]
    STATUS_CHOICES = [
        ('open', '报名中'), ('full', '已满员'), ('closed', '已截止'),
    ]

    name = models.CharField('课程名称', max_length=200)
    category = models.CharField('课程分类', max_length=20, choices=CATEGORY_CHOICES)
    level = models.CharField('课程级别', max_length=20, choices=LEVEL_CHOICES, default='basic')
    age_group = models.CharField('年龄段', max_length=10, choices=AGE_GROUP_CHOICES, default='all')
    age_min = models.PositiveIntegerField('最小年龄', default=3)
    age_max = models.PositiveIntegerField('最大年龄', default=12)
    description = models.TextField('课程描述')
    goals = models.TextField('学习目标', blank=True, default='')
    cover = models.ImageField('封面图片', upload_to='courses/', blank=True, default='')
    price = models.DecimalField('价格', max_digits=8, decimal_places=2, default=0)
    original_price = models.DecimalField('原价', max_digits=8, decimal_places=2, default=0)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='courses', verbose_name='主课教师')
    teachers = models.ManyToManyField(Teacher, blank=True, related_name='multi_courses', verbose_name='授课教师')
    schedule = models.CharField('上课时间', max_length=200)
    duration = models.CharField('课时时长', max_length=50, default='90分钟/节')
    total_lessons = models.PositiveIntegerField('总课时', default=48)
    max_students = models.PositiveIntegerField('最大人数', default=30)
    hot_threshold = models.PositiveIntegerField('火热报名阈值', default=15, help_text='已确认报名人数超过此值时显示「火热报名中」，可在后台自定义')
    # current_students 由下方 property 自动计算
    status = models.CharField('报名状态', max_length=10, choices=STATUS_CHOICES, default='open')
    is_featured = models.BooleanField('是否推荐', default=False)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '课程'
        verbose_name_plural = '课程'
        ordering = ['-is_featured', '-created_at']

    def __str__(self):
        return self.name + ' (' + self.get_level_display() + ')'

    @property
    def current_students(self):
        """统计有效报名：待确认 + 已确认，排除已取消。"""
        return self.enrollments.exclude(status='cancelled').count()

    @property
    def spots_left(self):
        return max(0, self.max_students - self.current_students)

    @property
    def enrollment_status(self):
        if self.status == 'closed':
            return 'closed'
        if self.current_students >= self.max_students:
            return 'full'
        if self.current_students >= self.hot_threshold:
            return 'hot'
        return 'open'

    def get_goals_list(self):
        return [g.strip() for g in self.goals.splitlines() if g.strip()]


class CourseSchedule(models.Model):
    WEEKDAY_CHOICES = [
        (0, '周一'), (1, '周二'), (2, '周三'), (3, '周四'),
        (4, '周五'), (5, '周六'), (6, '周日'),
    ]
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='schedules', verbose_name='课程')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='教师')
    weekday = models.IntegerField('星期', choices=WEEKDAY_CHOICES, blank=True, null=True)
    custom_date = models.CharField('自定义时间', max_length=100, blank=True, default='', help_text='如：每周六、隔周三、协商安排等。留空则使用星期字段')
    start_time = models.TimeField('开始时间', blank=True, null=True)
    end_time = models.TimeField('结束时间', blank=True, null=True)
    time_desc = models.CharField('时间段描述', max_length=100, blank=True, default='', help_text='如：上午9:00-11:00、每节课2小时等。留空则使用开始/结束时间')
    room = models.CharField('教室', max_length=50, blank=True, default='')
    is_active = models.BooleanField('是否启用', default=True)

    class Meta:
        verbose_name = '课程排期'
        verbose_name_plural = '课程排期'
        ordering = ['weekday', 'start_time']

    def __str__(self):
        return self.course.name + ' - ' + self.get_display_time()

    def get_display_time(self):
        """灵活展示时间"""
        parts = [self.course.name]
        # 日期部分
        if self.custom_date:
            parts.append(self.custom_date)
        elif self.weekday is not None:
            parts.append(self.get_weekday_display())
        # 时间部分
        if self.time_desc:
            parts.append(self.time_desc)
        elif self.start_time and self.end_time:
            parts.append(str(self.start_time)[:5] + '-' + str(self.end_time)[:5])
        return ' '.join(parts)


class Enrollment(models.Model):
    STATUS_CHOICES = [
        ('pending', '待确认'), ('confirmed', '已确认'), ('cancelled', '已取消'),
    ]
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments', verbose_name='课程')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments', verbose_name='用户')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='教师')
    child_name = models.CharField('孩子姓名', max_length=50)
    child_age = models.PositiveIntegerField('孩子年龄')
    parent_phone = models.CharField('家长电话', max_length=11)
    message = models.TextField('留言', blank=True, default='')
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField('报名时间', auto_now_add=True)

    class Meta:
        verbose_name = '报名记录'
        verbose_name_plural = '报名记录'
        ordering = ['-created_at']

    def __str__(self):
        return self.child_name + ' - ' + self.course.name


class ParentReview(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]
    parent_name = models.CharField('家长姓名', max_length=50)
    child_info = models.CharField('孩子信息', max_length=100, blank=True, default='')
    rating = models.IntegerField('评分', choices=RATING_CHOICES, default=5)
    content = models.TextField('评价内容')
    photo = models.URLField('照片', blank=True, default='')
    is_active = models.BooleanField('是否显示', default=True)
    sort_order = models.IntegerField('排序', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '家长评价'
        verbose_name_plural = '家长评价'
        ordering = ['sort_order', '-created_at']

    def __str__(self):
        return self.parent_name + ' - ' + self.content[:30]
