from django.db import models

# Create your models here.


class Post(models.Model):

    title = models.CharField(max_length=200, verbose_name='Загаловок')
    slug = models.SlugField(max_length=220, unique=True, blank=True, verbose_name='URL поста')
    content = models.TextField(blank=True, verbose_name='Содержимое')
    is_published = models.BooleanField(default=False, verbose_name='Опубликован')
    image = models.ImageField(upload_to='uploads/posts/', null=True, blank=True)
    views_count = models.PositiveIntegerField(default=0, verbose_name='Просмотры')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'
        ordering = ['-created_at']

    def __str__(self):
        return f'Post {self.title}'

