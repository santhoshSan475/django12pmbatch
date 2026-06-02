from django.db import models

# Create your models here.


class StudentModel(models.Model):
    studentName = models.CharField(max_length=150)
    studentGroup = models.CharField(max_length=100)
    mobileNumber = models.CharField(max_length=10)
    address = models.CharField(max_length=100)
    BloodGroup = models.CharField(max_length=100)
    gender = models.CharField(max_length=6, choices=[("male","Male"),("female","Female"),("others","Others")])

    def __str__(self):
        return self.studentName