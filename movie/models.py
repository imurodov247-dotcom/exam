from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=255)
    director = models.CharField(max_length=255)
    genre = models.CharField(
        max_length=50,
        choices=[
            ("detektiv", "Detektiv"),
            ("jangari", "Jangari"),
            ("dramma", "Dramma"),
        ],
        default="detektiv"
    )
    release_date = models.DateField()
    rating = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='movies/', null=True, blank=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Movie'
        verbose_name_plural = 'Movies'
