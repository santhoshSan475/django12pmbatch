from django.urls import path
from . import views

urlpatterns = [
    path("welcome/",views.welcomeScript,name="welcome-page"),
    path("sample/",views.samplePage,name="sample-text"),
    path("student/<str:name>/<str:course>/<int:age>/",views.StudentInfo,name="student-info"),
    path("home/<str:name>/",views.homePage,name="HomePage"),
    path("about/<str:name>/",views.aboutPage,name="about-page"),
    path("index/",views.indexPage),
]