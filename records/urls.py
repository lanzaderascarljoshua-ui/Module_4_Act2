from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentRecordViewSet, RateLimitedTokenObtainPairView, api_root_landing
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()
router.register(r'student-records', StudentRecordViewSet, basename='student-record')

urlpatterns = [
    path('', api_root_landing, name='api-landing'),
    path('api/', include(router.urls)),
    path('api/token/', RateLimitedTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]