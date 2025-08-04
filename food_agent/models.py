from django.db import models
from django.contrib.auth.models import (AbstractBaseUser, BaseUserManager)



class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True



class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Users must have an email address')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

class CustomUser(AbstractBaseUser):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def has_perm(self, perm, obj=None):
        return self.is_superuser
    
    def has_module_perms(self, app_label):
        return self.is_superuser

    objects = CustomUserManager()

    def __str__(self):
        return self.email


class FoodItem(TimestampedModel):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    ingredients = models.TextField(blank=True, null=True)
    is_vegan = models.BooleanField(default=False)

    def __str__(self):
        return self.name
    
class SimulatedUser(TimestampedModel):
    username = models.CharField(max_length=150, unique=True)
    food_items = models.ManyToManyField(FoodItem, related_name='simulated_users', blank=True)
    is_vegan = models.BooleanField(default=False)
    def __str__(self):
        return self.username

class SimulatedConversation(TimestampedModel):
    """Model to represent a conversation between a user and the food agent."""
    
    simulated_user = models.ForeignKey(SimulatedUser, on_delete=models.CASCADE, related_name='conversations')
    conversation = models.JSONField()
    def __str__(self):
        return f"{self.simulated_user.username}"
    

