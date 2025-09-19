from django.db import models
from django.contrib.auth.models import AbstractBaseUser
# Create your models here.
from django.db import models

class CustomUser(AbstractBaseUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('user', 'User'),
    ]

    
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  # Store hashed passwords
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')

    USERNAME_FIELD = 'email'           # login field
    REQUIRED_FIELDS = ['username']  

    def __str__(self):
        return f"{self.name} ({self.role})"

