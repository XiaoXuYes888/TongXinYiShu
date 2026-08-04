from django.db import models


class SiteConfig(models.Model):
    """站点全局配置（单例）。

    面向多租户场景：每个租户站点的联系信息、品牌信息、社交渠道都应在此维护，
    而不是写死在前端。前端只通过 /api/siteconfig/ 读取。
    """

    # ---------- 品牌 / 基本信息 ----------
    site_name = models.CharField('站点名称', max_length=100, default='童心艺术殿')
    site_name_en = models.CharField('站点名称（英文）', max_length=100, blank=True, default='Children Art Gallery')
    slogan = models.CharField('品牌口号', max_length=200, blank=True, default='让每个孩子的艺术天赋自由绽放')
    slogan_en = models.CharField('品牌口号（英文）', max_length=200, blank=True, default='Where every child\u2019s art talent blooms')
    logo = models.ImageField('站点 Logo', upload_to='siteconfig/', blank=True, default='', help_text='可选，留空则使用文字 Logo')
    favicon = models.ImageField('站点图标 Favicon', upload_to='siteconfig/', blank=True, default='')
    primary_color = models.CharField('主题主色', max_length=20, blank=True, default='#ff6b6b', help_text='如 #ff6b6b')

    # ---------- 联系信息 ----------
    customer_service_phone = models.CharField('客服电话', max_length=50, default='400-888-6666')
    customer_service_email = models.EmailField('客服邮箱', default='info@tongxinart.com')
    recruitment_email = models.EmailField('招聘投递邮箱', blank=True, default='hr@tongxinart.com', help_text='招聘简历投递邮箱，前端 Join 页使用')
    address = models.CharField('地址', max_length=200, default='北京市朝阳区艺术大街88号')
    address_en = models.CharField('地址（英文）', max_length=200, blank=True, default='88 Art Street, Chaoyang, Beijing')
    work_hours = models.CharField('工作时间', max_length=100, default='周二-周日 9:00-18:00')
    work_hours_en = models.CharField('工作时间（英文）', max_length=100, blank=True, default='Tue-Sun 9:00-18:00')

    # ---------- 社交 / 关注 ----------
    wechat_qr = models.ImageField('微信公众号二维码', upload_to='siteconfig/', blank=True, default='', help_text='公众号二维码图片')
    wechat_id = models.CharField('微信号', max_length=100, blank=True, default='')
    weibo_url = models.URLField('微博链接', blank=True, default='')
    douyin_url = models.URLField('抖音链接', blank=True, default='')
    xiaohongshu_url = models.URLField('小红书链接', blank=True, default='')

    # ---------- 备案 / 法律 ----------
    icp_record = models.CharField('ICP 备案号', max_length=100, blank=True, default='', help_text='如：京ICP备2026000000号')
    copyright_text = models.CharField('版权信息', max_length=200, blank=True, default='2026 童心艺术殿')

    updated_at = models.DateTimeField('更新时间', auto_now=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '站点配置'
        verbose_name_plural = '站点配置'

    def __str__(self):
        return self.site_name or '站点配置'

    @classmethod
    def get_solo(cls):
        """返回站点唯一配置实例，不存在则自动创建一条默认配置。"""
        obj, _created = cls.objects.get_or_create(pk=1, defaults={'pk': 1})
        return obj


# 站点素材库默认 key 与默认外链。key 命名：bg.<页面>.<用途>。
# 前端通过 asset(key) 取值：优先用上传的 image，其次用外链 image_url，
# 都没有则回退到这里的 default。
ASSET_DEFAULTS = {
    'bg.hero.purple': 'https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?w=1920&q=80',
    'bg.hero.art': 'https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=1920&q=80',
    'bg.hero.gallery': 'https://images.unsplash.com/photo-1579783902614-a3fb3927b6a5?w=1920&q=80',
    'bg.hero.workshop': 'https://images.unsplash.com/photo-1423666639041-f56000c27a9a?w=1920&q=80',
    'bg.section.art': 'https://images.unsplash.com/photo-1544717305-2782549b5136?w=1920&q=80',
    'bg.section.canvas': 'https://images.unsplash.com/photo-1482784160689-4d2d7f29e02b?w=1920&q=80',
    'bg.cta.purple': 'https://images.unsplash.com/photo-1523050854058-8df90110c476?w=1920&q=80',
    'bg.hero.kids': 'https://images.unsplash.com/photo-1529156069898-49953e39b3ac?w=1920&q=80',
}


class SiteAsset(models.Model):
    """站点素材（背景图等）。面向多租户：每个租户可在后台替换页面背景图，
    不必改前端代码。前端按 key 取值。"""

    key = models.CharField('素材键', max_length=100, unique=True, help_text='语义化键，如 bg.hero.purple')
    image = models.ImageField('图片文件（优先）', upload_to='siteconfig/assets/', blank=True, default='')
    image_url = models.URLField('图片外链（无文件时使用）', blank=True, default='')
    description = models.CharField('说明', max_length=200, blank=True, default='')
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '站点素材'
        verbose_name_plural = '站点素材'
        ordering = ['key']

    def __str__(self):
        return self.key

    @classmethod
    def resolve(cls, key):
        """返回某 key 的最终可用地址：上传文件 > 外链 > ASSET_DEFAULTS。空字符串表示无。"""
        try:
            asset = cls.objects.get(key=key)
            if asset.image:
                return asset.image.url
            if asset.image_url:
                return asset.image_url
        except cls.DoesNotExist:
            pass
        return ASSET_DEFAULTS.get(key, '')


class SiteBanner(models.Model):
    """首页轮播图。后台维护，前端按 sort_order 展示。"""

    title = models.CharField('标题', max_length=100, blank=True, default='')
    subtitle = models.CharField('副标题/描述', max_length=200, blank=True, default='')
    image = models.ImageField('图片文件（优先）', upload_to='siteconfig/banners/', blank=True, default='')
    image_url = models.URLField('图片外链（无文件时使用）', blank=True, default='')
    link = models.CharField('点击跳转', max_length=200, blank=True, default='', help_text='如 /courses')
    is_active = models.BooleanField('启用', default=True)
    sort_order = models.IntegerField('排序', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '首页轮播'
        verbose_name_plural = '首页轮播'
        ordering = ['sort_order', '-created_at']

    def __str__(self):
        return self.title or '轮播图'

    def resolve_image(self):
        if self.image:
            return self.image.url
        if self.image_url:
            return self.image_url
        return ''


class SiteStat(models.Model):
    """首页统计数字。后台维护，前端按 sort_order 展示。"""

    number = models.CharField('数字', max_length=20, default='500+')
    label = models.CharField('说明', max_length=50, default='作品')
    label_en = models.CharField('说明（英文）', max_length=50, blank=True, default='Works')
    is_active = models.BooleanField('启用', default=True)
    sort_order = models.IntegerField('排序', default=0)

    class Meta:
        verbose_name = '首页统计'
        verbose_name_plural = '首页统计'
        ordering = ['sort_order', 'id']

    def __str__(self):
        return f'{self.number} {self.label}'
