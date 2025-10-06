from django.shortcuts import render

# Create your views here.
# views.py
from rest_framework import viewsets
from .models import Verification
from .serializers import VerificationSerializer

class VerificationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Verification.objects.select_related('appointment__patient').all()
    serializer_class = VerificationSerializer
