from django.shortcuts import render
from .models import Course,Student,StudentCourse
from .serializers import CourseSerializer,StudentSerializer,StudentCourseSerializer
from rest_framework.viewsets import ModelViewSet

# Create your views here.


class StudentView(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer



class CourseView(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class StudentCourseView(ModelViewSet):
    queryset = StudentCourse.objects.all()
    serializer_class = StudentCourseSerializer


