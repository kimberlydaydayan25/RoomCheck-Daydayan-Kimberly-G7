from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import RoomForm, ScheduleForm
from .models import ClassSchedule, Profile, Room


class RoomFormTests(TestCase):
    def test_accepts_valid_room(self):
        form = RoomForm(
            data={"name": "Room 101", "building": "Main", "capacity": 30}
        )

        self.assertTrue(form.is_valid(), form.errors)

    def test_rejects_capacity_above_500(self):
        form = RoomForm(
            data={"name": "Room 102", "building": "Main", "capacity": 501}
        )

        self.assertFalse(form.is_valid())
        self.assertIn("capacity", form.errors)


class ScheduleFormTests(TestCase):
    def setUp(self):
        self.room = Room.objects.create(name="Room 201", capacity=30)
        self.instructor = User.objects.create_user(
            username="16-0000-001",
            password="TestPassword123!",
        )

    def schedule_data(self, **overrides):
        data = {
            "room": self.room.pk,
            "course_code": "IT 301",
            "subject": "Networking",
            "day": 0,
            "start_time": "09:00",
            "end_time": "10:00",
        }
        data.update(overrides)
        return data

    def test_accepts_valid_schedule(self):
        form = ScheduleForm(data=self.schedule_data())

        self.assertTrue(form.is_valid(), form.errors)

    def test_rejects_end_time_before_start_time(self):
        form = ScheduleForm(
            data=self.schedule_data(start_time="10:00", end_time="09:00")
        )

        self.assertFalse(form.is_valid())

    def test_rejects_overlapping_schedule_in_same_room(self):
        ClassSchedule.objects.create(
            room=self.room,
            instructor=self.instructor,
            course_code="IT 201",
            subject="Programming",
            day=0,
            start_time="09:00",
            end_time="10:00",
        )
        form = ScheduleForm(
            data=self.schedule_data(start_time="09:30", end_time="10:30")
        )

        self.assertFalse(form.is_valid())


class ScheduleAccessTests(TestCase):
    def setUp(self):
        self.instructor = User.objects.create_user(
            username="16-0000-001",
            password="TestPassword123!",
        )
        Profile.objects.create(user=self.instructor, role=Profile.INSTRUCTOR)

        self.student = User.objects.create_user(
            username="16-0837-450",
            password="TestPassword123!",
        )
        Profile.objects.create(user=self.student, role=Profile.STUDENT)

        self.other_instructor = User.objects.create_user(
            username="16-0000-002",
            password="TestPassword123!",
        )
        Profile.objects.create(
            user=self.other_instructor,
            role=Profile.INSTRUCTOR,
        )

        self.room = Room.objects.create(name="Room 301", capacity=30)
        self.schedule = ClassSchedule.objects.create(
            room=self.room,
            instructor=self.other_instructor,
            course_code="IT 401",
            subject="Databases",
            day=1,
            start_time="13:00",
            end_time="14:00",
        )

    def test_schedule_list_requires_login(self):
        response = self.client.get(reverse("schedule_list"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_student_cannot_open_schedule_creation_page(self):
        self.client.login(
            username=self.student.username,
            password="TestPassword123!",
        )

        response = self.client.get(reverse("schedule_create"))

        self.assertEqual(response.status_code, 302)

    def test_instructor_cannot_edit_another_instructors_schedule(self):
        self.client.login(
            username=self.instructor.username,
            password="TestPassword123!",
        )

        response = self.client.get(
            reverse("schedule_edit", args=[self.schedule.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_new_schedule_is_assigned_to_logged_in_instructor(self):
        self.client.login(
            username=self.instructor.username,
            password="TestPassword123!",
        )

        response = self.client.post(
            reverse("schedule_create"),
            {
                "room": self.room.pk,
                "course_code": "IT 501",
                "subject": "Software Engineering",
                "day": 2,
                "start_time": "09:00",
                "end_time": "10:00",
            },
        )

        self.assertEqual(response.status_code, 302)
        created = ClassSchedule.objects.get(course_code="IT 501")
        self.assertEqual(created.instructor, self.instructor)

    def test_delete_confirmation_does_not_delete_schedule(self):
        self.client.login(
            username=self.other_instructor.username,
            password="TestPassword123!",
        )

        response = self.client.get(
            reverse("schedule_delete", args=[self.schedule.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            ClassSchedule.objects.filter(pk=self.schedule.pk).exists()
        )

    def test_post_deletes_schedule(self):
        self.client.login(
            username=self.other_instructor.username,
            password="TestPassword123!",
        )

        response = self.client.post(
            reverse("schedule_delete", args=[self.schedule.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            ClassSchedule.objects.filter(pk=self.schedule.pk).exists()
        )














# from django.test import TestCase

# # Create your tests here.
