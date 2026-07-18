"""
Forms for the Patient Module.
"""
from django import forms
from django.utils import timezone

from hospital.models import Appointment, Patient


class AppointmentForm(forms.ModelForm):
    """Used when a patient books a new appointment."""

    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'appointment_time', 'reason']
        widgets = {
            'appointment_date': forms.DateInput(attrs={'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time'}),
            'reason': forms.Textarea(attrs={'rows': 3, 'placeholder': "Anything you'd like the doctor to know?"}),
        }

    def clean_appointment_date(self):
        """Don't allow booking an appointment in the past."""
        date = self.cleaned_data['appointment_date']
        if date < timezone.localdate():
            raise forms.ValidationError("Appointment date cannot be in the past.")
        return date


class RescheduleForm(forms.ModelForm):
    """Used when a patient reschedules an existing appointment."""

    class Meta:
        model = Appointment
        fields = ['appointment_date', 'appointment_time']
        widgets = {
            'appointment_date': forms.DateInput(attrs={'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean_appointment_date(self):
        date = self.cleaned_data['appointment_date']
        if date < timezone.localdate():
            raise forms.ValidationError("Appointment date cannot be in the past.")
        return date


class PatientProfileForm(forms.ModelForm):
    """Used on the patient's own Profile page to edit their details."""

    class Meta:
        model = Patient
        fields = ['full_name', 'age', 'gender', 'phone', 'address', 'blood_group']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 2}),
        }
