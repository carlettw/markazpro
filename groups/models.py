from django.db import models
from centers.models import Center
from teachers.models import Teacher

class Group(models.Model):

    name = models.CharField(max_length=255)

    center = models.ForeignKey(Center, on_delete=models.CASCADE)

    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name