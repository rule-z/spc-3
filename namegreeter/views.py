from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import NameForm
from .models import UserName


def index(request):
    """Главная страница: форма для имени и приветствие."""
    latest_name = None

    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            #user_name_instance = form.save()
            form.save()
            # Сообщение покажется на главной после перехода.
            messages.success(request, 'Имя сохранено')
            # После сохранения уходим на главную, чтобы обновление
            # страницы не отправило форму ещё раз.
            return redirect('index')
    else:
        form = NameForm()

    # Если имена уже есть, показываем последнее.
    if UserName.objects.exists():
        latest_name = UserName.objects.last().name

    # При первом открытии и при ошибке в форме просто показываем страницу:
    # форма остаётся с ошибками и введённым значением.
    return render(request, 'index.html', {'form': form, 'latest_name': latest_name})
