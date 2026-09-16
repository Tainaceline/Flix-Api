from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from actors.models import Actor
from actors.serializers import ActorSerializer



class ActorCreateListView(generics.ListAPIView):
    permission_classes = (IsAuthenticated)
    queryset=Actor.objects.all()
    serializer_class= ActorSerializer

class ActorRetriveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Actor.objects.all()
    serializer_class=ActorSerializer