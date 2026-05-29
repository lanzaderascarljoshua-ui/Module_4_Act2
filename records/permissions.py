from rest_framework.permissions import BasePermission

class IsAdminOrFaculty(BasePermission):
    def has_permission(self, request, view):
        # Ensure the user is logged in before checking their groups
        if not request.user or not request.user.is_authenticated:
            return False
            
        # Check if the user belongs to either 'Admin' or 'Faculty' groups
        return request.user.groups.filter(name__in=['Admin', 'Faculty']).exists()