"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from apps.blog import views

app_name = 'blog'

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('about/', views.about, name='about'),
    path('create-post/', views.create_post, name='article_create'),
    path('update-post/<int:pk>/', views.update_post, name='article_update'),
    path('disp/', views.LoggedView.as_view()),
    path('category/<slug:my_slug>/', views.posts_by_category, name='posts_by_category'),
    path('tag/<slug:my_slug>/', views.posts_by_tags, name='posts_by_tags'),
    path('<int:pk>/', views.article_detail, name='article_detail'),

    path('test/', views.TestView.as_view(), name='test'),
    path('feedback/', views.feedback_raw, name='feedback'),

    path('login/', views.LoginView.as_view(), name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('me/', views.get_me, name='me'),
]


