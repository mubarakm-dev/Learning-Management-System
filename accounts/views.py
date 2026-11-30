from django.shortcuts import render, redirect
from .forms import signupForm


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