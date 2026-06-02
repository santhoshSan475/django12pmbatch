from django.db import models

# Create your models here.

class NewUser(models.Model):
    name = models.CharField(max_length=150)
    def __str__(self):
        return self.name



class Profile(models.Model):
    user = models.OneToOneField(NewUser,on_delete=models.CASCADE,related_name="profile")
    registerNo = models.IntegerField()
    address = models.CharField(max_length=100)
    phoneNo = models.IntegerField()
    emailAddress = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.emailAddress

