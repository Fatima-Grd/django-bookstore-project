from rest_framework.permissions import BasePermission



class IsBookOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user



