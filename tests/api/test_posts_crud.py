import pytest
from django.urls import reverse
from apps.blog.models import Post

def valid_post_payload(category):
    return {
        'title': 'New API Article',
        'content': 'A useful article about testong',
        'category_id': category.id,
        'is_published': True
    }


def test_anonymous_user_cannot_create_post(api_client, category):
    url = reverse('blog_api:posts-list')
    response = api_client.post(url, valid_post_payload(category), format='json')
    assert  response.status_code == 401


def test_authenticated_user_create_post(api_client, author_user, category):
    api_client.force_authenticate(user=author_user)
    url = reverse('blog_api:posts-list')
    response = api_client.post(url, valid_post_payload(category), format='json')
    assert response.status_code == 201

def test_other_user_cannot_update(api_client, other_user, post):
    url = reverse('blog_api:posts-detail', args=[post.id])
    api_client.force_authenticate(user=other_user)
    response = api_client.patch(url, {'title': "test title"}, format='json')
    assert response.status_code == 403