from django.shortcuts import render, redirect
from .forms import signupForm, UserForm, ProfileForm
from django.contrib.auth.decorators import login_required




# where the sign up form is
from django.contrib.auth.forms import UserCreationForm

# Create your views here.


def homeView(request):
    user_name = "Abolaji Lovely"
    courses = ["cyber security", "web dev", "Data science"]
    profile = {
        "name": "John Alabi",
        "course": "cyber security",
        "gender": "Male",
        "active": True

    }
    return render(
        request,
        template_name="accounts/index.html",
        context={
            "userName": user_name, 
            "courses": courses,
            "profile": profile                       
        }
                     
    )

def aboutSection(request):
    return render(request, template_name="accounts/about.html")


def signupView(request):
    if request.method == "POST":
        form = signupForm(request.POST)
        if form.is_valid():
            form.save()

        return redirect("login")
        


    else:
        form = signupForm()
        return render(
            request,
            template_name="registration/signup.html",
            context={
                "form": form
            }
        )

@login_required
def profileView(request):
    if request.method == "POST":
        user_form = UserForm(request.POST, instance=request.user)
        profile_form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()

        return redirect("profile")


    else:
        user_form = UserForm(instance=request.user)
        profile_form = ProfileForm(instance=request.user.profile)
    
        return render(
        request,
        template_name="accounts/profile.html",
        context={
                "user_form": user_form,
                "profile_form": profile_form
    
            }
    
        )
    


    
   
    