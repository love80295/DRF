from rest_framework.permissions import BasePermission

class Mypermission(BasePermission) :
    def has_permission(self, request, view):
        if request.method == 'GET' or request.method == 'POST' :
            return True
        else :
            return False