from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register("authorApi",views.AuthorApiView,basename="authorData")
router.register("quoteApi",views.QuoteApiView,basename="quoteData")

urlpatterns = [
    path("",include(router.urls))
]
