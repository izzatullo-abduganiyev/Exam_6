from django.contrib import admin

from Movies.models import Movie

# Register your models here.
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'genre', 'release_date', 'rating')
    search_fields = ('title', 'director', 'genre')
    list_filter = ('genre', 'release_date')