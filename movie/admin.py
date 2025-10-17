from django.contrib import admin
from .models import Movie

# Register your models here.
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ["release_date","description","image"]
    search_fields = ["title"]
    list_filter = ["rating","director"]
