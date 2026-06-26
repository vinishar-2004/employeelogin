from django.db import models

# Create your models here.
class Admin(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    phone= models.CharField(max_length=15, unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.username

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)    
    designation = models.CharField(max_length=100)
    password = models.CharField(max_length=255)
    department = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
