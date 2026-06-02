from django.urls import path
from . import views

urlpatterns = [
    path("empRegister/",views.employeeRegistrationView,name='register'),
    path("empView/",views.employeeDetailsView,name='details'),
    path("sampleView/",views.sampleFormView),
]