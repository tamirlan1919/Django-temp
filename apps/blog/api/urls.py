from django.urls import path
from rest_framework.routers import DefaultRouter
from apps.blog.api import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.routers import DefaultRouter
from django.urls import include

router = DefaultRouter()

router.register(r'posts', views.PostViewSet, basename='posts')

app_name = 'blog_api'

urlpatterns = [
    path('', include(router.urls)),
    path('categories/', views.CaregoryAPIView.as_view(), name='categories'),
    path('authors/', views.AuthorAPIView.as_view(), name='authors'),
    path('me/', views.MeAPIView.as_view(), name='me'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('employees/', views.EmployeesViewSet.as_view(
        {
            'get': 'list',
            'post': 'create'

        }
    ), name='employee-list'),

    path('employees/<int:pk>/', views.EmployeesViewSet.as_view(
        {
            'get': 'retrieve',

        }
    ), name='employee-detail')

]

