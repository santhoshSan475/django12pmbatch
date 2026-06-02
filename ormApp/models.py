from django.db import models

# Create your models here.


class Product(models.Model):
    productName = models.CharField(max_length=150)
    price = models.IntegerField()
    quantity = models.IntegerField()
    color = models.CharField(max_length=100)
    def __str__(self):
        return self.productName


