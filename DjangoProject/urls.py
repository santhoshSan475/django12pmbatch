"""
URL configuration for DjangoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("simpleApp/",include("simpleApp.urls")),
    path("sharingApp/",include("sharingApp.urls")),
    path("modelApp/",include("modelApp.urls")),
    path("api/v1/",include("studentApp.urls")),
    path("api/v2/",include("feedbackApp.urls")),
    path("api/v3/",include("QuoteApp.urls")),
    path("api/v6/",include("libraryApp.urls")),
    path("api/v4/",include("ManyToMany.urls")),
    path("api/v5/",include("ormApp.urls"))
]
