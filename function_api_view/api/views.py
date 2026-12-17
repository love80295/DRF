from django.shortcuts import render
from rest_framework.decorators import api_view
from django.http import HttpResponse
from rest_framework.response import Response
from api.models import Student
from api.serializers import studentSerializer
from rest_framework import status
# Create your views here.
# @api_view(['GET'])
# def hello_world(req) :
#     return Response({'msg' : 'hello world printed successfully'})

# @api_view(['POST'])
# def hello_world(req) :
#      print(req.data)
#      return Response({'msg' : 'this is the post request'})


# now we will do CRUD operations using api view where id is given in body

# @api_view(['GET' , 'POST' , 'PUT' , 'DELETE'])
# def over(req):
#     if req.method == 'GET' :
#         id = req.data.get('id')
#         if id is not None :
#             stu = Student.objects.get(id = id)
#             serializer = studentSerializer(stu)
#             return Response({'msg' : 'data fetched successfully' , 'data' : serializer.data})
#         else:
#             stu = Student.objects.all()
#             serializer = studentSerializer(stu , many=True)
#             return Response({'msg' : 'data fetched successfully' , 'data' : serializer.data})
#     if req.method == 'POST' :
#         serializer = studentSerializer(data = req.data)
#         if serializer.is_valid() :
#             serializer.save()
#             return Response({'msg' : 'data created'})
#         else:
#             return Response({'errors' : serializer.errors})
#     if req.method == 'PUT' :
#         id = req.data.get('id')
#         stu = Student.objects.get(id = id)
#         serializer  = studentSerializer(stu , data = req.data , partial = True)
#         if serializer.is_valid() :
#             serializer.save()
#             return Response({'msg' : 'data updated'})
#         else :
#             return Response(serializer.errors)
#     if req.method == 'DELETE' :
#         id  = req.data.get('id')
#         if id is None :
#             return Response({'msg' : 'please give id to delete the data bro'})
#         stu = Student.objects.get(id = id)
#         stu.delete()
#         return Response({'msg' : 'data deleted bro'})


@api_view(['GET' , 'POST' , 'PATCH' , 'DELETE'])
def over(req , pk = None):
    if req.method == 'GET' :
        id = pk
        if id is not None and not Student.objects.filter(id = id).exists() :
            return Response({'msg' : 'student does not exists'} , status=status.HTTP_400_BAD_REQUEST)
        if id is not None :
            stu = Student.objects.get(id = id)
            serializer = studentSerializer(stu)
            return Response({'msg' : 'data fetched successfully' , 'data' : serializer.data})
        else:
            stu = Student.objects.all()
            serializer = studentSerializer(stu , many=True)
            return Response({'msg' : 'data fetched successfully' , 'data' : serializer.data})
    if req.method == 'POST' :
        serializer = studentSerializer(data = req.data)
        if serializer.is_valid() :
            serializer.save()
            return Response({'msg' : 'data created'})
        else:
            return Response({'errors' : serializer.errors})
    if req.method == 'PATCH' :
        id = pk
        if id is not None and not Student.objects.filter(id = id).exists() :
            return Response({'msg' : 'student does not exists'})
        stu = Student.objects.get(id = id)
        serializer  = studentSerializer(stu , data = req.data , partial = True)
        if serializer.is_valid() :
            serializer.save()
            return Response({'msg' : 'partial data updated'})
        else :
            return Response(serializer.errors)
    if req.method == 'DELETE' :
        id  = pk
        if id is not None and not Student.objects.filter(id = id).exists() :
            return Response({'msg' : 'student does not exists'})
        if id is None :
            return Response({'msg' : 'please give id to delete the data bro'})
        stu = Student.objects.get(id = id)
        stu.delete()
        return Response({'msg' : 'data deleted bro'})