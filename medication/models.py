from django.db import models

# Create your models here.
class Medication(models.Model):
    profile = models.ForeignKey('Profile', on_delete=models.CASCADE, related_name='medications', null=True)
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=50)
    date_taken = models.DateField()
    time_taken = models.TimeField()

    def __str__(self):
        return f"{self.name} - {self.dosage}"