from rest_framework import serializers
from django.core.validators import MaxValueValidator, MinValueValidator
#build our serializer

class StudentSerializer (serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=50)
    gpa = serializers.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(4.0)])


class TeacherSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=50)
    email = serializers.EmailField()
    employee_id = serializers.CharField(max_length=12)