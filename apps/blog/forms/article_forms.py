from django import forms
from apps.blog.models import Post


# class ArticleForm(forms.Form):
#     title = forms.CharField(
#         label='Загаловок',
#         max_length=200,
#         required=True,
#         widget=forms.TextInput(attrs={
#             'placholder': 'Загаловок поста'
#         })
#     )
#     CATEGORY_CHOICES = [('ai', 'AI'), ('python', 'Python')]
#     category = forms.ChoiceField(choices=CATEGORY_CHOICES, widget=forms.RadioSelect)
#     content = forms.CharField(
#         label='Контент',
#         required=True,
#         widget=forms.Textarea()
#     )
#


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = (
            'title',
            'category',
            'content',
            'tags',
            'image',
            'is_published'
        )
        labels = {
            'title': "Загаловок",
            'category': "Категория",
            'content': "Текст поста",
            'tags': 'Теги',
            'image': "Обложка",
            'is_published': 'Опубликовать'
        }

        help_texts = {
            'tags': 'Можно выборать несколько тегов',
            'is_published': "Если выключено, пост сохранится как черновик"
        }

    def clean(self):
        cleaned_data = super().clean()
        title = cleaned_data['title'].strip()

        if title in ['spam', 'спам']:
            raise forms.ValidationError(f'Нельзя создать пост с таким названием {title}')

        return cleaned_data

