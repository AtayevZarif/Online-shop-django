from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.core.handlers.wsgi import WSGIRequest

from accounts.forms import RegisterForm, LoginForm

# Create your views here.
def login_view(request: WSGIRequest) -> HttpResponse:
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            print("User is found")
            login(request, user)

            return redirect("index")
            
    data = {
        "form": form,
    }

    return render(request, "auth/login.html", data)

def register_view(request: WSGIRequest) -> HttpResponse:
    form = RegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)

        return redirect("index")

    data = {
        "form": form
    }

    return render(request, "auth/register.html", data)

def logout_view(request: WSGIRequest) -> HttpResponse:
    logout(request)
    return redirect("index")