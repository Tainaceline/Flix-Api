from django.contrib import admin
from django.urls import path
from movies.views import MovieCreateListView,MovieRetriveUpdateDestroy


urlpatterns = [

    path('movies/', MovieCreateListView.as_view(), name= 'movies_create_list'),
    path('movies/<int:pk>/', MovieRetriveUpdateDestroy.as_view(), name = 'movies'),
]