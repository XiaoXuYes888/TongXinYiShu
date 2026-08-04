# -*- coding: utf-8 -*-
"""初始招聘岗位数据"""
import os
import sys
import django

# Ensure backend dir is in path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)
os.chdir(backend_dir)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.dev')
django.setup()

from jobs.models import JobPosition

if JobPosition.objects.count() == 0:
    JobPosition.objects.create(
        title='少儿美术教师',
        department='教学部',
        job_type='full_time',
        salary_range='8000-15000',
        location='北京市朝阳区艺术大街88号',
        description='负责少儿美术课程的教学工作，包括创意画、水彩、素描等多种课程。需要根据不同年龄段的孩子设计教学内容，激发孩子的艺术创造力和想象力。',
        requirements='美术、艺术教育等相关专业本科及以上学历\n具有2年以上少儿美术教学经验\n热爱儿童教育事业，有耐心和亲和力\n具备良好的沟通能力和团队协作精神\n有较强的美术功底，擅长多种绘画形式',
        benefits='五险一金\n带薪年假\n定期培训进修\n节假日福利\n员工子女课程优惠\n免费营养午餐',
        status='open',
        is_urgent=True,
        sort_order=1,
        contact_email='hr@tongxinart.com',
    )
    JobPosition.objects.create(
        title='陶艺助教（兼职）',
        department='教学部',
        job_type='part_time',
        salary_range='200-400/天',
        location='北京市朝阳区艺术大街88号',
        description='协助陶艺老师完成课堂教学，负责课前材料准备、课中辅导学员、课后整理工具等工作。适合对陶艺有兴趣、想要积累教学经验的在校生或自由职业者。',
        requirements='陶瓷艺术或相关专业在校生/毕业生\n有一定陶艺基础，能独立完成基本陶艺制作\n周末能到岗优先\n工作认真负责，有耐心',
        benefits='按课时计费\n灵活的工作时间\n陶艺技能提升机会\n表现优秀可转正',
        status='open',
        is_urgent=False,
        sort_order=2,
        contact_email='hr@tongxinart.com',
    )
    JobPosition.objects.create(
        title='课程顾问',
        department='市场部',
        job_type='full_time',
        salary_range='6000-12000',
        location='北京市朝阳区艺术大街88号',
        description='负责课程的咨询和招生工作，接待到访家长，了解孩子兴趣和需求，推荐适合的课程方案。维护良好的客户关系，定期回访已报名的家长。',
        requirements='大专及以上学历，市场营销或教育相关专业优先\n具备良好的沟通表达能力和服务意识\n有教育培训行业经验者优先\n熟练使用办公软件\n有亲和力，善于与家长和孩子沟通',
        benefits='五险一金\n底薪+绩效奖金\n带薪年假\n定期团建\n节假日福利\n员工子女课程优惠',
        status='open',
        is_urgent=False,
        sort_order=3,
        contact_email='hr@tongxinart.com',
    )
    print('成功创建3条初始岗位数据')
else:
    print(f'已有{JobPosition.objects.count()}条岗位数据，跳过初始化')
