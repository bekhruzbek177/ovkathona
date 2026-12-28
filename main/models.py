from django.db import models
from .models import *
# Create your models here.



class Picture (models.Model):
    title = models.CharField(max_length=120)
    image = models.ImageField(upload_to='posts/')
    author = models.CharField(max_length=100, default='Marian')
    created_at = models.DateField(auto_now_add=True)
    likes = models.PositiveIntegerField(default=0)
    comment = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title


class filial(models.Model):
    country = models.CharField(max_length=120)
    location= models.CharField(max_length=120)
    email = models.CharField(max_length=120)
    phone = models.CharField(max_length=120)




class Social(models.Model):
    link = models.CharField(max_length=120)
    icon = models.CharField(max_length=120)
    name = models.CharField(max_length=120)


class About(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.title