
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.http import JsonResponse
from django.shortcuts import render
from .serializers import StudentsSerializer
from .models import Students

# Create your views here.
@api_view(['GET'])
def StudentList(request):
    students = Students.objects.all()
    #call serializer on this quetySet[]
    serialized = StudentsSerializer(students, many=True)
    return Response(serialized.data)
    
