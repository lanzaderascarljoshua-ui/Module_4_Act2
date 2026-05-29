import logging
from django.http import JsonResponse
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.response import Response
from rest_framework import status

# Correct import for django-ratelimit's core logic function
from django_ratelimit.core import is_ratelimited

from .models import StudentRecord
from .serializers import StudentRecordSerializer
from .permissions import IsAdminOrFaculty

# Set up logging reference from settings
security_logger = logging.getLogger('security_logger')


# 1. Root Landing Page View
def api_root_landing(request):
    return JsonResponse({
        "message": "Welcome to the Secure Student Records API",
        "endpoints": {
            "token_auth": "/api/token/",
            "student_records": "/api/student-records/"
        }
    })


# 2. Secured Viewset for Student Records (Lab 1)
class StudentRecordViewSet(ModelViewSet):
    serializer_class = StudentRecordSerializer

    def get_queryset(self):
        user = self.request.user
        # Admin and Faculty can see all records
        if user.groups.filter(name__in=['Admin', 'Faculty']).exists() or user.is_staff:
            return StudentRecord.objects.all()
        # Students can only see their own records
        return StudentRecord.objects.filter(owner=user)

    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            permission_classes = [IsAdminUser]  # Only Admin
        elif self.action in ['update', 'partial_update']:
            permission_classes = [IsAdminOrFaculty]  # Admin or Faculty
        else:
            permission_classes = [IsAuthenticated]  # Logged-in view access
        return [permission() for permission in permission_classes]


# 3. Corrected Rate Limited Login View with Logging (Lab 2)
class RateLimitedTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        # Explicitly pass 'fn=self.post' to prevent ImproperlyConfigured exceptions
        was_limited = is_ratelimited(
            request=request._request,  # Use the native Django request wrapper
            key='ip', 
            rate='5/m', 
            fn=self.post,              # Added to let ratelimit know the function context
            increment=True
        )
        
        if was_limited:
            # Capture the client IP safely
            client_ip = request.META.get('REMOTE_ADDR', 'Unknown IP')
            security_logger.warning(f"Brute-force alert: Rate limit exceeded by IP {client_ip}")
            
            return Response(
                {"detail": "Too many requests. Try again later."}, 
                status=status.HTTP_429_TOO_MANY_REQUESTS
            )
        
        return super().post(request, *args, **kwargs)