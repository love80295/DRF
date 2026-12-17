from django.contrib import admin
from django.urls import path
from api.views import over
urlpatterns = [
    path('admin/', admin.site.urls),
    path('over/' , over),
    path('over/<int:pk>/' , over)
]
