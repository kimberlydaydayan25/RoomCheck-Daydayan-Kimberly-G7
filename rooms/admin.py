from django.contrib import admin
from .models import ClassSchedule, Profile, Room

admin.site.register(Profile)
admin.site.register(Room)
admin.site.register(ClassSchedule)

