from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register("feedback",views.FeedbackViewSetView,basename="fb")


urlpatterns = [
   # path("feedback/",views.FeedbackApiView.as_view()),
   # path("feedback/<int:pk>/",views.FeedbackMoreInfoView.as_view())
   #  path("generics/",views.FeedBackGenericView.as_view()),
   #  path("generics/<int:pk>/", views.FeedBackGenericAdvanceView.as_view()),
    path("",include(router.urls))
]



