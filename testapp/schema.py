# schema.py
import graphene
from graphene_django import DjangoObjectType 
from .models import Patient, Appointment, Verification
from graphene_django.fields import DjangoConnectionField
from django_filters import FilterSet

class PatientType(DjangoObjectType):
    class Meta:
        model = Patient
        fields = ('id', 'name', 'age')
        interfaces = (graphene.relay.Node,)

class AppointmentType(DjangoObjectType):
    class Meta:
        model = Appointment
        fields = ('id', 'date', 'time', 'patient')
        interfaces = (graphene.relay.Node,)

class VerificationType(DjangoObjectType):
    class Meta:
        model = Verification
        fields = ('id', 'status', 'appointment')
        interfaces = (graphene.relay.Node,)

class VerificationFilter(FilterSet):
    class Meta:
        model = Verification
        fields = {
            "status": ["exact", "icontains"],
            "appointment__patient__name": ["icontains"],
        }

class Query(graphene.ObjectType):
    all_verifications = DjangoConnectionField(VerificationType,
                                              status=graphene.String(),
                                              patient_name=graphene.String())

    def resolve_all_verifications(self, info, **kwargs):
        qs = Verification.objects.select_related("appointment__patient").all()

        if "status" in kwargs:
            qs = qs.filter(status__icontains=kwargs["status"])

        if "patient_name" in kwargs:
            qs = qs.filter(appointment__patient__name__icontains=kwargs["patient_name"])

        return qs

test_schema = graphene.Schema(query=Query)
