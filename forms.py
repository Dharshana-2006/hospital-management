"""
ModelForms used across the Admin Module. Each one just exposes the
fields an Admin should be able to fill in - Django handles validation
(e.g. required fields, correct number/email formats) automatically
based on the model field types from hospital/models.py.
"""
from django import forms
from django.contrib.auth.models import User

from hospital.models import Department, Doctor, Patient, Appointment, Bill, Prescription


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description']
        widgets = {'description': forms.Textarea(attrs={'rows': 3})}


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = [
            'name', 'specialization', 'department', 'qualification',
            'experience_years', 'phone', 'email', 'consultation_fee',
            'is_available', 'photo',
        ]


class PatientForm(forms.ModelForm):
    """
    Admin-side edit of a patient's details. Patient ID and linked user
    account are not editable here - patient_id is auto-generated
    (Module 2) and the user account is managed through registration.
    """
    class Meta:
        model = Patient
        fields = ['full_name', 'age', 'gender', 'phone', 'address', 'blood_group']
        widgets = {'address': forms.Textarea(attrs={'rows': 2})}


class AdminAppointmentForm(forms.ModelForm):
    """Full edit form for an appointment - used by the Admin to reschedule and/or change status."""
    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'appointment_time', 'status', 'reason']
        widgets = {
            'appointment_date': forms.DateInput(attrs={'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time'}),
            'reason': forms.Textarea(attrs={'rows': 2}),
        }


class BillForm(forms.ModelForm):
    class Meta:
        model = Bill
        fields = ['appointment', 'amount', 'description', 'payment_status']


class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['medicines', 'notes']
        widgets = {
            'medicines': forms.Textarea(attrs={'rows': 4, 'placeholder': 'e.g. Paracetamol 500mg - twice daily for 5 days'}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }


class AdminProfileForm(forms.ModelForm):
    """Lets the logged-in admin edit their own basic account details."""
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
