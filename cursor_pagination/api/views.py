from django.shortcuts import render
from .serializers import StudentSerializer
from .models import Student
from rest_framework.generics import ListAPIView
from api.paginations import Mypagination
# Create your views here.

class StudentList(ListAPIView) :
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    pagination_class = Mypagination



