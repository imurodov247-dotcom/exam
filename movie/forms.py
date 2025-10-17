from django import forms
from .models import Movie


class MovieForm(forms.ModelForm):
        class Meta :
            model = Movie
            fields = ['title','director','genre','release_date','rating','description','image']
