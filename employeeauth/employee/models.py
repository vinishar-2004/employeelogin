
# Create your models here.
from django.db import models

class Employee(models.Model):
    employee_id_hash = models.CharField(max_length=255, unique=True)
    email_hash = models.CharField(max_length=255, unique=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.name