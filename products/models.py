from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)      # اسم المنتج
    brand = models.CharField(max_length=50)       # الماركة
    price = models.FloatField()                   # السعر
    description = models.TextField()              # وصف المنتج

    def __str__(self):
        return self.name