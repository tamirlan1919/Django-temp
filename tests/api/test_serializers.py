import pytest
from apps.blog.api.serializers import CategorySerializer

@pytest.mark.django_db
@pytest.mark.parametrize(
    'name',
    ['спам', 'Много СПАМ контента', 'спАм категория']
)
def test_category_serializer_reject_spam(name):
    serializer = CategorySerializer(data={'name': name})
    assert serializer.is_valid() is False
    assert 'name' in serializer.errors


