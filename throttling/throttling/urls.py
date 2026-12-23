# from django.contrib import admin
# from django.urls import path , include
# from api import views
# from rest_framework.routers import DefaultRouter

# router = DefaultRouter()
# router.register('api' , views.StudentAPI , basename='studentapi')



# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('' , include(router.urls)),
#     path('auth/' , include('rest_framework.urls' , namespace = 'rest_framework')),
# ]


from django.contrib import admin
from django.urls import path
from api.views import StudentList , StudentCreate  , StudentRet , StudentUpdate , StudentDestroy


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/' , StudentList.as_view()),
    path('api/' , StudentCreate.as_view()),
    path('api/<int:pk>/' , StudentRet.as_view()),
    path('api/<int:pk>/' , StudentUpdate.as_view()),
    path('api/<int:pk>/' , StudentDestroy.as_view()),

]
