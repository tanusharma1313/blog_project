from rest_framework import serializers # type: ignore
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    first_name=serializers.CharField(max_length=20)
    last_name=serializers.CharField(max_length=20)
    address=serializers.CharField(max_length=70)
    roll_number=serializers.IntegerField()
    mobile=serializers.CharField(max_length=10)

    class Meta:
        model=Student
        fields=('__all__') 

'''
{
"id": 1,
"first_name": "tannu",
"last_name": "sharma",
"address": "kalewadi",
"mobile": "9817503460",
"roll_number": 13
}
'''




