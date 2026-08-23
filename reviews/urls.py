from django.contrib import admin
from django.urls import path
from reviews.views import ReviewRetriseUpdateDestroy, ReviwCreateListView



urlpatterns = [

    path('reviews/', ReviwCreateListView.as_view(), name = 'reviw_create_list' ),
    path('reviws/<int:pk>/', ReviewRetriseUpdateDestroy.as_view(), name='reviews')
  
]