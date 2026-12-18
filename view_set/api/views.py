from django.shortcuts import render
from rest_framework.response import Response
from .models import Student
from api.serializers import StudentSerializer
from rest_framework import viewsets
from rest_framework import status
# Create your views here.

class StudentViewSet(viewsets.ViewSet):
    def list(self , req) :
        stu = Student.objects.all()
        serializer = StudentSerializer(stu , many = True)
        return Response(serializer.data)
    def retrieve(self , req , pk=None):
        id = pk
        if id is not None :
            stu = Student.objects.get(id=id)
            serializer = StudentSerializer(stu)
            return Response(serializer.data)
        else :
            msg = {'message' : 'this student is not present'}
            return Response(msg)
    def create(self , req):
        data = req.data
        serializer = StudentSerializer(data = data)
        if serializer.is_valid() :
            serializer.save()
            return Response({'msg' : 'data created successfullly'})
        else :
            return Response(serializer.errors)

        
        

