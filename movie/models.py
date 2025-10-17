from django.db import models


# Create your models here.
class Movie (models.Model):
    title = models.CharField()
    director = models.CharField()
    genre = models.CharField(choices=[
        ("detektiv","Detektiv"),
        ("jangari", "Jangari"),
        ("dramma","dramma")
        ], default="detektiv")
    release_date = models.DateField(auto_now_add=True)
    rating = models.DecimalField(max_digits=10,decimal_places=2)
    description = models.TextField()
    image = models.ImageField()
    
    def __str__(self):
        return self.title
    
    class Meta :
        verbose_name = 'Movie'
        verbose_name_plural = 'Movies'
        