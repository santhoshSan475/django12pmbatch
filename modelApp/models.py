from django.db import models

# Create your models here.

class PassangerModel(models.Model):
    passangerName = models.CharField(max_length=150)
    Age = models.IntegerField()
    PhoneNumber = models.IntegerField()
    pickupPoint = models.CharField(max_length=100)
    dropPoint = models.CharField(max_length=120)
    bookingDate = models.DateField(null=True)
    boardingDate = models.DateField(null=True)
    paymentMethod = models.CharField(max_length=100)
    TicketPrice = models.CharField(max_length=100)

    def __str__(self):
        return self.passangerName





