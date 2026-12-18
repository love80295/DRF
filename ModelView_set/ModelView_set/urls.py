from django.contrib import admin
from django.urls import path , include
from api import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register('api' , views.StudentViewSet , basename='studentapi')
router.register('read' , views.ReadOnlySet , basename='readapi')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , include(router.urls)),
]
