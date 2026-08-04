from rest_framework.views import APIView
from django.db.models import Q
from rest_framework import status
from rest_framework.response import Response

from apps.blog.api.permissions import IsAuthorOrStaffReadOnly
from apps.blog.models import Category, Post, Tag, UserProfile
from apps.blog.api.serializers import CategorySerializer, PostSerializer, AuthorSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.viewsets import ViewSet

class PostListAPIView(APIView):
    permission_classes = [IsAuthorOrStaffReadOnly]
    def get(self, request): #
        posts = (
            Post.objects
            .filter(is_published=True)
            .select_related('author', 'category')
            .prefetch_related('tags')
            .order_by('-created_at')
                 )
        serializer = PostSerializer(posts, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        author = UserProfile.objects.first()
        post = serializer.save(author=author)
        serializer_response = PostSerializer(post)
        return Response(serializer_response.data, status=status.HTTP_201_CREATED)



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