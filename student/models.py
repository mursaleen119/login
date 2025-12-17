from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.shortcuts import redirect, render
from rest_framework.authtoken.models import Token   

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    # Add additional fields for the Student model if needed
    # e.g., grade = models.CharField(max_length=10)

    def __str__(self):
        return f"Student: {self.user.first_name} {self.user.last_name}"
    
# Create your models here.
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_auth_token(sender, instance=None, created=False, **kwargs):
    if created:
        Token.objects.create(user=instance)
        
# Create your models here.        
class article(models.Model):
    title=models.CharField(max_length=100)
    content =models.TextField()
    published_date=models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.title