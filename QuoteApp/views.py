from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Author,Quote
from .serializers import AuthorSerializer,QuoteSerializer

# Create your views here.


class QuoteApiView(viewsets.ModelViewSet):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer
    lookup_field = "pk"



class AuthorApiView(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    lookup_field = "pk"


