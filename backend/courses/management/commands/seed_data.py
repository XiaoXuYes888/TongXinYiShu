from django.core.management.base import BaseCommand
from courses.models import Teacher, Course, CourseSchedule


class Command(BaseCommand):
    help = 'Seed database'

    def handle(self, *args, **options):
        self.stdout.write('Seeding teachers...')
        teachers_data = [
            {'name': '李小花', 'title': '儿童绘画高级教师', 'bio': '10年儿童美术教育经验，毕业于北京师范大学美术教育专业', 'specialties': '绘画,创意美术', 'color': 'linear-gradient(135deg, #ff9a9e, #fecfef)', 'sort_order': 1},
            {'name': '王老师', 'title': '手工艺术指导师', 'bio': '毕业于中央美术学院，专注少儿手工创意教学8年', 'specialties': '手工,陶艺', 'color': 'linear-gradient(135deg, #a18cd1, #fbc2eb)', 'sort_order': 2},
            {'name': '张老师', 'title': '书法高级教师', 'bio': '中国书法家协会会员，20年书法教学经验', 'specialties': '书法,国画', 'color': 'linear-gradient(135deg, #ffecd2, #fcb69f)', 'sort_order': 3},
            {'name': '刘老师', 'title': '素描与造型教师', 'bio': '美术学院硕士毕业，擅长引导9-12岁孩子系统学习素描', 'specialties': '素描,速写', 'color': 'linear-gradient(135deg, #89f7fe, #66a6ff)', 'sort_order': 4},
            {'name': '赵老师', 'title': '创意美术启蒙教师', 'bio': '儿童心理学专业背景，融合多种材料和技法', 'specialties': '创意美术,启蒙', 'color': 'linear-gradient(135deg, #43e97b, #38f9d7)', 'sort_order': 5},
            {'name': '陈老师', 'title': '陶艺高级教师', 'bio': '景德镇陶瓷学院毕业，10年陶艺教学经验', 'specialties': '陶艺,手工', 'color': 'linear-gradient(135deg, #f093fb, #f5576c)', 'sort_order': 6},
        ]
        teachers = {}
        for d in teachers_data:
            t, _ = Teacher.objects.get_or_create(name=d['name'], defaults=d)
            teachers[d['name']] = t

        self.stdout.write('Seeding courses...')
        courses_data = [
            {'name': '彩虹儿童画-基础班', 'category': 'painting', 'level': 'basic', 'age_group': '3-5', 'age_min': 3, 'age_max': 5, 'description': '通过趣味游戏和故事引导孩子认识色彩，培养对美的感知力。适合3-5岁零基础小朋友。', 'goals': '认识基本色彩\n学会使用画笔\n完成简单涂鸦作品', 'teacher': '李小花', 'schedule': '每周六 9:00-10:30', 'duration': '90分钟/节', 'total_lessons': 48, 'price': 1280, 'original_price': 1680, 'max_students': 12, 'current_students': 8, 'is_featured': True},
            {'name': '彩虹儿童画-进阶班', 'category': 'painting', 'level': 'intermediate', 'age_group': '5-7', 'age_min': 5, 'age_max': 7, 'description': '在基础班基础上，学习更多绘画技法和色彩搭配，提升创造力和表现力。', 'goals': '掌握色彩搭配\n学习简单构图\n独立完成创意画作', 'teacher': '李小花', 'schedule': '每周六 14:00-15:30', 'duration': '90分钟/节', 'total_lessons': 48, 'price': 1580, 'original_price': 1980, 'max_students': 12, 'current_students': 6},
            {'name': '创意手工坊-基础班', 'category': 'handcraft', 'level': 'basic', 'age_group': '5-7', 'age_min': 5, 'age_max': 7, 'description': '用各种材料制作手工作品，锻炼孩子的动手能力和创造力。', 'goals': '学习基本手工技巧\n培养空间想象力\n完成多种材料作品', 'teacher': '王老师', 'schedule': '每周日 14:00-15:30', 'duration': '90分钟/节', 'total_lessons': 48, 'price': 980, 'original_price': 1380, 'max_students': 10, 'current_students': 10, 'status': 'full', 'is_featured': True},
            {'name': '书法启蒙班-基础班', 'category': 'calligraphy', 'level': 'basic', 'age_group': '7-9', 'age_min': 7, 'age_max': 9, 'description': '从基本笔画开始，培养孩子的书写兴趣和字体美感。', 'goals': '掌握基本笔画\n学习常用汉字书写\n养成良好书写习惯', 'teacher': '张老师', 'schedule': '每周二、四 16:00-17:30', 'duration': '90分钟/节', 'total_lessons': 48, 'price': 1580, 'original_price': 1980, 'max_students': 15, 'current_students': 12, 'is_featured': True},
            {'name': '陶艺小大师-基础班', 'category': 'clay', 'level': 'basic', 'age_group': '5-7', 'age_min': 5, 'age_max': 7, 'description': '通过捏、揉、印等技法，制作独一无二的陶艺作品。', 'goals': '学习基本陶艺技法\n完成3-5件陶艺作品\n体验创作乐趣', 'teacher': '陈老师', 'schedule': '每周六 14:00-16:00', 'duration': '120分钟/节', 'total_lessons': 36, 'price': 1680, 'original_price': 2180, 'max_students': 8, 'current_students': 5},
            {'name': '素描基础班', 'category': 'sketch', 'level': 'basic', 'age_group': '9-12', 'age_min': 9, 'age_max': 12, 'description': '系统学习素描技法，培养观察力和造型能力。', 'goals': '掌握素描基础\n学习透视原理\n完成静物素描作品', 'teacher': '刘老师', 'schedule': '每周日 9:00-11:00', 'duration': '120分钟/节', 'total_lessons': 48, 'price': 1880, 'original_price': 2380, 'max_students': 12, 'current_students': 3},
            {'name': '创意美术启蒙-特色班', 'category': 'creative', 'level': 'special', 'age_group': '3-5', 'age_min': 3, 'age_max': 5, 'description': '融合多种材料和技法，激发3-5岁孩子的无限创造力。', 'goals': '探索多种艺术形式\n培养艺术兴趣\n自由表达创意', 'teacher': '赵老师', 'schedule': '每周三 16:00-17:30', 'duration': '90分钟/节', 'total_lessons': 48, 'price': 1080, 'original_price': 1480, 'max_students': 12, 'current_students': 6},
        ]
        for d in courses_data:
            t_name = d.pop('teacher')
            c, _ = Course.objects.get_or_create(name=d['name'], defaults=d)
            c.teacher = teachers.get(t_name)
            c.teachers.add(teachers.get(t_name))
            c.save()

        self.stdout.write('Seeding schedules...')
        for course in Course.objects.all():
            if course.name.endswith('-基础班') or '基础' in course.name:
                CourseSchedule.objects.get_or_create(course=course, weekday=5, defaults={'teacher': course.teacher, 'start_time': '09:00', 'end_time': '10:30', 'room': 'A101'})
                CourseSchedule.objects.get_or_create(course=course, weekday=5, defaults={'teacher': course.teacher, 'start_time': '14:00', 'end_time': '15:30', 'room': 'A102'})

        self.stdout.write(self.style.SUCCESS('Database seeded!'))
