from django.db import models
NATIONALITY_CHOISES = (

    ('BR','Brasil'),
    ('EUA','Estados Unidos')
)

# Create your models here.
class Actor(models.Model):
    name=models.CharField(max_length=200)
    data= models.DateField(null=True,blank=True)
    nationality=models.CharField(max_length=100,choices=NATIONALITY_CHOISES,blank=True,null=True)


    def __str__(self):
        return self.name