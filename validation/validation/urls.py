from django.contrib import admin
from django.urls import path
from api.views import Create_student
urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/' , Create_student)
]
