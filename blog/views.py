from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Post, Category
from .forms import ContactForm
from django.contrib import messages

def index(request):
    destaque = Post.objects.filter(published=True, featured=True).order_by('-created_at')[:3]
    posts = Post.objects.filter(published=True, featured=False).order_by('-created_at')
    return render(request, 'blog/index.html', {'destaque': destaque, 'posts': posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, published=True)
    relacionados = Post.objects.filter(published=True, category=post.category).exclude(id=post.id)[:3]
    return render(request, 'blog/post_detail.html', {'post': post, 'relacionados': relacionados})

def category_list(request, slug):
    categoria = get_object_or_404(Category, slug=slug)
    posts = categoria.posts.filter(published=True)
    return render(request, 'blog/category_list.html', {'categoria': categoria, 'posts': posts})

def about(request):
    return render(request, 'blog/about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Mensagem enviada! Em breve entraremos em contato.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'blog/contact.html', {'form': form})

def search(request):
    q = request.GET.get('q', '')
    results = Post.objects.filter(published=True).filter(
        Q(title__icontains=q) | Q(content__icontains=q) | Q(excerpt__icontains=q)
    ) if q else []
    return render(request, 'blog/search_results.html', {'q': q, 'results': results})
