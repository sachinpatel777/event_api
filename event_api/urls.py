from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from core.views import EventViewSet, RSVPViewSet, ReviewListCreateView

router = DefaultRouter()
router.register('events', EventViewSet, basename='events')
router.register('rsvp', RSVPViewSet, basename='rsvp')
router.register('reviews', ReviewListCreateView, basename='reviews')

urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT Token URLs
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # API routes
    path('api/', include(router.urls)),
]
