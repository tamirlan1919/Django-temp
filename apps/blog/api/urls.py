from django.urls import path
from rest_framework.routers import DefaultRouter
from apps.blog.api import views

app_name = 'blog_api'

urlpatterns = [
    path('posts/', views.PostListAPIView.as_view(), name='manual_posts'),
    path('categories/', views.CaregoryAPIView.as_view(), name='categories'),
    path('authors/', views.AuthorAPIView.as_view(), name='authors'),
]