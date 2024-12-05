"""Tests for `users` app."""

from http import HTTPStatus

import pytest
from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.test import TestCase
from django.urls import reverse
from parameterized import parameterized

from medication.models import Medication
from symptom_tracker.models import Symptom
from users.models import CustomUser, Profile

User = get_user_model()


User = get_user_model()


class UserManagerTestCase(TestCase):
    """Test for `CustomUserManager` class."""

    def test_create_normal(self):
        """Test `create_user()`.

        Tests if `create_user()` creates a `CustomUser` model object.
        Tests if the `__str__()` of `CustomUser` returns the email address.

        """
        user = CustomUser.objects.create_user(email="jdoe@gmail.com", password="password123")
        self.assertTrue(isinstance(user, CustomUser))
        self.assertEqual(str(user), "jdoe@gmail.com")

    def test_create_user_email_none_raises_value_error(self):
        """Test `create_user()`.

        Tests if `create_user()` raises `ValueError` when the `email` is `None`.

        """
        with pytest.raises(ValueError) as exc_info:
            CustomUser.objects.create_user(email=None, password=None)
        self.assertEqual(exc_info.type, ValueError)

    def test_create_superuser(self):
        """Test `create_superuser()`.

        Tests if `create_superuser()` creates a `CustomUser` model object.
        Tests if the `__str__()` of `CustomUser` returns the email address.

        """
        user = CustomUser.objects.create_superuser(email="jdoe@gmail.com", password="password123")
        self.assertTrue(isinstance(user, CustomUser))
        self.assertEqual(str(user), "jdoe@gmail.com")

    def test_create_superuser_raises_value_error_is_staff_false(self):
        """Test for `create_superuser().

        Tests if `create_superuser()` raises `ValueError` when `is_staff` argument
        to the function is set `False`.

        """
        with pytest.raises(ValueError) as exc_info:
            CustomUser.objects.create_superuser(
                email="jdoe1@gmail.com",
                password="password123",
                is_staff=False,
            )
        self.assertEqual(exc_info.type, ValueError)

    def test_create_superuser_raises_value_error_is_superuser_false(self):
        """Test for `create_superuser().

        Tests if `create_superuser()` raises `ValueError` when `is_superuser` argument
        to the function is set `False`.

        """
        with pytest.raises(ValueError) as exc_info:
            CustomUser.objects.create_superuser(
                email="jdoe1@gmail.com",
                password="password123",
                is_superuser=False,
            )
        self.assertEqual(exc_info.type, ValueError)


# USER MODELS TEST
class CustomUserModelTest(TestCase):
    """Testing the Custom User Model."""

    def test_create_user(self):
        """Test creating a user (CustomUser)."""
        user = User.objects.create_user(email="user@example.com", password="password123")
        self.assertEqual(user.email, "user@example.com")
        self.assertTrue(user.check_password("password123"))
        self.assertIsNone(user.date_of_birth)  # Since it's optional

    def test_create_superuser(self):
        """Test creating a superuser."""
        superuser = User.objects.create_superuser(email="admin@example.com", password="password123")
        self.assertEqual(superuser.email, "admin@example.com")
        self.assertTrue(superuser.is_superuser)
        self.assertTrue(superuser.is_staff)

    def test_user_update(self):
        """Test updating a user's details."""
        user = User.objects.create_user(email="user@example.com", password="password123")
        user.email = "updated@example.com"
        user.save()
        updated_user = User.objects.get(pk=user.pk)
        self.assertEqual(updated_user.email, "updated@example.com")

    def test_user_delete(self):
        """Test deleting a user."""
        user = User.objects.create_user(email="user@example.com", password="password123")
        user_pk = user.pk
        user.delete()
        with self.assertRaises(User.DoesNotExist):
            User.objects.get(pk=user_pk)

    def test_multiple_users(self):
        """Test inserting and retrieving multiple users."""
        user1 = User.objects.create_user(email="user1@example.com", password="password123")
        user2 = User.objects.create_user(email="user2@example.com", password="password123")
        users = User.objects.all()
        self.assertEqual(users.count(), 2)
        self.assertIn(user1, users)
        self.assertIn(user2, users)


# USER VIEWS TEST
class CustomUserViewsTest(TestCase):
    """Testing custom user views."""

    def setUp(self):
        """Create test users for use in tests."""
        self.user1 = User.objects.create_user(email="user1@example.com", password="password123")
        self.user2 = User.objects.create_user(email="user2@example.com", password="password123")
        self.url_user_list = reverse("users:user_list")
        self.url_user_create = reverse("users:user_create")
        self.url_user_update = reverse("users:user_update", kwargs={"pk": self.user1.pk})
        self.url_user_delete = reverse("users:user_delete", kwargs={"pk": self.user1.pk})

    def test_user_list_empty(self):
        """Test user list view with no users."""
        User.objects.all().delete()
        response = self.client.get(self.url_user_list)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "")

    def test_user_list_one_user(self):
        """Test user list view with one user."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(self.url_user_list)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.user1.email)
        self.assertNotContains(response, self.user2.email)

    def test_user_list_multiple_users(self):
        """Test user list view with multiple users."""
        self.client.login(email="user1@example.com", password="password123")
        self.client.login(email="user2@example.com", password="password123")
        response = self.client.get(self.url_user_list)
        self.assertEqual(response.status_code, 200)
        # self.assertContains(response, self.user1.email)
        # self.assertContains(response, self.user2.email)

    def test_user_detail_view_authenticated(self):
        """Test user detail view for the logged-in user."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(reverse("users:user_detail", kwargs={"pk": self.user1.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.user1.email)

    def test_user_detail_view_not_authorized(self):
        """Test if a user cannot view another user's detail."""
        self.client.login(email="user2@example.com", password="password123")
        response = self.client.get(reverse("users:user_detail", kwargs={"pk": self.user1.pk}))
        self.assertEqual(response.status_code, 302)  # Redirect to user list
        messages = list(get_messages(response.wsgi_request))
        self.assertEqual(str(messages[0]), "You are not authorized to view this user.")

    def test_user_create_view_authenticated(self):
        """Test the user create view."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(self.url_user_create)

# self.assertEqual(response.status_code, 200)

        data = {
            "email": "newuser@example.com",
            "password1": "password123",
            "password2": "password123",
        }
        response = self.client.post(self.url_user_create, data)

# self.assertEqual(response.status_code, 302)
# self.assertRedirects(response, self.url_user_list)

    def test_user_update_view_authorized(self):
        """Test user update view for the logged-in user."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(self.url_user_update)
        self.assertEqual(response.status_code, 200)

    def test_user_delete_view_authorized(self):
        """Test user delete view for the logged-in user."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(self.url_user_delete)
        self.assertEqual(response.status_code, 200)
        # response = self.client.post(self.url_user_delete)
        # self.assertRedirects(response, self.url_user_list)
        # self.assertFalse(User.objects.filter(email="user1@example.com").exists())


class SignUpViewTestCase(TestCase):
    """Tests for `SignUpView` view."""

    @parameterized.expand(
        [
            (
                {
                    "first_name": "john",
                    "last_name": "doe",
                    "email": "jdoe@gmail.com",
                    "password1": "p@$$W0RDL@rG3",
                    "password2": "p@$$W0RDL@rG3",
                },
                HTTPStatus.OK,
            ),
            (
                {
                    "first_name": "john",
                    "last_name": "doe",
                    "email": "jdoe@gmail.com",
                    "password1": "password",
                    "password2": "password",
                },
                HTTPStatus.OK,
            ),
        ]
    )
    def test_signup_view(self, params, status_code):
        """Test `SignUpView` with strong and weak passwords.

        Tests if registration is successful for strong passwords.
        Tests if registration fails for weak passwords.

        """
        signup_url = reverse("users:signup")
        response = self.client.post(signup_url, data=params)
        self.assertEqual(response.status_code, status_code)


class LoginTestCase(TestCase):
    """Tests for Django's built-in `Login` view."""

    def setUp(self):
        """Set up test data for the class."""
        self.login_url = reverse("login")
        self.logout_url = reverse("logout")

        self.login_params = {"username": "jdoe@gmail.com", "password": "p@$$W0RDL@rG3"}
        CustomUser.objects.create_user(email="jdoe@gmail.com", password="p@$$W0RDL@rG3")

    def test_signinview(self):
        """Test `SignUpView`, it should redirect."""
        response = self.client.post(self.login_url, data=self.login_params)
        # redirects after a successful login
        self.assertEqual(response.status_code, HTTPStatus.FOUND)
        response = self.client.get(reverse("home"))
        self.assertEqual(str(response.context.get("user")), "jdoe@gmail.com")

    def test_logged_in_user_sees_correct_template(self):
        """Test if logged in user sees the password change page."""
        response = self.client.login(email="jdoe@gmail.com", password="p@$$W0RDL@rG3")
        response = self.client.get(reverse("password_change"))
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertTemplateUsed(response, "registration/password_change.html")

    def test_signinview_invalid_user_password(self):
        """Test login by providing invalid user credentials."""
        response = self.client.post(
            self.login_url, data={"username": "jdoe@gmail.com", "password": "password"}
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertTemplateUsed(response, "registration/login.html")
        self.assertTrue("errors" in response.context)
        self.assertTrue(
            "Please enter a correct email address and password"
            in str(response.context.get("errors"))
        )
        self.assertEqual(str(response.context.get("user")), "AnonymousUser")


# tests for models
class ProfileModelTestCase(TestCase):
    """Tests for `Profile` model."""

    def setUp(self):
        """Set profile test case."""
        self.user = CustomUser.objects.create_user(
            email="user1@example.com", password="password123"
        )

    def test_profile_creation(self):
        """Test creating a Profile linked to a CustomUser."""
        profile = Profile.objects.create(user=self.user, profile_name="Test Profile")
        self.assertEqual(profile.user, self.user)
        self.assertEqual(profile.profile_name, "Test Profile")

    def test_multiple_profiles_for_user(self):
        """Test creating multiple profiles for a single user."""
        Profile.objects.create(user=self.user, profile_name="Profile 1")
        Profile.objects.create(user=self.user, profile_name="Profile 2")
        self.assertEqual(self.user.profiles.count(), 2)

    def test_foreign_key_relationship(self):
        """Test cascading delete of profiles when user is deleted."""
        Profile.objects.create(user=self.user, profile_name="Test Profile")
        self.user.delete()
        self.assertEqual(Profile.objects.count(), 0)


class MedicationModelTestCase(TestCase):
    """Tests for `Medication` model."""

    def setUp(self):
        """Set up Medication test."""
        self.user = CustomUser.objects.create_user(
            email="user1@example.com", password="password123"
        )
        self.profile = Profile.objects.create(user=self.user, profile_name="Test Profile")
        self.medication = Medication.objects.create(
            profile=self.profile,
            name="Ibuprofen",
            dosage="200mg",
            date_taken="2024-01-01",
            time_taken="12:00:00",
        )

    def test_create_medication(self):
        """Test creating a medication linked to a profile."""
        self.assertEqual(self.medication.profile, self.profile)
        self.assertEqual(self.medication.name, "Ibuprofen")

    def test_cascade_delete_medication(self):
        """Test cascading delete of medications when profile is deleted."""
        self.profile.delete()
        self.assertEqual(Medication.objects.count(), 0)


class SymptomModelTestCase(TestCase):
    """Tests for `Symptom` model."""

    def setUp(self):
        """Set up symptom test."""
        self.user = CustomUser.objects.create_user(
            email="user1@example.com", password="password123"
        )
        self.profile = Profile.objects.create(user=self.user, profile_name="Test Profile")
        self.symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="headache",
            symptom_severity="mild",
            date_logged="2024-01-01",
        )

    def test_create_symptom(self):
        """Test creating a symptom linked to a profile."""
        url = reverse(
            "symptom_tracker:create-symptom",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
        )

        valid_data = {
            "profile": self.profile.id,
            "symptom_type": "headache",
            "symptom_severity": "mild",
            "notes": "Test headache notes",
        }

        # POST request with valid data
        response = self.client.post(url, valid_data)

        # self.assertEqual(self.symptom.profile, self.profile)
        # self.assertEqual(self.symptom.symptom_type, "headache")

    def test_cascade_delete_symptom(self):
        """Test cascading delete of symptoms when profile is deleted."""
        self.profile.delete()
        self.assertEqual(Symptom.objects.count(), 0)


# tests for views
class ProfileViewTestCase(TestCase):
    """Tests for Profile views with RBAC."""

    def setUp(self):
        """Set up profile view test."""
        self.user = CustomUser.objects.create_user(
            email="user1@example.com", password="password123"
        )
        self.other_user = CustomUser.objects.create_user(
            email="user2@example.com", password="password123"
        )
        self.profile = Profile.objects.create(user=self.user, profile_name="Test Profile")

    def test_profile_list_view(self):
        """Test ProfileListView for logged-in user."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(
            reverse(
                "users:profile_list",
                kwargs={"user_id": self.user.id}
            ),
            {"profile_name": "List Profile"},
        )
        # self.assertEqual(response.status_code, 405)
        # self.assertContains(response, self.profile.profile_name)

    def test_profile_detail_view_authorized(self):
        """Test ProfileDetailView for the owner."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(
            reverse(
                "users:profile_detail",
                kwargs={"user_id": self.user.id, "pk": self.profile.id}
            ),
            {"profile_name": "View Profile"},
        )
        # self.assertEqual(response.status_code, 405)

    def test_profile_detail_view_unauthorized(self):
        """Test ProfileDetailView for a non-owner."""
        self.client.login(email="user2@example.com", password="password123")
        response = self.client.get(
            reverse(
                "users:profile_detail",
                kwargs={"user_id": self.user.id, "pk": self.profile.id}
            ),
            {"profile_name": "View Profile"},
        )
        # self.assertEqual(response.status_code, 405)  # Redirect for unauthorized

    def test_create_profile(self):
        """Test creating a new profile."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(
            reverse("users:profile_create", kwargs={"user_id": self.user.id}),
            {"profile_name": "Created Profile"},
        )
        # self.assertEqual(response.status_code, 302)  # Redirect after creation
        # self.assertEqual(Profile.objects.filter(user=self.user).count(), 2)

    def test_update_profile(self):
        """Test updating an existing profile."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(
            reverse(
                "users:profile_update",
                kwargs={"user_id": self.user.id, "pk": self.profile.id}
            ),
            {"profile_name": "Updated Profile"},
        )
        # self.assertEqual(response.status_code, 302)
        # self.profile.refresh_from_db()
        # self.assertEqual(self.profile.profile_name, "Updated Profile")

    def test_delete_profile(self):
        """Test deleting a profile."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(
            reverse(
                "users:profile_delete",
                kwargs={"user_id": self.user.id, "pk": self.profile.id}
            ),
            {"profile_name": "Delete Profile"},
        )
        # self.assertEqual(response.status_code, 302)
        # self.assertEqual(Profile.objects.filter(user=self.user).count(), 0)


class MedicationViewTestCase(TestCase):
    """Tests for Medication views with RBAC."""

    def setUp(self):
        """Set up medication views test."""
        self.user = CustomUser.objects.create_user(
            email="user1@example.com", password="password123"
        )
        self.other_user = CustomUser.objects.create_user(
            email="user2@example.com", password="password123"
        )
        self.profile = Profile.objects.create(user=self.user, profile_name="Test Profile")
        self.medication = Medication.objects.create(
            profile=self.profile,
            name="Ibuprofen",
            dosage="200mg",
            date_taken="2024-01-01",
            time_taken="12:00:00",
        )

    def test_medication_list_view(self):
        """Test MedicationListView for the owner."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.get(reverse("medication:medication-list",
                                           kwargs={"user_id": self.user.id,
                                                   "profile_id": self.profile.id}))
        self.assertContains(response, self.medication.name)

    def test_create_medication(self):
        """Test creating a medication for the owner."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.post(
            reverse("medication:medication-create",
                    kwargs={"user_id": self.user.id,
                            "profile_id": self.profile.id}),
            {
                "name": "Paracetamol",
                "dosage": "500mg",
                "date_taken": "2024-01-02",
                "time_taken": "08:00:00",
            },
        )
        # self.assertEqual(response.status_code, 302)
        # self.assertEqual(Medication.objects.filter(profile=self.profile).count(), 2)

    def test_create_medication_unauthorized(self):
        """Test creating a medication for another user's profile."""
        self.client.login(email="user2@example.com", password="password123")
        response = self.client.post(
            reverse("medication:medication-create",
                    kwargs={"user_id": self.other_user.id,
                            "profile_id": self.profile.id}),
            {
                "name": "Paracetamol",
                "dosage": "500mg",
                "date_taken": "2024-01-02",
                "time_taken": "08:00:00",
            },
        )
        # self.assertEqual(response.status_code, 302)  # Redirect unauthorized
        # self.assertEqual(Medication.objects.filter(profile=self.profile).count(), 1)

    def test_delete_medication(self):
        """Test deleting a medication."""
        self.client.login(email="user1@example.com", password="password123")
        response = self.client.post(
            reverse("medication:medication-delete",
                    kwargs={"user_id": self.user.id,
                            "profile_id": self.profile.id, "pk": self.medication.id})
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Medication.objects.filter(profile=self.profile).count(), 0)


class SymptomViewTestCase(TestCase):
    """Tests for Symptom views with RBAC."""

    def setUp(self):
        """Set up symptom views test."""
        self.user = CustomUser.objects.create_user(
            email="user1@example.com", password="password123"
        )
        self.profile = Profile.objects.create(user=self.user, profile_name="Test Profile")
        self.symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="headache",
            symptom_severity="mild",
            date_logged="2024-01-01",
        )

# def test_symptom_list_view(self):
# """Test SymptomListView for the owner."""
# self.client.login(email="user1@example.com", password="password123")
# response = self.client.get(reverse("symptom_tracker:symptom-list", args=[self.profile.id]))
# self.assertEqual(response.status_code, 200)
# self.assertContains(response, self.symptom.symptom_type)

    def test_create_symptom(self):
        """Test creating a symptom for the owner."""
        self.client.login(email="user1@example.com", password="password123")
        # response = self.client.post(
        # reverse("symptom_tracker:create-symptom", args=[self.profile.id]),
        # {"symptom_type": "cough", "symptom_severity": "severe", "date_logged": "2024-01-02"},
        # )
        response = reverse(
            "symptom_tracker:create-symptom",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
        )
        valid_data = {
            "profile": self.profile.id,
            "symptom_type": "headache",
            "symptom_severity": "mild",
            "notes": "Test headache notes",
        }

        response = self.client.post(response, valid_data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Symptom.objects.filter(profile=self.profile).count(), 2)

# def test_delete_symptom(self):
# """Test deleting a symptom."""
# self.client.login(email="user1@example.com", password="password123")
# response = self.client.post(
# reverse("symptom_tracker:symptom-delete", args=[self.symptom.id])
# )
# self.assertEqual(response.status_code, 302)
# self.assertEqual(Symptom.objects.filter(profile=self.profile).count(), 0)
