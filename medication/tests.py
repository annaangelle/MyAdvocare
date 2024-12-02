#from django.test import TestCase  # noqa: D100
#from django.urls import reverse
#from users.models import CustomUser
#from medication.models import Medication
#from users.models import Profile
#from django.test import TestCase, override_settings
#from django.urls import reverse
#from users.models import CustomUser
#from django.contrib.auth.models import User
#from medication.models import Medication
#from users.models import Profile
#from django.utils import timezone


#class MedicationModelTests(TestCase):
#    def setUp(self):
 #       self.user = CustomUser.objects.create_user(
 #           email="testuser@example.com", password="password"
 #       )
 #       self.profile = Profile.objects.create(user=self.user)
 #       self.medication = Medication.objects.create(
 #           profile=self.profile,
 #           name="Ibuprofen",
 #           dosage="200mg",
 #           date_taken="2024-11-15",
 #           time_taken="12:00:00",
 #       )

 #   def test_create_medication(self):
 #       medication = Medication.objects.create(
 #           profile=self.profile,
 #           name="Paracetamol",
 #           dosage="500mg",
 #           date_taken="2024-11-16",
 #           time_taken="14:00:00",
 #       )
 #       self.assertEqual(medication.name, "Paracetamol")
 #       self.assertEqual(
 #           medication.profile, self.profile
 #       )  # Ensure medication is linked to the correct profile

 #   def test_read_medication(self):
 #       medication = Medication.objects.get(id=self.medication.id)
 #       self.assertEqual(medication.name, "Ibuprofen")
 #       self.assertEqual(
 #           medication.profile, self.profile
 #       )  # Ensure medication is linked to the correct profile

 #   def test_update_medication(self):
 #       self.medication.name = "Aspirin"
 #       self.medication.save()
 #       updated_medication = Medication.objects.get(id=self.medication.id)
 #       self.assertEqual(updated_medication.name, "Aspirin")
 #       self.assertEqual(updated_medication.profile, self.profile)
 #       # Ensure profile remains correct

 #   def test_delete_medication(self):
 #       medication_id = self.medication.id
 #       self.medication.delete()
 #       self.assertFalse(Medication.objects.filter(id=medication_id).exists())

 #   def test_insert_retrieve_multiple_medications(self):
 #       Medication.objects.create(
 #           profile=self.profile,
 #           name="Aspirin",
 #           dosage="100mg",
 #           date_taken="2024-11-16",
 #           time_taken="10:00:00",
 #       )
 #       Medication.objects.create(
 #           profile=self.profile,
 #           name="Tylenol",
 #           dosage="500mg",
 #           date_taken="2024-11-16",
 #           time_taken="20:00:00",
 #       )
 #       medications = Medication.objects.filter(profile=self.profile)
 #       self.assertEqual(len(medications), 3)

 #   def test_relationship_with_profile(self):
 #       self.assertEqual(self.medication.profile, self.profile)
#
#
#class MedicationViewTests(TestCase):
 #   def setUp(self):
 #       self.user = CustomUser.objects.create_user(
 #           email="testuser@example.com", password="password"
 #       )
 #       self.profile = Profile.objects.create(user=self.user)
 #       self.medication = Medication.objects.create(
 #           profile=self.profile,
 #           name="Ibuprofen",
 #           dosage="200mg",
 #           date_taken="2024-11-15",
 #           time_taken="12:00:00",
 #       )

 #   def test_create_medication(self):
 #       # medication = Medication.objects.create(
 #       self.user = CustomUser.objects.create_user(
 #           email="testuser@example.com", password="password"
 #       )
 #       self.profile = Profile.objects.create(user=self.user)
 #       self.medication = Medication.objects.create(
 #           profile=self.profile,
 #           name="Ibuprofen",
 #           dosage="200mg",
 #           date_taken="2024-11-15",
 #           time_taken="12:00:00",
 #       )
 #       login_success = self.client.login(username="testuser@example.com", password="password")
 #       self.assertTrue(login_success, "Login failed")

 #   def test_delete_medication(self):
 #       url = reverse(
 #           "medication:medication-delete",
 #           kwargs={
 #               "user_id": self.user.id,
 #               "profile_id": self.profile.id,
 #               "pk": self.medication.id,
 #           },
 #       )
 #       response = self.client.post(url)
 #       self.assertEqual(
 #           response.status_code, 302
 #       )  # Expecting a redirect after successful deletion
 #       self.assertEqual(Medication.objects.count(), 0)  # Ensure the medication is deleted

 #   def test_create_medication(self):
 #       self.client.login(username="testuser", password="password")
 #       url = reverse(
 #           "medication:medication-create",
 #           kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
 #       )
 #       data = {
 #           "name": "Paracetamol",
 #           "dosage": "500mg",
 #           "date_taken": "2024-11-17",
 #           "time_taken": "14:00:00",
 #           "profile": self.profile.id,
 #       }
 #       response = self.client.post(url, data)
 #       # print(response.status_code)  # Print status code
 #       # print(response.content)
 #       self.assertEqual(response.status_code, 302)  # Check for redirect after successful creation
 #       self.assertEqual(Medication.objects.count(), 2)  # Ensure a new medication was added
 #       self.client.logout()

 #   def test_medication_list_empty(self):
 #       self.client.login(username="testuser@example.com", password="password")
 #       Medication.objects.all().delete()
 #       url = reverse(
 #           "medication:medication-list",
 #           kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
 #       )
 #       response = self.client.get(url)
 #       self.assertEqual(response.status_code, 200)
 #       self.assertContains(response, "No medications yet")

 #   def test_medication_list_one(self):
 #       response = self.client.get(
 #           reverse(
 #               "medication:medication-list",
 #               kwargs={"profile_id": self.profile.id, "user_id": self.user.id},
 #           )
 #       )
 #       self.assertEqual(response.status_code, 200)
 #       self.assertContains(response, "Ibuprofen")

 #   def test_medication_list_many(self):
 #       Medication.objects.create(
 #           profile=self.profile,
 #           name="Paracetamol",
 #           dosage="500mg",
 #           date_taken="2024-11-16",
 #           time_taken="14:00:00",
 #       )
 #       self.assertEqual(medication.name, "Paracetamol")
 #       self.assertEqual(
 #           medication.profile, self.profile
 #       )  # Ensure medication is linked to the correct profile

 #   def test_read_medication(self):
 #       medication = Medication.objects.get(id=self.medication.id)
 #       self.assertEqual(medication.name, "Ibuprofen")
 ##       self.assertEqual(
 #           medication.profile, self.profile
 #       )  # Ensure medication is linked to the correct profile
 #       Medication.objects.create(
 #           name="Aspirin", dosage="100mg", date_taken="2024-11-16", time_taken="10:00:00"
 #       )
 #       response = self.client.get(
 #           reverse(
 #               "medication:medication-list",
 #               kwargs={"profile_id": self.profile.id, "user_id": self.user.id},
 #           )
 #       )
 #       self.assertEqual(response.status_code, 200)
 #       self.assertContains(response, "Ibuprofen")
 #       self.assertContains(response, "Aspirin")

  #  def test_medication_detail_view(self):
  #      response = self.client.get(
  #          reverse(
  #              "medication:medication-detail",
  #              kwargs={
  #                  "pk": self.medication.id,
  #                  "user_id": self.user.id,
  #                  "profile_id": self.profile.id,
  #              },
  #          )
  #      )
  #      self.assertEqual(response.status_code, 200)
  #      self.assertContains(response, "Ibuprofen")

  #  def test_navigation_list_to_detail(self):
  #      response = self.client.get(
  #          reverse(
  #              "medication:medication-list",
  #              kwargs={"profile_id": self.profile.id, "user_id": self.user.id},
  #          )
  #      )
  #      self.assertContains(
  #          response,
  #          reverse(
  #              "medication:medication-detail",
  #              kwargs={
  #                  "pk": self.medication.id,
  #                  "user_id": self.user.id,
  #                  "profile_id": self.profile.id,
  #              },
  #          ),
  #      )
  #      self.client.logout()

  #  def test_medication_list_admin_access(self):
  #      self.client.login(username="admin@example.com", password="password")  # Admin user
  #      url = reverse(
  #          "medication:medication-list",
  #          kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
  #      )
  #      response = self.client.get(url)
  #      self.assertEqual(response.status_code, 200)
  #      self.client.logout()

  #  def test_medication_list_regular_user_access(self):
  #      self.client.login(username="testuser@example.com", password="password")
  #      url = reverse(
  #          "medication:medication-list",
  #          kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
  #      )
  #      response = self.client.get(url)
  #      self.assertEqual(response.status_code, 200)
  #      self.client.logout()

  #  def test_medication_detail_user_access(self):
  #      # Create another user and medication
  #      other_user = CustomUser.objects.create_user(
  #          email="otheruser@example.com", password="password"
  #      )
  #      medication = Medication.objects.create(
  #          name="Aspirin",
  #          dosage="500mg",
  #          profile=self.profile,  # Ensure the profile is testuser's profile
  #          date_taken=timezone.now(),
  #          time_taken=timezone.now(),
  #      )

        # Test access for the logged-in user
   #     self.client.login(email="testuser@example.com", password="password")
   #     url = reverse(
  #          "medication:medication-detail",
 #           kwargs={"user_id": self.user.id, "profile_id": self.profile.id, "pk": medication.pk},
 #       )
  #      response = self.client.get(url)
  #      self.assertEqual(
   #         response.status_code, 200
  #      )  # Should allow access to the logged-in user's medication

        # Log out and test access for another user
   #     self.client.logout()
    #    self.client.login(email="otheruser@example.com", password="password")
   #     response = self.client.get(url)
 #       self.assertEqual(
 #           response.status_code, 403
 #       )  # Should deny access to another user's medication
  #      self.client.logout()

  #  def test_medication_detail_admin_access(self):
   #     self.client.login(username="admin", password="adminpassword")
   #     medication = Medication.objects.first()  # Get a valid medication instance
  #      response = self.client.get(
  #          reverse(
  #              "medication:medication-detail",
  #              kwargs={
  #                  "pk": medication.id,
  #                  "user_id": self.user.id,
  #                  "profile_id": self.profile.id,
  #              },
  #          )
  #      )
   #     self.assertEqual(response.status_code, 200)  # Admin should have access
  #      self.client.logout()

   # def test_medication_list_unauthorized_access(self):
   #     # Test access for the logged-in user
  #      self.client.login(email="testuser@example.com", password="password")
  #      url = reverse(
  #          "medication:medication-list",
  #          kwargs={"user_id": self.user.id, "profile_id": self.profile.id},
  #      )
  #      response = self.client.get(url)
  #      self.assertEqual(
  #          response.status_code, 200
  #      )  # Should allow access to the logged-in user's medication list

        # Log out and test access for another user
  #      self.client.logout()
  #      self.client.login(email="user2@example.com", password="password123")
  #      response = self.client.get(url)
  #      self.assertEqual(
   #         response.status_code, 302
  #      )  # 403 Should deny access to another user's medication list
