from rest_framework import serializers
from .models import Author,Quote


class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = "__all__"


class AuthorSerializer(serializers.ModelSerializer):
    quotes = QuoteSerializer(many=True)
    class Meta:
        model = Author
        fields = "__all__"