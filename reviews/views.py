from django.shortcuts import render

from rest_framework import generics
from reviews.models import Review
from reviews.serializers import ReviewSerializer

# Create your views here.
class ReviwCreateListView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

class ReviewRetriseUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer