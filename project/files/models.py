from django.db import models


# Create your models here.
class Booking(models.Model):
    first_name = models.CharField(max_length=200, default="")
    reservation_date = models.DateField(default="2023-01-01")
    reservation_slot = models.IntegerField(default=10)

    def __str__(self):
        return self.first_name


class Menu(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    menu_item_description = models.TextField(max_length=1000, default=" ")

    def __str__(self):
        return self.name
