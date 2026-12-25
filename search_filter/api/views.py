from django.shortcuts import render
from .models import Student
from .serializers import StudentSerializer
from rest_framework.generics import ListAPIView
from rest_framework.filters import SearchFilter
from rest_framework.filters import OrderingFilter
# Create your views here.

# class studentGet(ListAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     filter_backends = [SearchFilter]
#     # search_fields = ['name']. on the bassis of single field
#     search_fields = ['^name' , 'city']
    

class studentGet(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [OrderingFilter]
    ordering_fields = ['name'] # yaha order ab sirf name ke basis par hi hoga 
      
    