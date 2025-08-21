from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet

router_v1 = DefaultRouter()
router_v1.register("profile", UserViewSet, basename="profile")

router_v2 = DefaultRouter()
router_v2.register("profile", UserViewSet, basename="profile-v2")

urlpatterns = [
    path("api/v1/", include((router_v1.urls, "v1"), namespace="v1")),
    path("api/v2/", include((router_v2.urls, "v2"), namespace="v2")),
]
