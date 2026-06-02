from django.db import models

# Create your models here.


class Course(models.Model):
    name = models.CharField(max_length=150)
    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    courses = models.ManyToManyField(Course,related_name="student",null=True)
    def __str__(self):
        return self.name



class StudentCourse(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    course = models.ForeignKey(Course,on_delete=models.CASCADE)




