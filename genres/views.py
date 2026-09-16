from django.shortcuts import render
from genres.models import Genre
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from genres.serializers import GenreSerializer



class GenCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated)
    queryset=Genre.objects.all()
    serializer_class=GenreSerializer

class GenreRetriveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Genre.objects.all()
    serializer_class=GenreSerializer



