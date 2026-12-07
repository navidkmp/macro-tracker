from django.db import models


class Food(models.Model):
    session_key = models.CharField(max_length=40, blank=True, default='', db_index=True)
    name = models.CharField(max_length=200)
    carbs = models.FloatField()
    proteins = models.FloatField()
    fats = models.FloatField()
    calories = models.FloatField()

    def __str__(self):
        return self.name


class Consume(models.Model):
    session_key = models.CharField(max_length=40, db_index=True)
    food_consume = models.ForeignKey(Food, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.food_consume.name} ({self.date})"