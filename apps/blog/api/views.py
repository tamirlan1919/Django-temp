from rest_framework.views import APIView
from django.db.models import Q
from rest_framework import status
from rest_framework.response import Response

from apps.blog.api.filters import PostFilter
from apps.blog.api.permissions import IsAuthorOrStaffReadOnly, IsManager
from apps.blog.models import Category, Post, Tag, UserProfile
from apps.blog.api.serializers import (
    CategorySerializer, PostSerializer, AuthorSerializer, EmployeesCreateSerializer,
    EmployeesSerializer
)
from rest_framework.permissions import  IsAuthenticated, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import viewsets
from apps.blog.api.pagination import PostPageNumberPagination
from  rest_framework.decorators import action
from apps.blog.api.permissions import IsAuthorOrStaffReadOnly
from drf_spectacular.utils import (
    OpenApiResponse,
    OpenApiExample,
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiTypes
)



@extend_schema_view(
    list=extend_schema(
        tags=['Посты 📃'],
        summary='Список опубликованных постов',
        description='Возвращает пагинированный список.'
        "Поддерживает фильтрацию, поиск и сортировку",
        parameters=[
            OpenApiParameter(
                name='search',
                type=OpenApiTypes.STR,
                required=False,
                description='Поик по назвнию или описанию'
            ),
            OpenApiParameter(
                name='ordering',
                type=OpenApiTypes.STR,
                required=False,
                description='Сортировка'
            ),
            OpenApiParameter(
                name='page',
                type=OpenApiTypes.INT,
                required=False,
                description='Страница'
            ),
        ]

    ),
    retrieve=extend_schema(
        tags=['Посты 📃'],
        summary='Получить пост'
    ),
    create=extend_schema(
        tags=['Посты 📃'],
        summary='Создать пост',
        responses={
            201: PostSerializer,
            400: OpenApiResponse(description='Ошибка валидации'),
            401: OpenApiResponse(description='Требует JWT')
        }
    ),
    partial_update=extend_schema(
        tags=['Посты 📃'],
        summary='Частично изменить пост'
    ),
    destroy=extend_schema(
        tags=['Посты 📃'],
        summary='Удалить пост',
        responses={
            204: OpenApiResponse(description='Пост удален')
        }

    ),
    update=extend_schema(
        tags=['Посты 📃'],
        summary='Обновить пост'

    )
)
class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.filter(is_published=True).order_by('-created_at')
    serializer_class = PostSerializer

    permission_classes = [IsAuthorOrStaffReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]



    @extend_schema(
        tags=['Посты 📃'],
        summary='Возвращает определенный собственный пост'
    )
    @action(detail=True, methods=['get'], url_path='my', permission_classes=[IsAuthenticated])
    def my(self, request, pk=None):
        qs = self.get_queryset().get(pk=pk)
        serializer = self.get_serializer(qs)
        return Response(serializer.data)



class CaregoryAPIView(APIView):
    @extend_schema(
        tags=['Категории 📚'],
        summary='Получить список категорий',
        responses={
            200: CategorySerializer,
        }

    )
    def get(self, request):
        data = Category.objects.all()
        serializer = CategorySerializer(data, many=True)
        return Response(serializer.data)

    @extend_schema(
        tags=['Категории 📚'],
        summary='Создать категорию',
        responses={
            201: CategorySerializer,
            403: OpenApiResponse(description='Нет прав')
        }
    )
    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = serializer.save()
        serializer_response = CategorySerializer(category,)
        return Response(serializer_response.data, status=status.HTTP_201_CREATED)



class AuthorAPIView(APIView):
    @extend_schema(
        tags=['Авторы 👥'],
        summary='Получить список авторов',
        responses={
            200: AuthorSerializer(many=True)
        }
    )
    def get(self, request):
        data = UserProfile.objects.all()
        serializer = AuthorSerializer(data, many=True)
        return Response(serializer.data)


class MeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        tags=['Профиль 🤖'],
        summary='Получить профиль',
        responses={
            200: AuthorSerializer,
            401: OpenApiResponse(description='Не авторизован')
        }
    )
    def get(self, request):
        profile = UserProfile.objects.get(user=request.user)
        serialiser = AuthorSerializer(profile)
        return Response({
            'id': request.user.id,
            'username': request.user.username,
            'email': request.user.email,
            'profile': serialiser.data
        })


class EmployeesViewSet(viewsets.ViewSet):
    data = [
        {
            "id": 1,
            "name": "Anna Müller",
            "age": 28,
            "position": "Frontend Developer",
            "department": "IT",
            "salary": 55000,
            "isActive": True,
            "skills": ["JavaScript", "React", "HTML", "CSS"]
        },
        {
            "id": 2,
            "name": "Max Weber",
            "age": 35,
            "position": "Project Manager",
            "department": "Management",
            "salary": 72000,
            "isActive": True,
            "skills": ["Agile", "Scrum", "Jira"]
        },
        {
            "id": 3,
            "name": "Sofia Schmidt",
            "age": 24,
            "position": "UI/UX Designer",
            "department": "Design",
            "salary": 48000,
            "isActive": False,
            "skills": ["Figma", "Photoshop", "UI Design"]
        }
    ]
    def list(self, request):
        """GET simple/"""
        return Response(self.data)

    def retrieve(self, request, pk=None):
        for i in self.data:
            if i.get('id') == pk:
                return Response(i)
        return Response(data={'message': "Not found"},status=status.HTTP_404_NOT_FOUND)

    def create(self, request):
        employee_id = len(self.data) + 1
        serializer = EmployeesCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        employee = {
            "id": employee_id,
            **serializer.validated_data
        }
        self.data.append(employee)
        response_serializer = EmployeesSerializer(employee)
        return Response(response_serializer.data, status=status.HTTP_200_OK)


class ManagerViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer

    permission_classes = [IsManager]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
