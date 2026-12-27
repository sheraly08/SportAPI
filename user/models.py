from django.contrib.auth.models import AbstractUser
from django.db import models
from user.managers import UserManager



class User(AbstractUser):
    email = models.EmailField(unique=True)
    username = None
    first_name = models.CharField(max_length=50)


    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name"]
