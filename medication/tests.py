from django.test import TestCase
from django.urls import reverse
from users.models import CustomUser
from medication.models import Medication
from users.models import Profile

class MedicationModelTests(TestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            email="testuser@example.com",
            password="password"
        )
        self.profile = Profile.objects.create(user=self.user)
        self.medication = Medication.objects.create(
            profile=self.profile,
            name="Ibuprofen",
            dosage="200mg",
            date_taken="2024-11-15",
            time_taken="12:00:00"
        )

    def test_create_medication(self):
        medication = Medication.objects.create(
            profile=self.profile,
            name="Paracetamol",
            dosage="500mg",
            date_taken="2024-11-16",
            time_taken="14:00:00"
        )
        self.assertEqual(medication.name, "Paracetamol")
        self.assertEqual(medication.profile, self.profile)  # Ensure medication is linked to the correct profile

    def test_read_medication(self):
        medication = Medication.objects.get(id=self.medication.id)
        self.assertEqual(medication.name, "Ibuprofen")
        self.assertEqual(medication.profile, self.profile)  # Ensure medication is linked to the correct profile

    def test_update_medication(self):
        self.medication.name = "Aspirin"
        self.medication.save()
        updated_medication = Medication.objects.get(id=self.medication.id)
        self.assertEqual(updated_medication.name, "Aspirin")
        self.assertEqual(updated_medication.profile, self.profile)  # Ensure profile remains correct

    def test_delete_medication(self):
        medication_id = self.medication.id
        self.medication.delete()
        self.assertFalse(Medication.objects.filter(id=medication_id).exists())

    def test_insert_retrieve_multiple_medications(self):
        Medication.objects.create(
            profile=self.profile,
            name="Aspirin",
            dosage="100mg",
            date_taken="2024-11-16",
            time_taken="10:00:00"
        )
        Medication.objects.create(
            profile=self.profile,
            name="Tylenol",
            dosage="500mg",
            date_taken="2024-11-16",
            time_taken="20:00:00"
        )
        medications = Medication.objects.filter(profile=self.profile)
        self.assertEqual(len(medications), 3)

    def test_relationship_with_profile(self):
        self.assertEqual(self.medication.profile, self.profile)


    