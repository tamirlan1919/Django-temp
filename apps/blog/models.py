from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
# Create your models here.


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='Пользователь')
    bio = models.TextField(blank=True, verbose_name='О себе')
    avatar = models.ImageField(
        upload_to='avatars/',
        null=True,
        blank=True,
        verbose_name='Аватар'
    )
    github_url = models.URLField(blank=True, verbose_name='GitHub')
    telegram = models.CharField(max_length=100, blank=True, verbose_name='Telegram')

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'


    def __str__(self):
        return 'User: ' + self.user.username


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Название')
    slug = models.SlugField(max_length=120, unique=True, verbose_name='URL')
    description = models.TextField(blank=True, verbose_name='Описание категории')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name='Загаловок', db_index=True)
    category = models.ForeignKey("Category",
                                 on_delete=models.SET_NULL,
                                 null=True, #В админ панели может быть NULL
                                 blank=True, #При создании может быть NULL
                                 related_name='posts',
                                verbose_name='Категория')
    author = models.ForeignKey('UserProfile', on_delete=models.CASCADE, blank=True, null=True,
                                  related_name='author_posts')
    tags = models.ManyToManyField(
        'Tag',
        blank=True,
        related_name='posts',
        verbose_name='Теги'
    )
    slug = models.SlugField(max_length=220, unique=True, blank=True, verbose_name='URL поста', db_index=True)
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

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name='Название')
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name='URL поста')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
        ordering = ['name']

    def __str__(self):
        return f'{self.name}'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
