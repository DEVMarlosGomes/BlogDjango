from django.shortcuts import render
from .models import Recipe

def index(request):
    recipes = Recipe.objects.all()
    return render(request, 'posts/index.html', {'recipes': recipes})
