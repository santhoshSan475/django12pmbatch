from django.urls import path
from . import views

urlpatterns = [
    path("passanger/",views.passangerView,name="pView"),
    path("pCreate/",views.passangerCreateView,name="passangerCreation"),
    path("pUpdate/<int:id>/",views.passangerUpdateView,name="passangerUpdation"),
    path("pDelete/<int:id>/",views.passangerDeleteView,name="passangerDeletion")
]