from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Medication, Profile

class MedicationModelTest(TestCase):

    def setUp(self):
        # Use get_user_model() to get the correct user model
        User = get_user_model()
        # Create a user with an email and password (no username)
        self.user = User.objects.create_user(
            email='testuser@example.com',  # Provide an email address
            password='password'
        )
        # Create a profile for the user
        self.profile = Profile.objects.create(user=self.user, name='Test Profile')

    def test_medication_creation(self):
        # Create a medication instance
        medication = Medication.objects.create(
            profile=self.profile,
            name='Test Medication',
            dosage='500mg',
            date_taken='2024-11-04',
            time_taken='10:00 AM'
        )
        self.assertEqual(medication.name, 'Test Medication')
        self.assertEqual(medication.dosage, '500mg')
        self.assertEqual(medication.profile, self.profile)

    def test_medication_list_view(self):
        self.client.login(email='testuser@example.com', password='password')  # Login with email
        response = self.client.get('/user/profile/1/medications/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'medication/medication_list.html')
