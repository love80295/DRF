from django.contrib import admin
from django.urls import path , include
from api import views
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView , TokenRefreshView , TokenVerifyView

router = DefaultRouter()
router.register('api' , views.StudentAPI , basename='studentapi')



urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , include(router.urls)),
    path('gettoken/' , TokenObtainPairView.as_view()),
    path('refreshtoken/' , TokenRefreshView.as_view()),
    path('verify/' , TokenVerifyView.as_view())
]
