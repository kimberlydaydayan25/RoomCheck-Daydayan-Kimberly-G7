from functools import wraps

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ProfileForm, RegistrationForm
from .models import Profile


def get_role(user):
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile.role


def role_required(role):
    """Only let users with this role open the page."""
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapper(request, *args, **kwargs):
            if get_role(request.user) != role:
                messages.error(request, "You do not have access to that page.")
                return redirect("dashboard")
            return view(request, *args, **kwargs)
        return wrapper
    return decorator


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
    """Send each user to the dashboard for their role."""
    if get_role(request.user) == Profile.INSTRUCTOR:
        return redirect("instructor_dashboard")
    return redirect("student_dashboard")


@role_required(Profile.STUDENT)
def student_dashboard(request):
    return render(request, "rooms/student_dashboard.html")


@role_required(Profile.INSTRUCTOR)
def instructor_dashboard(request):
    return render(request, "rooms/instructor_dashboard.html")


@login_required
def profile(request):
    # Always the logged-in user's own profile: no id in the URL, so nobody can open another user's.
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST if request.method == "POST" else None, instance=profile_obj)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("profile")
        messages.error(request, "Please fix the errors below.")
    return render(request, "rooms/profile.html", {"form": form, "profile": profile_obj})


















# from django.contrib import messages
# from django.contrib.auth import login
# from django.contrib.auth.decorators import login_required
# from django.shortcuts import redirect, render

# from .forms import RegistrationForm


# def register(request):
#     if request.user.is_authenticated:
#         return redirect("dashboard")
#     form = RegistrationForm(request.POST if request.method == "POST" else None)
#     if request.method == "POST":
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             messages.success(request, "Account created. Welcome to RoomCheck!")
#             return redirect("dashboard")
#         messages.error(request, "Please fix the errors below.")
#     return render(request, "registration/register.html", {"form": form})


# @login_required
# def dashboard(request):
#     return render(request, "rooms/dashboard.html")




    


# from django.contrib.auth.decorators import login_required
# from django.shortcuts import render


# @login_required
# def dashboard(request):
#     return render(request, "rooms/dashboard.html")