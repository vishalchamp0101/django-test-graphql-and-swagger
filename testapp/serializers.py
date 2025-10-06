# serializers.py
from rest_framework import serializers
from .models import Patient, Appointment, Verification

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['id', 'name', 'age']

class AppointmentSerializer(serializers.ModelSerializer):
    patient = PatientSerializer()

    class Meta:
        model = Appointment
        fields = ['id', 'date', 'time', 'patient']

class VerificationSerializer(serializers.ModelSerializer):
    appointment = AppointmentSerializer()

    class Meta:
        model = Verification
        fields = ['id', 'status', 'appointment']
