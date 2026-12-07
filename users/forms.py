
import random
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser


class CustomRegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = (
            'username',
            'password1',
            'password2',
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'photo',
            'bio',
            'gender',
        )


class CustomLoginForm(AuthenticationForm):
    captcha = forms.IntegerField(label='Решите пример')

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        super().__init__(request, *args, **kwargs)

        if request and request.method == 'GET':
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            request.session['captcha_answer'] = a + b
            self.fields['captcha'].label = f'Сколько будет {a} + {b}?'

    def clean_captcha(self):
        answer = self.cleaned_data['captcha']
        correct_answer = self.request.session.get('captcha_answer')

        if correct_answer is None or answer != correct_answer:
            raise forms.ValidationError('Неправильный ответ CAPTCHA')

        return answer
