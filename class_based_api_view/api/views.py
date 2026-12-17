from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.response import Response
from api.models import Student
from api.serializers import StudentSerializer
from rest_framework import status
from rest_framework.views import APIView

class StudentAPI(APIView) :
    def get(self , req , pk=None , format = None):
        id = pk
        if id is not None:
            stu = Student.objects.get(id = id)
            serializer = StudentSerializer(stu)
            return Response(serializer.data , {'msg' : 'data fetched successfully'})
        else:
            stu=Student.objects.all()
            serializer = StudentSerializer(stu  , many=True)
            return Response(serializer.data)
    def post(self , req , format = None):
        serializer = StudentSerializer(data = req.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg' : 'data created successfully' , 'data' : serializer.data}) 
        else :
            return Response({'error' : serializer.errors})