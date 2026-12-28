from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsTaskOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner_id == request.user.id
