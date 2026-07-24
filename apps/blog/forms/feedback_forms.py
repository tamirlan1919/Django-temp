from django import forms


class FeebackForm(forms.Form):
    name = forms.CharField(
        label='Имя',
        required=True,
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': "Ваше имя",
            'class': 'form-control'
        })
    )

    email = forms.EmailField(
        label='Email',
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': "your_email@example.com",
            'class': 'form-control'
        })
    )
    COLOR_CHOICES = [('R', 'Red'), ('G', 'Green'), ('B', 'Blue')]
    color = forms.ChoiceField(choices=COLOR_CHOICES, widget=forms.RadioSelect)

    message = forms.CharField(
        label='Сообщение',
        min_length=10,
        widget=forms.Textarea(attrs={
            'placeholder': "Опишите, что хотите предложить",
            'rows': 6,
            'class': 'form-control'
        })
    )

    def clean_name(self):
        name = self.cleaned_data['name']
        if name.lower() == 'tima':
            raise forms.ValidationError('Нельзя использовать имя tima')
        return name


