from django.db import models
from django.contrib.auth.models import User


class ProductCategory(models.Model):
    name_category = models.CharField(max_length=40)

class Product(models.Model):
    category = models.ManyToManyField(ProductCategory)
    name = models.CharField(max_length=40)
    price = models.FloatField()
    info = models.TextField()

class Profile (models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    age = models.IntegerField()