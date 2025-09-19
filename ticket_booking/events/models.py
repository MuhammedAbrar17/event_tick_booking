from django.db import models

# Create your models here.
from django.db import models

class Event(models.Model):
    
    title = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    date = models.DateTimeField()
    total_seats = models.PositiveIntegerField()
    available_seats = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.title} @ {self.location} ({self.date.strftime('%Y-%m-%d')})"
