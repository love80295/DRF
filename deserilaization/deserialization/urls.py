from django.contrib import admin
from django.urls import path
from api.views import Student_create
urlpatterns = [
    path('admin/', admin.site.urls),
    path('stucreate/' , Student_create)
]
