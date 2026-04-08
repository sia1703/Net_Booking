from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import datetime

class Net(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name

class Booking(models.Model):
    player = models.ForeignKey(User, on_delete=models.CASCADE)
    net = models.ForeignKey(Net, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    def clean(self):
        # 1. Weekend Only Rule
        if self.date.weekday() < 5: # 0=Mon, 4=Fri
            raise ValidationError("Net bookings are only allowed on Saturdays and Sundays.")

        # 2. Prevent Double Booking for the same net/time
        overlap = Booking.objects.filter(
            net=self.net,
            date=self.date,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
        ).exclude(pk=self.pk)
        
        if overlap.exists():
            raise ValidationError(f"This slot for {self.net} is already booked.")

        # 3. 13 Player Limit Check (Total players across both nets at one time)
        total_players = Booking.objects.filter(
            date=self.date,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
        ).count()
        
        if total_players >= 13:
            raise ValidationError("Maximum capacity (13 players) reached for this time slot.")

    def save(self, *args, **kwargs):
        self.full_clean() # Force validation to run before saving
        super().save(*args, **kwargs)