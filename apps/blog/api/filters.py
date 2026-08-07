from django_filters import rest_framework as filters
from apps.blog.models import Post


class PostFilter(filters.FilterSet):
    category = filters.CharFilter(field_name='category__slug', lookup_expr='iexact')
    tag = filters.CharFilter(field_name='tags__slug', lookup_expr='iexact')
    author = filters.CharFilter(field_name='author__user__username', lookup_expr='iexact')
    is_published = filters.BooleanFilter(field_name='is_published')
    min_views = filters.NumberFilter(field_name='views_count', lookup_expr='gte')
    max_views = filters.NumberFilter(field_name='views_count', lookup_expr='lte')
    created_after = filters.DateFilter(field_name='created_at', lookup_expr='date__gte')
    created_before = filters.DateFilter(field_name='created_at', lookup_expr='date__lte')


    class Meta:
        model = Post
        fields = (
            'category',
            'tag',
            'author',
            'is_published',
            'min_views',
            'max_views',
            'created_after',
            'created_before'
        )

