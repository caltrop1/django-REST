from .models import Student, Teacher
from rest_framework import serializers

#build our serializer

class StudentSerializer (serializers.ModelSerializer):
    #Get the model that we want to get serialized
    class Meta:
        model = Student
        fields = '__all__'


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'