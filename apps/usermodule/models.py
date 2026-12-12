from django.db import models

# Create your models here.
class Studet(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.ForeignKey('Address', on_delete=models.CASCADE, null=True)

class Address(models.Model):
    city = models.CharField(max_length=100)