from django.db import models
# Create your models here.
class Beauty(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='carousel')
    text = models.TextField()

    def __str__(self):
        return self.name
class Product(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='carousel')
    text = models.TextField()

    def __str__(self):
        return self.name
class About(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='carousel')
    text= models.TextField()

    def __str__(self):
        return self.name
class Customers(models.Model):
    name = models.CharField(max_length=100)
    text= models.TextField()
    img = models.ImageField(upload_to='carousel', blank=True, null=True)
    def __str__(self):
        return self.name
class Get(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
