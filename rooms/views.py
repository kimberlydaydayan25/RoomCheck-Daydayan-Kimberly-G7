from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import RegistrationForm


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegistrationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created. Welcome to RoomCheck!")
            return redirect("dashboard")
        messages.error(request, "Please fix the errors below.")
    return render(request, "registration/register.html", {"form": form})


@login_required
def dashboard(request):
    return render(request, "rooms/dashboard.html")




    


# from django.contrib.auth.decorators import login_required
# from django.shortcuts import render


# @login_required
# def dashboard(request):
#     return render(request, "rooms/dashboard.html")