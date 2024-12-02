from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from users.models import Profile

from .models import Symptom

User = get_user_model()


# Create your tests here.
class SymptomModelTest(TestCase):
    def setUp(self):
        # Create a test user and profile
        self.user = User.objects.create_user(
            email="testuser@example.com", password="securepassword123"
        )
        self.profile = Profile.objects.create(
            user=self.user, profile_name="Test Profile"
        )  # Fill in other Profile fields
        self.client = Client()
        self.client.login(email="testuser@example.com", password="securepassword123")

    def test_symptom_creation(self):
        # Create a symptom instance
        symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="abdominal_pain",
            symptom_severity="mild",
            notes="Some test notes",
        )
        # Test field values
        self.assertEqual(symptom.symptom_type, "abdominal_pain")
        self.assertEqual(symptom.symptom_severity, "mild")
        self.assertEqual(symptom.notes, "Some test notes")
        self.assertEqual(str(symptom), "abdominal_pain - mild")

    def test_read_symptom(self):
        symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="fever",
            symptom_severity="severe",
            notes="Test fever notes",
        )
        retrieved_symptom = Symptom.objects.get(id=symptom.id)
        self.assertEqual(retrieved_symptom.symptom_type, "fever")
        self.assertEqual(retrieved_symptom.symptom_severity, "severe")

    def test_update_symptom(self):
        symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="nausea",
            symptom_severity="mild",
            notes="Test nausea notes",
        )
        symptom.symptom_type = "headache"
        symptom.save()

        updated_symptom = Symptom.objects.get(id=symptom.id)
        self.assertEqual(updated_symptom.symptom_type, "headache")

    def test_delete_symptom(self):
        symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="cough",
            symptom_severity="moderate",
            notes="Test cough notes",
        )
        symptom_id = symptom.id
        symptom.delete()

        with self.assertRaises(Symptom.DoesNotExist):
            Symptom.objects.get(id=symptom_id)

    def test_retrieve_multiple_symptoms(self):
        symptom_1 = Symptom.objects.create(
            profile=self.profile,
            symptom_type="insomnia",
            symptom_severity="mild",
            notes="Test insomnia notes",
        )
        symptom_2 = Symptom.objects.create(
            profile=self.profile,
            symptom_type="nausea",
            symptom_severity="severe",
            notes="Test nausea notes",
        )

        symptoms = Symptom.objects.all()
        self.assertEqual(symptoms.count(), 2)

    def test_symptom_profile_relationship(self):
        profile_1 = Profile.objects.create(user=self.user, profile_name="Test Profile")
        profile_2 = Profile.objects.create(user=self.user, profile_name="Test Profile 2")

        symptom_1 = Symptom.objects.create(
            profile=profile_1,
            symptom_type="headache",
            symptom_severity="mild",
            notes="Test headache notes",
        )
        symptom_2 = Symptom.objects.create(
            profile=profile_1,
            symptom_type="fatigue",
            symptom_severity="moderate",
            notes="Test fatigue notes",
        )

        # Test the 1-to-many relationship
        self.assertEqual(profile_1.symptoms.count(), 2)
        self.assertEqual(profile_2.symptoms.count(), 0)


class SymptomViewsTests(TestCase):
    def setUp(self):
        # Create a test user and profile
        self.user = User.objects.create_user(
            email="testuser@example.com", password="securepassword123"
        )
        self.profile = Profile.objects.create(
            user=self.user, profile_name="Test Profile"
        )  # Fill in other Profile fields
        self.client = Client()
        self.client.login(email="testuser@example.com", password="securepassword123")

    def test_create_symptom(self):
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

        # Check that the response redirects to symptom list
        self.assertRedirects(
            response,
            reverse(
                "symptom_tracker:symptom-list",
                kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
            ),
        )

        # Check if the symptom was created in the database
        self.assertTrue(
            Symptom.objects.filter(
                profile=self.profile,
                symptom_type="headache",
                symptom_severity="mild",
                notes="Test headache notes",
            ).exists()
        )

        # RBAC
        # Test with logged-out user (redirect to login):
        self.client.logout()

        # Try to access the symptom creation page again
        response = self.client.post(url, valid_data)

        # Assert that the user is redirected to the login page
        self.assertRedirects(response, "/accounts/login/?next=" + url)

    # Tests List View with many elements
    def test_many_elements_symptom_list(self):
        # Create some symptoms associated with the profile
        Symptom.objects.create(
            profile=self.profile, symptom_type="Fatigue", symptom_severity="mild", notes="Test"
        )
        Symptom.objects.create(
            profile=self.profile, symptom_type="Nausea", symptom_severity="moderate", notes="Test"
        )
        Symptom.objects.create(
            profile=self.profile, symptom_type="Insomnia", symptom_severity="severe", notes="Test"
        )

        url = reverse(
            "symptom_tracker:symptom-list",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
        )
        response = self.client.get(url)
        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(
            response.context["symptoms"],
            Symptom.objects.filter(profile=self.profile),
            ordered=False,
        )

        # RBAC Test: Check that logged-out user is redirected to login
        self.client.logout()  # Log the user out
        response = self.client.get(url)
        self.assertRedirects(response, f"/accounts/login/?next={url}")

    # Tests List View with one element
    def test_one_element_symptom_list(self):
        # Create some symptoms associated with the profile
        Symptom.objects.create(
            profile=self.profile, symptom_type="Fatigue", symptom_severity="mild", notes="Test"
        )
        url = reverse(
            "symptom_tracker:symptom-list",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
        )
        response = self.client.get(url)
        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(
            response.context["symptoms"],
            Symptom.objects.filter(profile=self.profile),
            ordered=False,
        )

        # RBAC Test: Check that logged-out user is redirected to login
        self.client.logout()  # Log the user out
        response = self.client.get(url)
        self.assertRedirects(response, f"/accounts/login/?next={url}")

    # Tests List View with zero elements
    def test_empty_symptom_list(self):
        url = reverse(
            "symptom_tracker:symptom-list",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
        )
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertQuerySetEqual(response.context["symptoms"], Symptom.objects.none())

        # RBAC Test: Check that logged-out user is redirected to login
        self.client.logout()  # Log the user out
        response = self.client.get(url)
        self.assertRedirects(response, f"/accounts/login/?next={url}")

    # Tests for navigating from List View to Detail View
    def list_view_to_detail_view(self):
        # Create a symptom associated with the profile
        symptom = Symptom.objects.create(
            profile=self.profile, symptom_type="Fatigue", symptom_severity="mild", notes="Test"
        )

        # Go to the symptom list page
        list_url = reverse(
            "symptom_tracker:symptom-list",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
        )
        response = self.client.get(list_url)

        # Ensure the symptom appears in the list (you might check for the symptom's name or a
        # specific part of the page)

        self.assertContains(
            response, symptom.symptom_type
        )  # This checks if "Fatigue" is in the response body

        # Now, simulate clicking on the link to go to the detail page
        detail_url = reverse(
            "symptom_tracker:symptom-detail",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id, "pk": symptom.pk},
        )
        response = self.client.get(detail_url)

        # Ensure the response status code is 200 and the correct symptom is being displayed
        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response, symptom.symptom_type
        )  # Ensure the symptom details appear in the response

    def test_detail_symptom(self):
        symptom = Symptom.objects.create(profile=self.profile, symptom_type="Dizziness")
        url = reverse(
            "symptom_tracker:symptom-detail",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id, "pk": symptom.pk},
        )
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["symptom"], symptom
        )  # Check if correct symptom is retrieved

        # RBAC Test: Check that logged-out user is redirected to login
        self.client.logout()  # Log the user out
        response = self.client.get(url)
        self.assertRedirects(response, f"/accounts/login/?next={url}")

    def test_update_symptom(self):
        # Create a symptom instance to update
        symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="headache",
            symptom_severity="mild",
            notes="Initial notes",
        )

        url = reverse(
            "symptom_tracker:update-symptom",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id, "pk": symptom.pk},
        )

        # New valid data to update the symptom
        updated_data = {
            "symptom_type": "fatigue",
            "symptom_severity": "severe",
            "notes": "Updated notes",
        }

        # POST request with valid updated data
        response = self.client.post(url, updated_data)

        # Check if the response redirects to the symptom list page
        self.assertRedirects(
            response,
            reverse(
                "symptom_tracker:symptom-list",
                kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
            ),
        )

        # Verify that the symptom was updated in the database
        symptom.refresh_from_db()
        self.assertEqual(symptom.symptom_type, "fatigue")
        self.assertEqual(symptom.symptom_severity, "severe")
        self.assertEqual(symptom.notes, "Updated notes")

        # RBAC Test: Check that logged-out user is redirected to login
        self.client.logout()  # Log the user out
        response = self.client.get(url)
        self.assertRedirects(response, f"/accounts/login/?next={url}")

    def test_delete_symptom_success(self):
        symptom = Symptom.objects.create(
            profile=self.profile,
            symptom_type="Fatigue",
            symptom_severity="mild",
            notes="Test notes",
        )
        url = reverse(
            "symptom_tracker:delete-symptom",
            kwargs={"user_id": self.user.id, "profile_id": self.profile.id, "pk": symptom.pk},
        )

        response = self.client.post(url)  # DELETE request is typically a POST with confirmation

        # Assertions
        self.assertEqual(response.status_code, 302)  # Redirect after successful deletion
        self.assertRedirects(
            response,
            reverse(
                "symptom_tracker:symptom-list",
                kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
            ),
        )
        self.assertFalse(
            Symptom.objects.filter(pk=symptom.pk).exists()
        )  # Check if symptom is deleted

        # RBAC Test: Check that logged-out user is redirected to login
        self.client.logout()  # Log the user out
        response = self.client.get(url)
        self.assertRedirects(response, f"/accounts/login/?next={url}")
