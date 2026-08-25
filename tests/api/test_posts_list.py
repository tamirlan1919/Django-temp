import pytest
from django.urls import reverse
from rest_framework import status


def test_post_list_uses_project(api_client, post):
    url = reverse('blog_api:posts-list')
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.data, dict)
    assert response.data['count'] == 1