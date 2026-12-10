from django.db import models


class Book(models.Model):
    
    title=models.CharField(max_length=255),
    author=models.CharField(max_length=255),
    status=models.CharField(max_length=255),
    rating=models.PositiveIntegerField(null=True, blank=True),
    updated_at=models.DateField(auto_now=True)

    def __str__(self):
        return f'{self.title} -- {self.author} -- {self.status}'
# Create your models here.
