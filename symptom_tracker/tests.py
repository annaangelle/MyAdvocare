from django.contrib.auth import get_user_model
from django.test import Client, TestCase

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
