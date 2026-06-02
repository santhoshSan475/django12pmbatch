from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register("profileView",views.ProfileViewSet,basename="profileData")
router.register("userView",views.UserViewSet,basename="userData")



urlpatterns = [
    path("",include(router.urls))
]
