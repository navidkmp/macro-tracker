from django.contrib import admin
from .models import Food, Consume


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ("name", "calories", "carbs", "proteins", "fats")


@admin.register(Consume)
class ConsumeAdmin(admin.ModelAdmin):
    list_display = ("food_consume", "date", "session_key")