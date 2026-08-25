from rest_framework import serializers
from apps.blog.models import Category, Post, UserProfile, Tag


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id', 'name', 'slug')
        read_only_fields = ('id', 'slug')



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug')
        read_only_fields = ('id', 'slug')


    def validate_name(self, value):
        if 'спам' in value.lower():
            raise serializers.ValidationError('Нельзя в названии катеогории использовать "спам" ')
        return value



class AuthorSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    first_name = serializers.CharField(source='user.first_name', read_only=True)
    last_name = serializers.CharField(source='user.last_name', read_only=True)
    class Meta:
        model = UserProfile
        fields = (
            'id',
            'username',
            'first_name',
            'last_name',
            'bio',
            'avatar',
            'github_url',
            'telegram',

        )
        read_only_fields = ('id', 'user')


class PostSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        source='category',
        queryset=Category.objects.all(),
        write_only=True,
        allow_null=True,
        required=False
    )
    author = serializers.StringRelatedField()
    short_content = serializers.SerializerMethodField()
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = (
            'id',
            'title',
            'category',
            'category_id',
            'author',
            'slug',
            'tags',
            'content',
            'short_content',
            'is_published',
            'image',
            'views_count',
            'created_at',
            'updated_at',
        )
        read_only_fields = (
            'id',
            'slug',
            'views_count',
            'created_at',
            'updated_at',
            'author',
        )


    def get_short_content(self, obj):
        return obj.content[:100] + '...'

    def to_representation(self, instance):
        representation = super().to_representation(instance)

        representation['status_label'] = 'Опубликован' if instance.is_published else 'Черновик'

        if instance.views_count > 5:
            representation['popularity'] = 'popular'
        else:
            representation['popularity'] = 'normal'

        return representation







class DisplaySettingsSerializer(serializers.Serializer):
    theme = serializers.ChoiceField(choices=['light', 'dark'], default='light')
    items_per_page = serializers.IntegerField(min_value=5, max_value=50, default=10)
    show_avatars = serializers.BooleanField(default=True)
    last_updated = serializers.DateTimeField(read_only=True)


class EmployeesSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=120)
    age = serializers.IntegerField()
    position = serializers.CharField(min_length=3, max_length=50)
    department = serializers.CharField(min_length=3, max_length=50)
    salary = serializers.IntegerField()
    isActive = serializers.BooleanField(default=True)
    skills = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )


class EmployeesCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=120)
    age = serializers.IntegerField()
    position = serializers.CharField(min_length=3, max_length=50)
    department = serializers.CharField(min_length=3, max_length=50)
    salary = serializers.IntegerField()
    isActive = serializers.BooleanField(default=True)
    skills = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )
