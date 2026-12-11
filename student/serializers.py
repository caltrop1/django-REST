from .models import Student
from rest_framework import serializers

#build our serializer

class StudentSerializer (serializers.ModelSerializer):
    #Get the model that we want to get serialized
    class Meta:
        model = Student
        fields = '__all__'