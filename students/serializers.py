from .models import Students
from rest_framework import serializers

#build our serializer

class StudentsSerializer (serializers.ModelSerializer):
    #Get the model that we want to get serialized
    class Meta:
        model = Students
        fields = '__all__'