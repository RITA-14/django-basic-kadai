from django.db import models
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    img = models.ImageField(upload_to='product_images/', blank=True, default='noImage.png')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('list')