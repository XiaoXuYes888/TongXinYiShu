from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Teacher, Course, CourseSchedule, Enrollment, ParentReview
from .serializers import (
    TeacherSerializer, CourseListSerializer, CourseDetailSerializer,
    CourseScheduleSerializer, EnrollmentSerializer, ParentReviewSerializer,
)


class TeacherViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Teacher.objects.filter(is_active=True)
    serializer_class = TeacherSerializer
    permission_classes = [AllowAny]


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = Course.objects.select_related('teacher').prefetch_related('teachers', 'schedules')
        cat = self.request.query_params.get('category')
        level = self.request.query_params.get('level')
        age = self.request.query_params.get('age_group')
        if cat:
            qs = qs.filter(category=cat)
        if level:
            qs = qs.filter(level=level)
        if age:
            qs = qs.filter(age_group=age)
        return qs

    def get_serializer_class(self):
        if self.action == 'list':
            return CourseListSerializer
        return CourseDetailSerializer


class EnrollmentViewSet(viewsets.GenericViewSet):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Enrollment.objects.select_related('course', 'teacher').filter(user=self.request.user)

    @action(detail=False, methods=['post'], url_path='create')
    def create_enrollment(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course = serializer.validated_data['course']
        if Enrollment.objects.filter(course=course, user=request.user).exists():
            return Response({'message': '您已报名过该课程'}, status=status.HTTP_400_BAD_REQUEST)
        enrollment = serializer.save(user=request.user)
        # current_students 现在由 property 自动计算
        # 检查是否满员并更新状态
        # 检查是否满员并更新课程状态
        course = enrollment.course
        # 与 current_students 口径一致：待确认 + 已确认都算占用名额
        if course.current_students >= course.max_students and course.status != 'full':
            course.status = 'full'
            course.save(update_fields=['status'])
        return Response(EnrollmentSerializer(enrollment).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'], url_path='timetable')
    def timetable(self, request):
        """返回当前用户已确认课程的周课程表"""
        course_ids = Enrollment.objects.filter(
            user=request.user, status='confirmed'
        ).values_list('course_id', flat=True)
        schedules = CourseSchedule.objects.filter(
            course_id__in=course_ids, is_active=True
        ).select_related('course', 'teacher').order_by('weekday', 'start_time')
        serializer = CourseScheduleSerializer(schedules, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='my')
    def my_enrollments(self, request):
        enrollments = self.get_queryset()
        serializer = self.get_serializer(enrollments, many=True)
        return Response(serializer.data)


class ParentReviewViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ParentReview.objects.filter(is_active=True)
    serializer_class = ParentReviewSerializer
    permission_classes = [AllowAny]
