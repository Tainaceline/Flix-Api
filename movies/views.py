from django.shortcuts import render
from rest_framework import generics
from movies.models import Movie
from movies.serializer import MovieSerializer

# Create your views here.

class MovieCreateListView(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
class MovieRetriveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer