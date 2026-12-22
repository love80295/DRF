from django.shortcuts import render
from .models import Student
from .serializers import StudentSerializer
from rest_framework import viewsets
from api.customauth import customAuth
from rest_framework.permissions import IsAuthenticated , IsAdminUser
# Create your views here.

class StudentAPI(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    authentication_classes = [customAuth]
    permission_classes = [IsAuthenticated]
