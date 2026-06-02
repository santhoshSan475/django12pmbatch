from django.contrib import admin
from .models import Course,Student,StudentCourse
# Register your models here.

admin.site.register(Course)
admin.site.register(Student)
admin.site.register(StudentCourse)