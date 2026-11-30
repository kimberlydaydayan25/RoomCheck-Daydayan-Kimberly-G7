import re

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import ClassSchedule, Profile, Room


class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email")
        labels = {"username": "ID number"}
        help_texts = {"username": "Format: 16-0837-450"}

    def clean_username(self):
        id_number = self.cleaned_data["username"].strip()
        if not re.fullmatch(r"\d{2}-\d{4}-\d{3}", id_number):
            raise forms.ValidationError("Enter your ID number like 16-0837-450.")
        return id_number

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            Profile.objects.update_or_create(
                user=user, defaults={"role": self.cleaned_data["role"]}
            )
        return user


class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()

    class Meta:
        model = Profile
        fields = ("contact_number",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        user = self.instance.user
        self.fields["first_name"].initial = user.first_name
        self.fields["last_name"].initial = user.last_name
        self.fields["email"].initial = user.email
        self.order_fields(["first_name", "last_name", "email", "contact_number"])

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        taken = User.objects.filter(email__iexact=email).exclude(pk=self.instance.user_id)
        if taken.exists():
            raise forms.ValidationError("That email is used by another account.")
        return email

    def clean_contact_number(self):
        number = self.cleaned_data["contact_number"].strip()
        if number and not number.replace("+", "").replace("-", "").replace(" ", "").isdigit():
            raise forms.ValidationError("Enter a valid contact number (digits, +, - and spaces only).")
        return number

    def save(self, commit=True):
        profile = super().save(commit=commit)
        user = profile.user
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return profile


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ("name", "building", "capacity")

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        taken = Room.objects.filter(name__iexact=name).exclude(pk=self.instance.pk)
        if taken.exists():
            raise forms.ValidationError("A room with this name already exists.")
        return name

    def clean_capacity(self):
        capacity = self.cleaned_data["capacity"]
        if capacity < 1:
            raise forms.ValidationError("Capacity must be at least 1.")
        return capacity


class ScheduleForm(forms.ModelForm):
    class Meta:
        model = ClassSchedule
        fields = ("room", "course_code", "subject", "day", "start_time", "end_time")
        widgets = {
            "start_time": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "end_time": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
        }

    def clean_course_code(self):
        code = self.cleaned_data["course_code"].strip().upper()
        if not re.fullmatch(r"[A-Z]{2,4} ?\d{3}", code):
            raise forms.ValidationError("Use a course code like IT 301.")
        return code

    def clean(self):
        data = super().clean()
        start, end = data.get("start_time"), data.get("end_time")
        room, day = data.get("room"), data.get("day")
        
        if start and end and end <= start:
            raise forms.ValidationError("End time must be after start time.")
            
        if start and end and room is not None and day is not None:
            clash = ClassSchedule.objects.filter(
                room=room, day=day, start_time__lt=end, end_time__gt=start
            ).exclude(pk=self.instance.pk)
            if clash.exists():
                raise forms.ValidationError("That room is already booked at that time.")
                
        return data











# import re

# from django import forms
# from django.contrib.auth.forms import UserCreationForm
# from django.contrib.auth.models import User

# from .models import Profile


# class RegistrationForm(UserCreationForm):
#     first_name = forms.CharField(max_length=150)
#     last_name = forms.CharField(max_length=150)
#     email = forms.EmailField()
#     role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)

#     class Meta:
#         model = User
#         fields = ("username", "first_name", "last_name", "email")
#         labels = {"username": "ID number"}
#         help_texts = {"username": "Format: 16-0837-450"}

#     def clean_username(self):
#         id_number = self.cleaned_data["username"].strip()
#         if not re.fullmatch(r"\d{2}-\d{4}-\d{3}", id_number):
#             raise forms.ValidationError("Enter your ID number like 16-0837-450.")
#         return id_number

#     def clean_email(self):
#         email = self.cleaned_data["email"].strip().lower()
#         if User.objects.filter(email__iexact=email).exists():
#             raise forms.ValidationError("An account with this email already exists.")
#         return email

#     def save(self, commit=True):
#         user = super().save(commit=commit)
#         if commit:
#             Profile.objects.update_or_create(
#                 user=user, defaults={"role": self.cleaned_data["role"]}
#             )
#         return user


# class ProfileForm(forms.ModelForm):
#     first_name = forms.CharField(max_length=150)
#     last_name = forms.CharField(max_length=150)
#     email = forms.EmailField()

#     class Meta:
#         model = Profile
#         fields = ("contact_number",)

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         user = self.instance.user
#         self.fields["first_name"].initial = user.first_name
#         self.fields["last_name"].initial = user.last_name
#         self.fields["email"].initial = user.email
#         self.order_fields(["first_name", "last_name", "email", "contact_number"])

#     def clean_email(self):
#         email = self.cleaned_data["email"].strip().lower()
#         taken = User.objects.filter(email__iexact=email).exclude(pk=self.instance.user_id)
#         if taken.exists():
#             raise forms.ValidationError("That email is used by another account.")
#         return email

#     def clean_contact_number(self):
#         number = self.cleaned_data["contact_number"].strip()
#         if number and not number.replace("+", "").replace("-", "").replace(" ", "").isdigit():
#             raise forms.ValidationError("Enter a valid contact number (digits, +, - and spaces only).")
#         return number

#     def save(self, commit=True):
#         profile = super().save(commit=commit)
#         user = profile.user
#         user.first_name = self.cleaned_data["first_name"]
#         user.last_name = self.cleaned_data["last_name"]
#         user.email = self.cleaned_data["email"]
#         if commit:
#             user.save()
#         return profile

#     class RoomForm(forms.ModelForm):
#     class Meta:
#         model = Room
#         fields = ("name", "building", "capacity")

#     def clean_name(self):
#         name = self.cleaned_data["name"].strip()
#         taken = Room.objects.filter(name__iexact=name).exclude(pk=self.instance.pk)
#         if taken.exists():
#             raise forms.ValidationError("A room with this name already exists.")
#         return name

#     def clean_capacity(self):
#         capacity = self.cleaned_data["capacity"]
#         if capacity < 1:
#             raise forms.ValidationError("Capacity must be at least 1.")
#         return capacity