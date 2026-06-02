from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register("product",views.ProductApiView,basename="product")

urlpatterns = [
    path("",include(router.urls)),
    path("productList/",views.productDetails,name="products")
]
