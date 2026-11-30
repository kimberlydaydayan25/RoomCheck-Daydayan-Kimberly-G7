from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("register/", views.register, name="register"),
    path("student/", views.student_dashboard, name="student_dashboard"),
    path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
    path("profile/", views.profile, name="profile"),
]






# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.dashboard, name="dashboard"),
# ]