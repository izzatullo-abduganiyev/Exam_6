from django.db import models
from datetime import datetime

# Create your models here.
class Movie(models.Model):
    title = models.CharField(max_length=200)
    director = models.CharField()
    genre = models.CharField(max_length=100)
    release_date = models.DateField(default=datetime.now, blank=True)
    rating = models.IntegerField()
    description = models.TextField()

    def __str__(self):
        return self.title
    