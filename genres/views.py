from django.shortcuts import render
from genres.models import Genre
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
import json

from rest_framework import generics
from genres.serializers import GenreSerializer



class GenCreateListView(generics.ListCreateAPIView):
    queryset=Genre.objects.all()
    serializer_class=GenreSerializer

class GenreRetriveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Genre.objects.all()
    serializer_class=GenreSerializer



@csrf_exempt
def genre_create_list_view(request):
    if request.method =='GET':
      genres=Genre.objects.all()
      data=[{'id': genre.id,'name': genre.name}for genre in genres]
      return JsonResponse(data,safe=False)
    elif request.method == 'POST':
        data=json.loads[request.body.decode('utf-8')]
        new_genre=Genre(name=data['name'])
        new_genre.save()
        return JsonResponse({'id': new_genre.id,'name' : new_genre.name})
def genre_detail_view(request,pk):
    genre=get_object_or_404(Genre,pk=pk)
    data={'id' : genre.id, 'name': genre.name}
    return JsonResponse(data)