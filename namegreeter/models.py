from django.db import models

# Максимальная длина имени из задания.
NAME_MAX_LENGTH = 100


class UserName(models.Model):
    """Поле имя для хранения введенного имени"""

    name = models.CharField(max_length=NAME_MAX_LENGTH)

    def __str__(self):
        """Имя в админке."""
        return self.name
