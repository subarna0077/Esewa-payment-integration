from django.contrib import admin
from .models import User, Purchase, Product

# Register your models here.

admin.site.register(Purchase)
admin.site.register(Product)