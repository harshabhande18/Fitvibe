from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    height = models.FloatField()
    weight = models.FloatField()
    goal = models.CharField(max_length=200)


class Workout(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    duration = models.IntegerField()
    calories = models.IntegerField()
    date = models.DateField(auto_now_add=True)