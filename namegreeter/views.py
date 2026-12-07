from django.shortcuts import render, redirect
from .forms import NameForm
from .models import UserName

def index(request):
    latest_name = None
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            user_name_instance = form.save()
            return redirect('index')
    else:
        form = NameForm()

    if UserName.objects.exists():
        latest_name = UserName.objects.last().name

    return render(request, 'index.html', {'form': form, 'latest_name': latest_name})