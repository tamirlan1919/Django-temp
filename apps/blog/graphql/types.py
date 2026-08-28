from django.db.models import Q
import graphene
from graphene_django import DjangoObjectType
from apps.blog.models import Category, Tag, UserProfile, Post


class CategoryType(DjangoObjectType):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug')


class TagType(DjangoObjectType):
    class Meta:
        model = Tag
        fields = ('id', 'name', 'slug')


class AuthorType(DjangoObjectType):
    username = graphene.String(required=True)

    class Meta:
        model = UserProfile
        fields = ('id', 'bio', 'avatar', 'github_url', 'telegram', 'username')

    @staticmethod
    def resolve_username(root, info):
        return info.context['username']


class PostType(DjangoObjectType):
    short_content = graphene.String(required=True)

    class Meta:
        model = Post
        fields = ('id', 'title', 'slug', 'content', 'is_published', 'view_count',
                  'created_at', 'updated_at', 'author')

    @staticmethod
    def resolve_short_content(root, info):
        return root.content[:100]+'...'

