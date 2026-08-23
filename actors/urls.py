from django.urls import path
from django.contrib import admin
from actors.views import ActorCreateListView, ActorRetriveUpdateDestroyView


urlpatterns = [
  path('actors/', ActorCreateListView.as_view(), name = 'actor_create_view'),
  path('actors/<int:pk>/', ActorRetriveUpdateDestroyView.as_view(), name= 'actor_detail_view'),

]