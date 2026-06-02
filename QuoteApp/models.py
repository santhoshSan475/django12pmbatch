from django.db import models

# Create your models here.


class Author(models.Model):
    authorName = models.CharField(max_length=200)
    description = models.CharField(max_length=300)

    def __str__(self):
        return self.authorName


class Quote(models.Model):
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name="quotes")
    quote = models.TextField()

    def __str__(self):
        return self.quote

