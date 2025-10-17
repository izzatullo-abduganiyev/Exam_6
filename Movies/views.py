from django.shortcuts import render, redirect

from .models import Movie
from .form import MovieForm

# Create your views here.

def home(request):
    movies = Movie.objects.all()
    return render(request, 'movie/home.html', {'movies': movies})

def create(request):
    form = MovieForm()
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request, 'movie/create.html', {'form': form})

def movie(request, id):
    movie = Movie.objects.get(id=id)
    return render(request, 'movie/movie.html', {'movie': movie})

def update(request, id):
    movie = Movie.objects.get(id=id)
    form = MovieForm(instance=movie)
    
    if request.method == 'POST':
        movie = Movie.objects.get(id=id)
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    return render(request, 'movie/update.html', {'form': form, 'movie': movie})

def delete(request, id):
    movie = Movie.objects.get(id=id)
    if request.method == 'POST':
        movie.delete()
        return redirect('home')
    return render(request, 'movie/delete.html', {'movie': movie})

def search(request):
    movies = []
    title = request.GET.get('title')
    director = request.GET.get('director')
    genre = request.GET.get('genre')
    rating = request.GET.get('rating')
    description = request.GET.get('rating')

    if not any([title, director, genre, rating, description]):
        return render(request, 'movie/search.html', {'movies': movies})
    movies = Movie.objects.all()
    if title:
            movies = movies.filter(title__icontains=title)

    if director:
        movies = movies.filter(director__icontains=director)

    if genre:
        movies = movies.filter(genre__icontains=genre)

    if rating:
        movies = movies.filter(rating__gt=rating)
    
    if description:
        movies = movies.filter(description__icontains=description)
    
    return render(request, 'movie/search.html', {'movies': movies, 'saved':request.GET})