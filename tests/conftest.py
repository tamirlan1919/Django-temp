import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from apps.blog.models import Category, Post, UserProfile

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


def create_user_with_profile(username, password='super-key123', **kwargs):
    return User.objects.create_user(
        username=username,
        password=password,
        **kwargs,
    )


@pytest.fixture
def author_user(db):
    return create_user_with_profile('tima')


@pytest.fixture
def other_user(db):
    return create_user_with_profile('other')


@pytest.fixture
def staff_user(db):
    return create_user_with_profile('staff', is_staff=True)


@pytest.fixture
def category(db):
    return Category.objects.create(name='Django', slug='django')


@pytest.fixture
def post(db, author_user, category):
    return Post.objects.create(
        title='Test DRF API',
        slug='test-drf-api',
        content='Pytest helps us project the API contract',
        category=category,
        author=author_user.profile,
        is_published=True,
        views_count=10,
    )







