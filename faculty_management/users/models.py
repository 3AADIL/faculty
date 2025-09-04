from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    USER_ROLES = (
        ('teacher', 'Teacher'),
        ('parent', 'Parent/Guardian'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=10, choices=USER_ROLES)

    def __str__(self):
        return f"{self.username} ({self.role})"
