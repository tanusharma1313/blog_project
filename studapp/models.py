from django.db import models
from rest_framework import serializers # type: ignore

# Create your models here.
class Student(models.Model):
    first_name=models.CharField(max_length=20)
    last_name=models.CharField(max_length=20)
    address=models.CharField(max_length=70)
    roll_number=models.IntegerField()
    mobile=models.CharField(max_length=10)

# class StudentSerializer(serializers.ModelSerializer):
#     first_name=serializers.CharField(max_length=20)
#     last_name=serializers.CharField(max_length=20)
#     address=serializers.CharField(max_length=70)
#     roll_number=serializers.IntegerField()
#     mobile=serializers.CharField(max_length=10)

#     class Meta:
#         models='Student'
#         fields=('__all__')


