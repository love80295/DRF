from django.contrib import admin
from django.urls import path
from api.views import Student_detail , Student_detail_2
urlpatterns = [
    path('admin/', admin.site.urls),
    path('info/<int:pk>/' , Student_detail),
    path('allinfo' , Student_detail_2),
]
