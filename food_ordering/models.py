from django.contrib.auth.models import User
from django.db import models

MEAL_CATEGORIES = (
    ("starters", "Starters"),
    ("salads", "Salads"),
    ("main_dishes", "Main Dishes"),
    ("desserts", "Desserts"),
)

STATUSES = (
    ("0", "Unavailable"),
    ("1", "Available"),
)


class FoodItem(models.Model):
    meal = models.CharField(max_length=1000, unique=True)
    ingredients = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(choices=MEAL_CATEGORIES, max_length=100)
    author = models.ForeignKey(User, on_delete=models.PROTECT)
    status = models.CharField(choices=STATUSES, default="1", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.category[1]} - {self.meal}"
