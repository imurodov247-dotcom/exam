from django.contrib import admin
from .models import Movie

# Register your models here.
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "director", "genre", "release_date", "rating"]
    search_fields = ["title", "director", "genre"]
    list_filter = ["rating", "director", "genre"]