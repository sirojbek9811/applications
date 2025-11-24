from django.db import models

from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):

    ROLE_ADMIN = 'admin'
    ROLE_USER = 'user'
    ROLE_PERFORMER = 'performer'
    ROLE_BOSS = 'boss'

    ROLE_CHOICES = (
        (ROLE_ADMIN, 'Admin'),
        (ROLE_USER, 'User'),
        (ROLE_PERFORMER, 'Performer'),
        (ROLE_BOSS, 'Boss'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
    )
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True,
    )
    REQUIRED_FIELDS = ["email", "role"," first_name", "last_name"]
    

    class Meta:
        verbose_name = 'Custom User'
        verbose_name_plural = 'Custom Users'

    def __str__(self):
        return self.username
    


