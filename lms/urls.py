"""
URL configuration for lms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), na me='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from accounts.views import homeView, aboutSection,  signupView, profileView
from django.conf import settings
from django.conf.urls.static import static





urlpatterns = [
    path("admin/", admin.site.urls),
    path("", homeView, name="home"),
    path("about/", aboutSection, name="about"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("signup/", signupView, name="signup"),
    path("profile/", profileView, name="profile")
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# we use include to add django.contrib.auth.urls to the accounts/ route
