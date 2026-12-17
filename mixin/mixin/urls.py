from django.contrib import admin
from django.urls import path
from api import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/' , views.ListMixin.as_view()),
    path('api/<int:pk>/' , views.RetUpdateDeleteMixin.as_view())
]
