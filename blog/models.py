from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField('Categoria', max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField('Título', max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    excerpt = models.TextField('Resumo', max_length=280, blank=True)
    content = models.TextField('Conteúdo')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='posts')
    cover = models.CharField('Imagem de capa (static/img/...)', max_length=200, blank=True, default='img/banner.svg')
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    published = models.BooleanField('Publicado', default=True)
    featured = models.BooleanField('Destaque', default=False)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if not self.excerpt:
            self.excerpt = (self.content[:260] + '...') if len(self.content) > 260 else self.content
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
