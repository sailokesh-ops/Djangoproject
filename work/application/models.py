from django.db import models

# Create your models here.

class Dish(models.Model):
    name = models.CharField(max_length=50,default='None',blank=True)
    description = models.TextField(default='description here...')
    image = models.ImageField()
    price = models.FloatField(max_length=999999999)

    def __str__(self):
        return self.name
