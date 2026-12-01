from functools import wraps

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProfileForm, RegistrationForm, RoomForm, ScheduleForm
from .models import ClassSchedule, Profile, Room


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

# --- NEW SCHEDULE VIEWS ---

@login_required
def schedule_list(request):
    q = request.GET.get("q", "").strip()
    schedules = ClassSchedule.objects.select_related("room", "instructor")
    if q:
        schedules = schedules.filter(
            Q(room__name__icontains=q)
            | Q(course_code__icontains=q)
            | Q(subject__icontains=q)
        )
    context = {
        "schedules": schedules,
        "q": q,
        "is_instructor": get_role(request.user) == Profile.INSTRUCTOR,
    }
    return render(request, "rooms/schedule_list.html", context)


@role_required(Profile.INSTRUCTOR)
def schedule_create(request):
    form = ScheduleForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if form.is_valid():
            schedule = form.save(commit=False)
            schedule.instructor = request.user
            schedule.save()
            messages.success(request, "Schedule added.")
            return redirect("schedule_list")
        messages.error(request, "Please fix the errors below.")
    return render(request, "rooms/schedule_form.html", {"form": form, "title": "Add schedule"})


@role_required(Profile.INSTRUCTOR)
def schedule_edit(request, pk):
    schedule = get_object_or_404(ClassSchedule, pk=pk, instructor=request.user)
    form = ScheduleForm(request.POST if request.method == "POST" else None, instance=schedule)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Schedule updated.")
            return redirect("schedule_list")
        messages.error(request, "Please fix the errors below.")
    return render(request, "rooms/schedule_form.html", {"form": form, "title": "Edit schedule"})


@role_required(Profile.INSTRUCTOR)
def schedule_delete(request, pk):
    schedule = get_object_or_404(ClassSchedule, pk=pk, instructor=request.user)
    if request.method == "POST":
        schedule.delete()
        messages.success(request, "Schedule deleted.")
        return redirect("schedule_list")
    return render(request, "rooms/schedule_confirm_delete.html", {"schedule": schedule})


@login_required
def room_list(request):
    context = {
        "rooms": Room.objects.all(),
        "is_instructor": get_role(request.user) == Profile.INSTRUCTOR,
    }
    return render(request, "rooms/room_list.html", context)


@role_required(Profile.INSTRUCTOR)
def room_create(request):
    form = RoomForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Room added.")
            return redirect("room_list")
        messages.error(request, "Please fix the errors below.")
    return render(request, "rooms/room_form.html", {"form": form, "title": "Add room"})


@role_required(Profile.INSTRUCTOR)
def room_edit(request, pk):
    room = get_object_or_404(Room, pk=pk)
    form = RoomForm(request.POST if request.method == "POST" else None, instance=room)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Room updated.")
            return redirect("room_list")
        messages.error(request, "Please fix the errors below.")
    return render(request, "rooms/room_form.html", {"form": form, "title": "Edit room"})


@role_required(Profile.INSTRUCTOR)
def room_delete(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == "POST":
        try:
            room.delete()
            messages.success(request, "Room deleted.")
        except ProtectedError:
            messages.error(request, "This room has schedules and cannot be deleted.")
        return redirect("room_list")
    return render(request, "rooms/room_confirm_delete.html", {"room": room})




