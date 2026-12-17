from django.shortcuts import render
import io
from .models import Student
from api.serializers import StudentSerializer
from django.http import JsonResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def Create_student(req) :
    if req.method == 'POST' :
      json_data = req.body
      stream = io.BytesIO(json_data)
      python_data = JSONParser().parse(stream)
      serializer = StudentSerializer(data = python_data)
      if serializer.is_valid() :
         serializer.save()
         msg = {'message' : 'data created successfully'}
         return JsonResponse(msg)
      else :
         return JsonResponse(serializer.errors)
