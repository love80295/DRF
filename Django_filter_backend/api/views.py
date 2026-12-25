from django.shortcuts import render
from .models import Student
from .serializers import StudentSerializer
from rest_framework.generics import ListAPIView
# Create your views here.

class studentGet(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    # filterset_fields = ['city'].  this filter on the basis of only one field
    filterset_fields = ['city' , 'roll']
    