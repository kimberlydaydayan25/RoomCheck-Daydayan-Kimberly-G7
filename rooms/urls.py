from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("register/", views.register, name="register"),
    path("student/", views.student_dashboard, name="student_dashboard"),
    path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
    path("profile/", views.profile, name="profile"),
    
    # Schedule URLs
    path("schedules/", views.schedule_list, name="schedule_list"),
    path("schedules/add/", views.schedule_create, name="schedule_create"),
    path("schedules/<int:pk>/edit/", views.schedule_edit, name="schedule_edit"),
    path("schedules/<int:pk>/delete/", views.schedule_delete, name="schedule_delete"),
    path("rooms/", views.room_list, name="room_list"),
    path("rooms/add/", views.room_create, name="room_create"),
    path("rooms/<int:pk>/edit/", views.room_edit, name="room_edit"),
    path("rooms/<int:pk>/delete/", views.room_delete, name="room_delete"),
]












