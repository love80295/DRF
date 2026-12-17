from django.shortcuts import render
from .serializers import StudentSerializer
from .models import Student
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin , CreateModelMixin , RetrieveModelMixin , UpdateModelMixin , DestroyModelMixin



# this class can became a one grp where pk is not require
class ListMixin(GenericAPIView , ListModelMixin , CreateModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    def get(self , req , *args , **kwargs):
        return self.list(req , *args , **kwargs)
    def post(self , req , *args , **kwargs):
        return self.create(req , *args , **kwargs)    


# this class can became 2nd group where pk is require
class RetUpdateDeleteMixin(GenericAPIView , RetrieveModelMixin , UpdateModelMixin , DestroyModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    def get(self , req , *args , **kwargs):
        return self.retrieve(req , *args , **kwargs)
    def put(self , req , *args , **kwargs):
        return self.update(req , *args , **kwargs)
    def delete(self , req , *args , **kwargs):
        return self.destroy(req , *args , **kwargs)    

