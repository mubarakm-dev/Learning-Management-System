from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.

# cascade
# restrict
# setnull
# soft delete
# do nothing


class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
class UserProfile(models.Model):

    GENDER_CHOICES = [
        ("male", "Male"),
        ("female", "Female")
    ]
    user = models.OneToOneField(to=User, on_delete=models.CASCADE, 
            related_name="profile")
    # fk in django is one to many by default
    # 
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True, blank=True)
    phone = models.CharField(max_length=11, null=True, blank=True )
    address = models.TextField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    passport = models.ImageField(upload_to="pasports/",  null=True, blank=True)
    role = models.ForeignKey(to=Role, on_delete=models.RESTRICT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username

    @receiver(post_save, sender=User)
    def create_user_profile(sender, instance, created, **kwargs):
        if created:
            student = Role.objects.get(id=2)
            UserProfile.objects.create(user=instance, role=student)

    @receiver(post_save, sender=User)
    def save_user_profile(sender, instance, **kwargs):
        instance.profile.save()
    
        
    

    



# python manage.py makemigrations
#  python manage.py migrate