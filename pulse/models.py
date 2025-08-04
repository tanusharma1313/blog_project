from django.db import models

# Create your models here.

class Employee(models.Model):
    emp_name=models.CharField(max_length=20)
    dept=models.CharField(max_length=20)
    is_active=models.BooleanField(default=True)
