from django.contrib import admin
from movies.models import Movie

# Register your models here.
@admin.register(Movie)
class Movie(admin.ModelAdmin):
    list_display=('id','title','genre', 'release_date',)