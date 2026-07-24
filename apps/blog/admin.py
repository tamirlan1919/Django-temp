from django.contrib import admin
from apps.blog.models import Post, UserProfile, Tag, Category
from unfold.admin import ModelAdmin

# Register your models here.


@admin.register(Post)
class PostAdmin(ModelAdmin):
    list_display = ['id','title', 'category', 'author', 'created_at']
    list_display_links = ['id']
    list_editable = ['title','category', 'author']
    list_filter = ['created_at', 'author', 'is_published']
    search_fields = ['title', 'slug']
    list_per_page = 10
    ordering = ['id', 'created_at']
    date_hierarchy = 'created_at'
    filter_horizontal = ['tags']
    actions = ['make_published', 'make_unpublished']

    @admin.action(description='Опубликовать выбранные посты', permissions=['change'])
    def make_published(self, request, queryset):
        updated = queryset.update(is_published=True)
        self.message_user(request, f'Опубликовано {updated} постов')


    @admin.action(description='Убрать в неопубликованные выбранные посты', permissions=['change'])
    def make_unpublished(self, request, queryset):
        updated = queryset.update(is_published=False)
        self.message_user(request, f'Убрали из опубликованных {updated} постов')


@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ['id', 'name', 'slug']
    search_fields = ['name', 'slug']


@admin.register(UserProfile)
class UserProfileAdmin(ModelAdmin):
    list_display = ['id', 'user', 'telegram', 'github_url']
    search_fields = ['user__username']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug']