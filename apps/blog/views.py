import logging

from django.db.models import F
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.core.paginator import Paginator
from .models import Post, Category, Tag, UserProfile
from apps.blog.forms.feedback_forms import FeebackForm
from apps.blog.forms.article_forms import PostForm
from django.contrib import messages
from apps.blog.forms.auth_form import RegisterForm
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from apps.blog.forms.profile_form import UserProfileForm

# Create your views here.

logger = logging.getLogger(__name__)






def article_detail(request, pk):
    article = get_object_or_404(Post, pk=pk)
    if request.user.is_authenticated:
        article.views_count = F('views_count') + 1
        article.save()
    return render(request, 'article_detail.html', {'article': article})



class LoggedView(View):
    def dispatch(self, request, *args, **kwargs):
        logger.info(f'{request.method} {request.path} by {request.user}')

        if not request.user.is_authenticated:
            return redirect('login')

        return super().dispatch(request, *args, **kwargs)


class LoginView(View):
    template_name = 'login.html'

    def get(self, request):
        form = AuthenticationForm()
        return render(request, self.template_name, {'form': form})
    def post(self, request):
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать {user.username}')
            return redirect('blog:article_list')
        else:
            messages.error(request, 'Неверный логин или пароль')
            return render(request, self.template_name, {'form': form})



class TestView(View):
    template_name = 'test.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        first_name = request.POST.get('first_name')
        second_name = request.POST.get('second_name')
        age = request.POST.get('age')
        print(first_name, second_name,age)
        from django.contrib import messages
        messages.success(request, 'Данные сохранены')
        return render(request, 'article_list.html')


def _render_post_list(request, posts_qs, extra_context=None):
    q = request.GET.get('q', '')
    if q:
        posts_qs = posts_qs.filter(title__icontains=q)

    paginator = Paginator(posts_qs, 6)
    page_obj = paginator.get_page(request.GET.get('page', 1))
    user = request.user.is_authenticated


    context = {
        'user': user,
        'page_obj': page_obj,
        'q': q,
        'categories': Category.objects.all(),
        'popular_tags': Tag.objects.all()[:10],
    }
    if extra_context:
        context.update(extra_context)
    return render(request, 'article_list.html', context)


def article_list(request):
    posts_qs = (Post.objects
                .select_related('category', 'author__user')
                .prefetch_related('tags')
                .filter(is_published=True)
                .order_by('-created_at')
                )



    return _render_post_list(request, posts_qs)


def about(request):
    return render(request, 'about.html', {
        'title': 'О нас',
        'team_members': ['Тамирлан', 'Алина', 'Данияр'],
    })


def posts_by_category(request, my_slug):
    category = get_object_or_404(Category, slug=my_slug)
    posts_qs = (Post.objects
                .select_related('category', 'author__user') #One to One, One To many
                .prefetch_related('tags') #Many to many
                .filter(is_published=True, category=category)
                .order_by('-created_at')
                )
    return _render_post_list(request, posts_qs, {'current_category': category})


def posts_by_tags(request, slug):
    tag = get_object_or_404(Tag, slug=slug)
    posts_qs = (Post.objects
                .select_related('category', 'author__user')
                .prefetch_related('tags')
                .filter(is_published=True, tags=tag)
                .order_by('-created_at')
                )
    return _render_post_list(request, posts_qs, {'current_tag': tag})


def feedback_raw(request):
    if request.method == 'POST':
        form = FeebackForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            return redirect('blog:article_list')

    else:
        form = FeebackForm()

    return render(request, 'feedback_raw.html', {
        'form': form
    })


@login_required(login_url='blog:login')
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            profile, _ = UserProfile.objects.get_or_create(user=request.user)
            post.author = profile
            post.save()
            form.save_m2m()

            messages.success(request, 'Пост создан')
            return redirect('blog:article_detail', pk=post.pk)



    else:
        form = PostForm()
    return render(request,'article_create.html', {'form': form})


@login_required(login_url='blog:login')
def update_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author.user != request.user:
        return redirect('blog:article_list')
    if request.method == 'POST':
        try:
            form = PostForm(request.POST, request.FILES, instance=post)
            if form.is_valid():
                post = form.save()
                messages.success(request, 'Пост обновлен')
                return redirect('blog:article_detail', pk=pk)
            else:
                messages.error(request, 'Запрос не выполнился')
                return redirect('blog:article_update', pk=pk)
        except Exception as e:
            pass
    elif request.method == 'GET':
        form = PostForm(instance=post)

    return render(request, 'article_create.html', {
        'form': form,
        'page_title': 'Редактировать пост',
        'button_text': "Сохранить"
    })


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Вы успешно прошли регистрацию')
            return redirect('blog:article_list')
        else:
            messages.error(request, 'Проверьте ошибки в форме регистрации')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


@login_required(login_url='blog:login')
def get_me(request):

    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль обновлен')
            return redirect('blog:me')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'profile.html', {
        'form': form,
        'profile': profile,
    })


@require_POST
@login_required(login_url='blog:login')
def logout_view(request):
    logout(request)
    messages.success(request, 'Вы вышли из аккаунта')
    return redirect('blog:article_list')
