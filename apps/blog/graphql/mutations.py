import graphene
from django.db import transaction
from graphql import GraphQLError

from apps.blog.graphql import PostType
from apps.blog.models import Category, Post, UserProfile


class CreatePostInput(graphene.InputObjectType):
    title = graphene.String(required=True)
    content = graphene.String(required=True)
    category_id = graphene.ID()
    is_published = graphene.Boolean(default_value=False)


class CreatePost(graphene.Mutation):
    class Arguments:
        input = CreatePostInput(required=True)

    ok = graphene.Boolean(required=True)
    post = graphene.Field(PostType)
    errors = graphene.List(
        graphene.NonNull(graphene.String),
        required=True,
    )

    @classmethod
    @transaction.atomic
    def mutate(cls, root, info, input):
        user = info.context.user

        if not user.is_authenticated:
            raise GraphQLError(
                "Authentication credentials were not provided"
            )

        title = input.title.strip()
        content = input.content
        category = None

        if len(title) < 5:
            return cls(
                ok=False,
                post=None,
                errors=["Title is too short"],
            )

        if input.category_id:
            try:
                category = Category.objects.get(pk=input.category_id)
            except Category.DoesNotExist:
                return cls(
                    ok=False,
                    post=None,
                    errors=["Category does not exist"],
                )

        profile, _ = UserProfile.objects.get_or_create(user=user)

        post = Post.objects.create(
            title=title,
            content=content,
            category=category,
            author=profile,
            is_published=input.is_published,
        )

        return cls(
            ok=True,
            post=post,
            errors=[],
        )


class Mutation(graphene.ObjectType):
    create_post = CreatePost.Field()