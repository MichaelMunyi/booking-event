# events/models.py
from django.db import models

class Tent(models.Model):
    tent_type = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.tent_type

class Decoration(models.Model):
    decoration_type = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.decoration_type

class Venue(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    capacity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class Booking(models.Model):
    event_type = models.CharField(max_length=200)
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE)
    tent = models.CharField(max_length=200, blank=True, null=True)
    decoration = models.CharField(max_length=200, blank=True, null=True)
    event_date = models.DateField()
    customer_name = models.CharField(max_length=200)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=20)
    number_of_guests = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.event_type} at {self.venue.name}"