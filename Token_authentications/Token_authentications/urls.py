from django.contrib import admin
from django.urls import path , include
from api import views
from rest_framework.routers import DefaultRouter
from api.auth import CustomAuthToken
router = DefaultRouter()
router.register('api' , views.StudentAPI , basename='studentapi')



urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , include(router.urls)),
    path('gettoken/' , CustomAuthToken.as_view()),
]
