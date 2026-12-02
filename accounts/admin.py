from django.contrib import admin
from .models import Role, UserProfile

# Register your models here.
admin.site.register([Role, UserProfile])
