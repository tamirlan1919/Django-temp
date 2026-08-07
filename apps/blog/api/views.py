from rest_framework.views import APIView
from django.db.models import Q
from rest_framework import status
from rest_framework.response import Response

from apps.blog.api.filters import PostFilter
from apps.blog.api.permissions import IsAuthorOrStaffReadOnly
from apps.blog.models import Category, Post, Tag, UserProfile
from apps.blog.api.serializers import CategorySerializer, PostSerializer, AuthorSerializer
from rest_framework.permissions import  IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.filters import SearchFilter, OrderingFilter

from rest_framework import viewsets

from apps.blog.api.pagination import PostPageNumberPagination
# class PostListAPIView(APIView):
#     permission_classes = [IsAuthorOrStaffReadOnly]
#     pagination_class = PostPageNumberPagination
#     def get(self, request): #
#         posts = (
#             Post.objects
#             .filter(is_published=True)
#             .select_related('author', 'category') #N+1
#             .prefetch_related('tags') #удаляются дубликаты
#             .order_by('-created_at') #Сортировка
#                  )
#
#         paginator = self.pagination_class()
#
#         page = paginator.paginate_queryset(
#             posts,
#             request,
#             view=self
#         )
#
#         serializer = PostSerializer(page, many=True, context={'request': request})
#         return paginator.get_paginated_response(serializer.data)
#
#     def post(self, request):
#         serializer = PostSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         author = UserProfile.objects.first()
#         post = serializer.save(author=author)
#         serializer_response = PostSerializer(post)
#         return Response(serializer_response.data, status=status.HTTP_201_CREATED)


class PostAPIViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PostFilter
    search_fields = [
        'title',
        'content'
    ]
    ordering_fields = [
        'created_at',
        'views_count'
    ]
    pagination_class = PostPageNumberPagination


class CaregoryAPIView(APIView):
    def get(self, request):
        data = Category.objects.all()
        serializer = CategorySerializer(data, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = serializer.save()
        serializer_response = CategorySerializer(category,)
        return Response(serializer_response.data, status=status.HTTP_201_CREATED)


class AuthorAPIView(APIView):
    def get(self, request):
        data = UserProfile.objects.all()
        serializer = AuthorSerializer(data, many=True)
        return Response(serializer.data)


class MeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = UserProfile.objects.get(user=request.user)
        serialiser = AuthorSerializer(profile)
        return Response({
            'id': request.user.id,
            'username': request.user.username,
            'email': request.user.email,
            'profile': serialiser.data
        })