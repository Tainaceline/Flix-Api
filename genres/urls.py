from django.contrib import admin
from django.urls import path
from genres.views import GenCreateListView, GenreRetriveUpdateDestroyView


urlpatterns = [
   path('genre/',GenCreateListView.as_view(),name='genre_create_view'),
   path('genre/<int:pk>/',GenreRetriveUpdateDestroyView.as_view(),name='genre_retrive_update_destroy'),

]