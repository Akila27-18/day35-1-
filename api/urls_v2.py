from rest_framework.routers import DefaultRouter
from accounts.views import UserViewSet

router = DefaultRouter()
router.register("profile", UserViewSet, basename="profile-v2")

urlpatterns = router.urls
