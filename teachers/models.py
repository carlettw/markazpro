from django.db import models
from users.models import User

class Teacher(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    specialty = models.CharField(max_length=255)

    def __str__(self):
        return self.user.full_name if hasattr(self.user, 'full_name') else self.user.username