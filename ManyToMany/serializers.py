from .models import Course,Student,StudentCourse
from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
class CourseSerializer(ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"



class StudentSerializer(ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"



class StudentCourseSerializer(ModelSerializer):
    class Meta:
        model = StudentCourse
        fields = "__all__"

