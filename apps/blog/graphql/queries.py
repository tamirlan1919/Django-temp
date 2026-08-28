import graphene
from django.db.models import Q
from graphql import GraphQLError

from apps.blog.models import Category, Post, Tag
from apps.blog.graphql import PostType, CategoryType, TagType


def post_queryset():
    return (
        Post.objects
        .select_related('category', 'author__user')
        .prefetch_related('tags')
        .order_by('-created_at')
    )


class Query(graphene.ObjectType):
    all_posts = graphene.List(
        graphene.NonNull(PostType),
        search=graphene.String(),
        category=graphene.String(),
        limit=graphene.Int(default_value=10),
    )
    post = graphene.Field(PostType, id=graphene.ID(required=True))
    categories = graphene.List(graphene.NonNull(CategoryType))


    @staticmethod
    def resolve_all_posts(root, info, search=None, category=None, limit=10):
        limit = min(limit, 100)
        queryset = PostType.get_queryset(post_queryset(), info)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | Q(content__icontains=search)
            )

        if category:
            queryset = queryset.filter(category=category)

        if limit:
            queryset = queryset[:limit]

        return queryset[:limit]

    @staticmethod
    def resolve_post(root, info, id):
        queryset = PostType.get_queryset(post_queryset(), info)
        return queryset.filter(pk=id).first()

    @staticmethod
    def resolve_categories(root, info):
        return Category.objects.all()
