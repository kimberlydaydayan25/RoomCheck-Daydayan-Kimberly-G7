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
]















# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.dashboard, name="dashboard"),
#     path("register/", views.register, name="register"),
#     path("student/", views.student_dashboard, name="student_dashboard"),
#     path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
#     path("profile/", views.profile, name="profile"),
# ]






# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.dashboard, name="dashboard"),
# ]