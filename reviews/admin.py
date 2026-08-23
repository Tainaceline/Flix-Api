from django.contrib import admin
from reviews.models import Review

# Register your models here.
@admin.register(Review)
class Review(admin.ModelAdmin):
    list_display = ('id','movie','stars','comment',)




  

# Register your models here.
