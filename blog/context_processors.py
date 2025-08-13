from .models import Category, Post

def basic_context(request):
    return {
        'menu_categories': Category.objects.all()[:10],
        'recent_posts': Post.objects.filter(published=True).order_by('-created_at')[:5],
    }
