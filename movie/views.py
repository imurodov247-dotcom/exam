from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
from .forms import MovieForm
from django.db import models  

def index(request):
    kinolar = Movie.objects.all().order_by('-release_date')
    return render(request, "movie/index.html", {"kinolar": kinolar})

def movie_detail(request, pk):
    kino = get_object_or_404(Movie, pk=pk)
    return render(request, "movie/detail.html", {"kino": kino})

def create_kino(request):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = MovieForm()
    return render(request, "movie/create.html", {"form": form})

def update_kino(request, pk):
    kino = get_object_or_404(Movie, pk=pk)
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES, instance=kino)
        if form.is_valid():
            form.save()
            return redirect("movie_detail", pk=kino.pk)
    else:
        form = MovieForm(instance=kino)
    return render(request, "movie/update.html", {"form": form, "kino": kino})

def delete_kino(request, pk):
    kino = get_object_or_404(Movie, pk=pk)
    if request.method == "POST":
        kino.delete()
        return redirect("index")
    return render(request, "movie/confirm_delete.html", {"kino": kino})

def search(request):
    title = request.GET.get("title", "").strip()
    director = request.GET.get("director", "").strip()
    genre = request.GET.get("genre", "").strip()
    rating = request.GET.get("rating", "").strip()
    description = request.GET.get("description", "").strip()

    kinolar = Movie.objects.all()

    if title:
        kinolar = kinolar.filter(title__icontains=title)
    if director:
        kinolar = kinolar.filter(director__icontains=director)
    if genre:
        kinolar = kinolar.filter(genre__icontains=genre)
    if rating:
        try:
            kinolar = kinolar.filter(rating=rating)
        except:
            pass
    if description:
        kinolar = kinolar.filter(description__icontains=description)

    return render(request, "movie/search.html", {"kinolar": kinolar, "saved": request.GET})
