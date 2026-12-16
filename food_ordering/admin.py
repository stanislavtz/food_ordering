from django.contrib import admin
from .models import FoodItem


class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'category', 'meal', 'price', 'status', 'created_at', 'updated_at')
    list_filter = ('category', 'meal', 'price')
    search_fields = ('category', 'meal', 'price')
    list_per_page = 10
    ordering = ('-created_at',)
    readonly_fields = ('id', 'created_at', 'updated_at')


admin.site.register(FoodItem, FoodItemAdmin)
