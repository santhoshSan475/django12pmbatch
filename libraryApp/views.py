from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .serializers import ProfileSerializer,UserSerializer
from .models import Profile,NewUser
# Create your views here.


class ProfileViewSet(ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer


class UserViewSet(ModelViewSet):
    queryset = NewUser.objects.all()
    serializer_class = UserSerializer


