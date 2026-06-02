from django.db import models

# Create your models here.

class Feedback(models.Model):
    message = models.TextField()
    department = models.CharField(max_length=150)
    is_anonymous = models.BooleanField(default=True)
    is_created = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.message




