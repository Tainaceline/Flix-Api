from django.db import models
from movies.models import Movie
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.
class Review(models.Model):
  movie = models.ForeignKey(Movie, on_delete=models.PROTECT,related_name='review')

  stars = models.IntegerField(
      validators=[
        MinValueValidator(0, 'Avaliação não pode ser inferior a 0 estrelas.'),
        MaxValueValidator(5, 'Avaliação não pode ser superior a 5 estrelas.'),

      ]

  )
  comment = models.TextField(blank=True, null= True)

  