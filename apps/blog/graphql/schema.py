import graphene

from apps.blog.graphql.queries import Query
from apps.blog.graphql.mutations import Mutation


schema = graphene.Schema(query=Query, mutation=Mutation)