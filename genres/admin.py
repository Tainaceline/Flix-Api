from django.contrib import admin
from genres.models import Genre

# Register your models here.
@admin.register(Genre)
class Genre(admin.ModelAdmin):
    list_display=('id','name')