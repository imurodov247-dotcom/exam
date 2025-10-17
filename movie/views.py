from django.shortcuts import render,redirect
from .models import Movie
from .forms import MovieForm

 # Create your views here.

def index(request):
    kinolar = Movie.objects.all()
    return render(request,"movie/index.html",{"kinolar":kinolar})


def create_kino(request):
    form = MovieForm()
    print(form)
    
    if request.method =="POST":
        form = Movie(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    return render(request,"movie/create.html", {"form": form})

def search(request):
    tit = request.GET.get("title")  
    dir = request.GET.get('director')  
    gen = request.GET.get('genre')  
    rat = request.GET.get('rating')
    desc = request.GET.get('description')
      
    
    if not tit and not dir and not gen and not rat :
            return render (request,"movie/search.html", {"kinolar" : []})  

        
    kinolar = Movie.objects.all()

    if tit :
        kinolar = kinolar.filter(title__contains = tit) 
     
    if dir :
        kinolar = kinolar.filter(director__contains = dir)
        
    if gen :
        kinolar = kinolar .filter(gen__contains = gen)
        
    if desc : 
        kinolar = kinolar.filter(desc__contains = desc)
        
        
    return render (request,"movie/search.html", {"kinolar" : kinolar, 'saved': request.GET})  
         
def delete(request):
    tit = request.DELETE.delete("title")  
    dir = request.DELETE.delete('director')  
    gen = request.DELETE.delete('genre')  
    rat = request.DELETE.delete('rating')
    desc = request.DELETE.delete('description')
      
      
    return render (request,"movie/delete.html", {"kinolar" : kinolar, 'saved': request.DELETE})