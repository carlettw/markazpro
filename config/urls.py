from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from centers.views import CenterViewSet
from groups.views import GroupViewSet

router = DefaultRouter()
router.register(r"centers", CenterViewSet, basename="centers")
router.register(r"groups", GroupViewSet, basename="groups")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]