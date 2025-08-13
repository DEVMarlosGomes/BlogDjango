from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('sobre/', views.about, name='about'),
    path('contato/', views.contact, name='contact'),
    path('buscar/', views.search, name='search'),
    path('categoria/<slug:slug>/', views.category_list, name='category_list'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
]
