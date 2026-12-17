from django.shortcuts import render
from django.http import JsonResponse
from api.serializers import StudentSerializer
from .models import Student
import io
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def Student_view(req) :
    if req.method == 'GET' :
        json_data = req.body
        if json_data :
            stream = io.BytesIO(json_data)
            python_data = JSONParser().parse(stream)
            id = python_data.get('id')
        else:
            id = None
        if id is not None:
            stu = Student.objects.get(id = id)
            serializer = StudentSerializer(stu)
            return JsonResponse(serializer.data , safe=False)
        else:
            stu = Student.objects.all()
            serializer = StudentSerializer(stu , many=True)
            return JsonResponse(serializer.data , safe=False)
    if req.method == 'POST' :
        json_data = req.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        serializer = StudentSerializer(data = python_data)
        if serializer.is_valid() :
            serializer.save()
            msg = {
                'message' : "data created successfully"
            }
            return JsonResponse(msg)
        else:
            return JsonResponse(serializer.errors)
    if req.method == 'PUT' :
        json_data = req.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        stu = Student.objects.get(id = id)
        serializer = StudentSerializer(stu , data = python_data , partial = True)
        if serializer.is_valid():
            serializer.save()
            msg = {'message' : "data updated successfully"}
            return JsonResponse(msg)
        else :
            return JsonResponse(serializer.errors)
    if req.method == 'DELETE' :
        json_data = req.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        stu = Student.objects.get(id = id)
        stu.delete()
        msg = {'message' : "student deleted successfully"}
        return JsonResponse(msg)

        
