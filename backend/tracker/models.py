from django.db import models

class MealLog(models.Model):
    date       = models.DateField(auto_now_add=True)
    food_name  = models.CharField(max_length=200)
    calories   = models.FloatField()
    meal_type  = models.CharField(max_length=50)   # Breakfast / Lunch / Dinner / Snack
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.food_name} — {self.calories} kcal"


class WorkoutLog(models.Model):
    date            = models.DateField(auto_now_add=True)
    exercise        = models.CharField(max_length=100)
    duration_min    = models.IntegerField()
    calories_burned = models.FloatField()
    created_at      = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.exercise} — {self.duration_min} mins"


class WaterLog(models.Model):
    date    = models.DateField(auto_now_add=True, unique=True)
    glasses = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.date} — {self.glasses} glasses"


class UserProfile(models.Model):
    height_cm = models.FloatField()
    weight_kg = models.FloatField()
    goal_cal  = models.IntegerField(default=2000)
    updated   = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile — {self.weight_kg}kg / {self.height_cm}cm"