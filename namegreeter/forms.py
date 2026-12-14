from django import forms
from .models import UserName


class NameForm(forms.ModelForm):
    """Форма для ввода имени."""

    class Meta:
        model = UserName
        fields = ['name']
        widgets = {
            # id и class нужны для стилей и перехода к полю при ошибке.
            'name': forms.TextInput(attrs={
                'id': 'name-input',
                'class': 'name-greeter_form-name-input',
                'placeholder': 'Введите ваше имя',
                'maxlength': '100',
                'autocomplete': 'on',
                'required': True,
            })
        }
