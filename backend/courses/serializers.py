from rest_framework import serializers
from .models import Teacher, Course, CourseSchedule, Enrollment, ParentReview


class TeacherSerializer(serializers.ModelSerializer):
    specialties_list = serializers.SerializerMethodField()

    class Meta:
        model = Teacher
        fields = ['id', 'name', 'title', 'bio', 'specialties', 'specialties_list', 'avatar', 'color', 'is_active', 'show_on_home']

    def get_specialties_list(self, obj):
        return obj.get_specialties_list()


class CourseScheduleSerializer(serializers.ModelSerializer):
    weekday_display = serializers.CharField(source='get_weekday_display', read_only=True, default='')
    teacher_name = serializers.CharField(source='teacher.name', read_only=True, default='')
    display_time = serializers.CharField(source='get_display_time', read_only=True, default='')
    course_name = serializers.CharField(source='course.name', read_only=True, default='')
    course_id = serializers.IntegerField(source='course.id', read_only=True, default=None)
    category = serializers.CharField(source='course.category', read_only=True, default='')

    class Meta:
        model = CourseSchedule
        fields = ['id', 'course_id', 'course_name', 'category', 'weekday', 'weekday_display', 'custom_date', 'start_time', 'end_time', 'time_desc', 'display_time', 'room', 'teacher', 'teacher_name', 'is_active']


class CourseListSerializer(serializers.ModelSerializer):
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    level_display = serializers.CharField(source='get_level_display', read_only=True)
    age_group_display = serializers.CharField(source='get_age_group_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    teacher_name = serializers.CharField(source='teacher.name', read_only=True, default='')
    spots_left = serializers.IntegerField(read_only=True)
    enrollment_status = serializers.CharField(read_only=True, default='open')
    enrollment_label = serializers.SerializerMethodField()
    goals_list = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            'id', 'name', 'category', 'category_display', 'level', 'level_display',
            'age_group', 'age_group_display', 'age_min', 'age_max',
            'cover', 'price', 'original_price', 'duration', 'total_lessons',
            'teacher', 'teacher_name',
            'schedule', 'max_students', 'current_students', 'spots_left',
            'status', 'status_display', 'enrollment_status', 'enrollment_label',
            'is_featured', 'goals_list',
        ]

    def get_goals_list(self, obj):
        return obj.get_goals_list()

    def get_enrollment_label(self, obj):
        labels = {
            'open': '报名中',
            'hot': '火热报名中',
            'full': '已满员',
            'closed': '已截止',
        }
        return labels.get(obj.enrollment_status, '报名中')


class CourseDetailSerializer(serializers.ModelSerializer):
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    level_display = serializers.CharField(source='get_level_display', read_only=True)
    age_group_display = serializers.CharField(source='get_age_group_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    teacher_name = serializers.CharField(source='teacher.name', read_only=True, default='')
    teacher_title = serializers.CharField(source='teacher.title', read_only=True, default='')
    teacher_bio = serializers.CharField(source='teacher.bio', read_only=True, default='')
    spots_left = serializers.IntegerField(read_only=True)
    enrollment_status = serializers.CharField(read_only=True, default='open')
    enrollment_label = serializers.SerializerMethodField()
    goals_list = serializers.SerializerMethodField()
    teachers_list = TeacherSerializer(source='teachers', many=True, read_only=True)
    schedules = CourseScheduleSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = '__all__'

    def get_goals_list(self, obj):
        return obj.get_goals_list()

    def get_enrollment_label(self, obj):
        labels = {
            'open': '报名中',
            'hot': '火热报名中',
            'full': '已满员',
            'closed': '已截止',
        }
        return labels.get(obj.enrollment_status, '报名中')


class EnrollmentSerializer(serializers.ModelSerializer):
    course_name = serializers.CharField(source='course.name', read_only=True)
    course_level = serializers.CharField(source='course.get_level_display', read_only=True)
    teacher_name = serializers.CharField(source='teacher.name', read_only=True, default='')
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'course', 'course_name', 'course_level', 'teacher', 'teacher_name',
                  'child_name', 'child_age', 'parent_phone', 'message', 'status', 'status_display', 'created_at']
        read_only_fields = ['id', 'created_at', 'status']

    def validate_course(self, value):
        if value.status == 'full':
            raise serializers.ValidationError('该课程已满员')
        if value.status == 'closed':
            raise serializers.ValidationError('该课程已截止报名')
        return value

    def validate_teacher(self, value):
        if value and not value.is_active:
            raise serializers.ValidationError('该教师暂不可选')
        return value


class ParentReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParentReview
        fields = ['id', 'parent_name', 'child_info', 'rating', 'content', 'photo', 'is_active', 'sort_order', 'created_at']