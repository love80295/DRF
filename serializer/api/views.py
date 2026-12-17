from django.shortcuts import render
from .models import Student
from .serializers import StudentSerializer
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse , JsonResponse
# Create your views here.

# using single object

def Student_detail(req , pk) :
    stu = Student.objects.get(id=pk)
    serializer = StudentSerializer(stu)
    # json_data = JSONRenderer().render(serializer.data)
    # return HttpResponse(json_data , content_type = 'application/json')
    return JsonResponse(serializer.data)

# using query set

def Student_detail_2(req) :
    stu = Student.objects.all()
    serializer = StudentSerializer(stu , many = True)
    json_data = JSONRenderer().render(serializer.data)
    return HttpResponse(json_data , content_type = 'application/json')
