from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TeacherViewSet, CourseViewSet, EnrollmentViewSet, ParentReviewViewSet

router = DefaultRouter()
router.register(r'teachers', TeacherViewSet, basename='teacher')
router.register(r'list', CourseViewSet, basename='course')
router.register(r'enrollment', EnrollmentViewSet, basename='enrollment')
router.register(r'reviews', ParentReviewViewSet, basename='review')

urlpatterns = [
    path('', include(router.urls)),
]
