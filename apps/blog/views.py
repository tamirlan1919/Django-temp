import logging
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework.views import View
from django.core.paginator import Paginator
import json
from .models import Post
from django.http import JsonResponse

# Create your views here.

logger = logging.getLogger(__name__)



def article_list(request):
    posts = Post.objects.all()
    published = Post.objects.filter(is_published=True).order_by('-created_at')

    # Paginator разбивает длинный queryset на "страницы" одинакового размера,
    # чтобы шаблон не рендерил разом все посты. Аргументы:
    #   1) object_list - что делим (queryset или любой список);
    #   2) per_page    - сколько объектов помещать на одну страницу.
    # Сам Paginator ничего не знает про текущую страницу - он только
    # умеет сообщить общее число страниц (num_pages) и отдать конкретную
    # страницу по номеру через .page(number) / .get_page(number).
    paginator = Paginator(published, 1)

    # Номер страницы приходит из query-параметра ?page=2 в URL.
    # Если параметра нет (первый заход на /articles/), page_number = None.
    page_number = request.GET.get('page') #localhost:8000

    # get_page(number) - "безопасная" обёртка над paginator.page(number):
    # - если number не число (например, кто-то подставил в URL мусор) -
    #   отдаёт первую страницу;
    # - если номер меньше 1 или больше num_pages (страницы не существует) -
    #   отдаёт ближайшую существующую (первую или последнюю).
    # Обычный paginator.page(number) в этих случаях бросил бы исключение
    # (PageNotAnInteger / EmptyPage), которое пришлось бы ловить руками.
    page_obj = paginator.get_page(page_number)

    context = {
        # page_obj ведёт себя как список постов текущей страницы (по нему
        # можно пройтись {% for %} в шаблоне), но дополнительно хранит:
        #   page_obj.has_next / has_previous   - есть ли соседние страницы
        #   page_obj.next_page_number / previous_page_number - их номера
        #   page_obj.number                    - номер текущей страницы
        #   page_obj.paginator                 - ссылка на сам Paginator
        #                                         (например, .num_pages)
        'articles': page_obj,
        'page_obj': page_obj,
        'published': len(published),
        'total': len(posts)
    }
    return render(request, 'article_list.html', context=context)


def article_detail(request, pk):

    article = get_object_or_404(Post, pk=pk)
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
        if request.user.is_authenticated:
            return redirect('blog:article_list')
        return render(request, self.template_name)

    def post(self, request):
        login = request.POST.get('login')
        password = request.POST.get('password')
        if login == 'admin' and password == 'admin':
            return redirect('blog:article_list')
        from django.contrib import messages
        messages.error(request, 'Неверный логин или пароль')
        return render(request, self.template_name)



def post_list(request):
    posts_qs = Post.objects.filter(is_published=True).order_by('-created_at')
    total_published = posts_qs.count() #SELECT COUNT(*) from blog_post
    if not posts_qs.exists():
        return {'message': 'Постов нет'}
    return {'posts': posts_qs, 'total': total_published}
