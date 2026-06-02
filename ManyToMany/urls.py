from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register("student-view",views.StudentView,basename="students")
router.register("course-view",views.CourseView,basename="courses")
router.register("student-course-view",views.StudentCourseView,basename="studentCourses")


urlpatterns = [
    path("",include(router.urls))
]

