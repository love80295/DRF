
from django.contrib import admin
from django.urls import path
from api.views import Get_student
urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/' , Get_student),
]
