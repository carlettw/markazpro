from django.db import models
from users.models import User

class Student(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    parent_phone = models.CharField(max_length=20)

    def __str__(self):
        return self.user.username