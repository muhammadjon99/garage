from django.db import models

# Create your models here.
class Home(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    img = models.ImageField(upload_to='home/')
    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Cars(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    title = models.CharField(max_length=100)
    img = models.ImageField(upload_to='cars/')
    def __str__(self):
        return self.name

class Company(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    content = models.TextField()
    price = models.FloatField()
    img = models.ImageField(upload_to='product/')

    def __str__(self):
        return self.name




