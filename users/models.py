from django.db import models
from .manager import UserManger
from django.contrib.auth.models import AbstractBaseUser



class UserRole(models.TextChoices):

    CUSTOMER = 'customer', 'Customer'
    ADMIN = 'admin', 'Admin'
    AGENT = 'agent', 'Agent'




class User(AbstractBaseUser):

    phone = models.PositiveBigIntegerField(max_length=11, unique=True)
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=255, unique=True)
    password = models.CharField()
    objects = UserManger()
    Role = models.CharField(max_length=10, choices=UserRole.choices, default=UserRole.CUSTOMER)
    first_name = models.CharField(max_length=20, blank=True, null=True)
    last_name = models.CharField(max_length=20, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['username', 'password']
    
    
    def __str__(self):
        return self.username


