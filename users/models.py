import random
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
def generate_confirmation_code():
    while True:
        code = f'{random.randint(0, 999999):06d}'
        if not UserConfirmation.objects.filter(code=code).exists():
            return code

class UserConfirmation(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='confirmation')
    code = models.CharField(max_length=6, unique=True, default=generate_confirmation_code)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Confirmation for {self.user.username}'
