from django.db import models

# Create your models here.
# models.py

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()

class Verification(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='verification')
    status = models.CharField(max_length=50)

