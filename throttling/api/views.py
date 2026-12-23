# from django.shortcuts import render
# from .models import Student
# from .serializers import StudentSerializer
# from rest_framework import viewsets
# from rest_framework.authentication import SessionAuthentication
# from rest_framework.permissions import IsAuthenticatedOrReadOnly
# from rest_framework.throttling import AnonRateThrottle , UserRateThrottle
# from api.throttling import OverRideThrottle
# # Create your views here.

# class StudentAPI(viewsets.ModelViewSet):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     authentication_classes = [SessionAuthentication]
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     throttle_classes = [AnonRateThrottle , OverRideThrottle]


from django.shortcuts import render
from .models import Student
from api.serializers import StudentSerializer
from rest_framework.generics import ListAPIView , CreateAPIView , RetrieveAPIView , UpdateAPIView , DestroyAPIView
from rest_framework.throttling import ScopedRateThrottle



# Create your views here.

class StudentList(ListAPIView) :
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'viewstu' # name of the scope so that we can set the rate
class StudentCreate(CreateAPIView) :
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    throttle_classes = []
class StudentRet(RetrieveAPIView) :
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'viewstu'
class StudentUpdate(UpdateAPIView) :
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    throttle_classes = [ScopedRateThrottle]
class StudentDestroy(DestroyAPIView) :
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    throttle_classes = [ScopedRateThrottle]                 

