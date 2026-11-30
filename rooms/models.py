from django.conf import settings
from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    STUDENT = "student"
    INSTRUCTOR = "instructor"
    ROLE_CHOICES = [
        (STUDENT, "Student"),
        (INSTRUCTOR, "Instructor"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=STUDENT)
    contact_number = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"


class Room(models.Model):
    name = models.CharField(max_length=50, unique=True)
    building = models.CharField(max_length=100, blank=True)
    capacity = models.PositiveIntegerField(default=30)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class ClassSchedule(models.Model):
    DAY_CHOICES = [
        (0, "Monday"), (1, "Tuesday"), (2, "Wednesday"),
        (3, "Thursday"), (4, "Friday"), (5, "Saturday"),
    ]

    room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name="schedules")
    instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="schedules")
    course_code = models.CharField(max_length=20)
    subject = models.CharField(max_length=100)
    day = models.IntegerField(choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        ordering = ["day", "start_time"]

    def __str__(self):
        return f"{self.course_code} - {self.room} ({self.get_day_display()})"

















# from django.conf import settings
# from django.contrib.auth.models import User
# from django.db import models


# class Profile(models.Model):
#     STUDENT = "student"
#     INSTRUCTOR = "instructor"
#     ROLE_CHOICES = [
#         (STUDENT, "Student"),
#         (INSTRUCTOR, "Instructor"),
#     ]

#     user = models.OneToOneField(
#         settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
#     )
#     role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=STUDENT)
#     contact_number = models.CharField(max_length=20, blank=True)

#     def __str__(self):
#         return f"{self.user.username} ({self.get_role_display()})"


# class Room(models.Model):
#     name = models.CharField(max_length=50, unique=True)
#     building = models.CharField(max_length=100, blank=True)
#     capacity = models.PositiveIntegerField(default=30)

#     class Meta:
#         ordering = ["name"]

#     def __str__(self):
#         return self.name


# class ClassSchedule(models.Model):
#     DAY_CHOICES = [
#         (0, "Monday"), (1, "Tuesday"), (2, "Wednesday"),
#         (3, "Thursday"), (4, "Friday"), (5, "Saturday"),
#     ]

#     room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name="schedules")
#     instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="schedules")
#     course_code = models.CharField(max_length=20)
#     subject = models.CharField(max_length=100)
#     day = models.IntegerField(choices=DAY_CHOICES)
#     start_time = models.TimeField()
#     end_time = models.TimeField()

#     class Meta:
#         ordering = ["day", "start_time"]

#     def __str__(self):
#         return f"{self.course_code} - {self.room} ({self.get_day_display()})"































# from django.conf import settings
# from django.db import models
# from django.contrib.auth.models import User
# from django.utils import timezone

# class Profile(models.Model):
#     STUDENT = "student"
#     INSTRUCTOR = "instructor"
#     ROLE_CHOICES = [
#         (STUDENT, "Student"),
#         (INSTRUCTOR, "Instructor"),
#     ]

#     user = models.OneToOneField(
#         settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
#     )
#     role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=STUDENT)
#     contact_number = models.CharField(max_length=20, blank=True)

#     def __str__(self):
#         return f"{self.user.username} ({self.get_role_display()})"

    
#     class Room(models.Model):
#     name = models.CharField(max_length=50, unique=True)
#     building = models.CharField(max_length=100, blank=True)
#     capacity = models.PositiveIntegerField(default=30)

#     class Meta:
#         ordering = ["name"]

#     def __str__(self):
#         return self.name


# class ClassSchedule(models.Model):
#     DAY_CHOICES = [
#         (0, "Monday"), (1, "Tuesday"), (2, "Wednesday"),
#         (3, "Thursday"), (4, "Friday"), (5, "Saturday"),
#     ]

#     room = models.ForeignKey(Room, on_delete=models.PROTECT, related_name="schedules")
#     instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="schedules")
#     course_code = models.CharField(max_length=20)
#     subject = models.CharField(max_length=100)
#     day = models.IntegerField(choices=DAY_CHOICES)
#     start_time = models.TimeField()
#     end_time = models.TimeField()

#     class Meta:
#         ordering = ["day", "start_time"]

#     def __str__(self):
#         return f"{self.course_code} - {self.room} ({self.get_day_display()})"





# from django.db import models

# # Create your models here.
