from django.contrib import admin
from .models import Patient , Appointment , Verification
# Register your models here.

admin.site.register([Patient , Appointment , Verification])

