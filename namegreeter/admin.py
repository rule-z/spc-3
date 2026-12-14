from django.contrib import admin

from .models import UserName

# Имя можно посмотреть в админке.
admin.site.register(UserName)
