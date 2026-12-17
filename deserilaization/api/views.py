from django.shortcuts import render
import io
from api.serializers import StudentSerializer
from rest_framework.parsers import JSONParser
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def Student_create(req) :
    if req.method == 'POST' :
        json_data = req.body
        stream = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        serializer = StudentSerializer(data = pythondata)
        if serializer.is_valid() :
            serializer.save()
            res = {
                'msg' : 'data created'
            }
            return JsonResponse(res)
        else :
            JsonResponse(serializer.errors)


