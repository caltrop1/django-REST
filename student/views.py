
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.http import JsonResponse, HttpResponse, Http404
from django.shortcuts import render
from .serializers import StudentSerializer, TeacherSerializer
from .models import Student, Teacher

# Create your views here.
@api_view() #replaces the request framework in django with that in rest_framework
def student_list(request):
    return Response("Ok")

@api_view()    
def student_detail(request, id):
    try:
        student = Student.objects.get(pk=id)
        serializer = StudentSerializer(student) #we now have a dictonary contaiining our data
        return Response(serializer.data) #this automaically uses JSONRenderer
    except Student.DoesNotExist:
        raise Http404("Id does not exist")