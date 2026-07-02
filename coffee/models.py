from django.db import models


# Create your models here.
class MenuItems(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    image = models.ImageField(upload_to="menu/")

    def __str__(self):
        return self.name


class Resrvation(models.Model):
    customer_name = models.CharField(max_length=100)
    reserve_time = models.DateTimeField()
    phone = models.CharField(max_length=20)
    people_count = models.IntegerField()

    def __str__(self):
        return self.customer_name
