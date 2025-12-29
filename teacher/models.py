from django.db import models
from django.contrib.auth.models import User
from course.models import Course

class Teacher(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="teacher"
    )

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    qualification = models.CharField(max_length=100)
    experience = models.PositiveIntegerField()
    course = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,
        null=True
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
