from django.contrib import admin
from django.urls import path
from api.views import StudentList , StudentCreate  , StudentRet , StudentUpdate , StudentDestroy , StudentListCreate , StudentRetUpdateDestroy


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('api/' , StudentList.as_view()),
    #  path('api/' , StudentListCreate.as_view()),
    # path('api/<int:pk>/' , StudentRet.as_view()),
    # path('api/<int:pk>/' , StudentUpdate.as_view()),
     path('api/<int:pk>/' , StudentRetUpdateDestroy.as_view()),

]
