"""
MODULE 4: Patient Module.

Every view here is decorated with @login_required, and each one looks
up the current patient via `request.user.patient_profile` (the
OneToOneField link created in Module 2/3) so a patient only ever sees
their OWN data - never another patient's.
"""
import io

import qrcode
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from hospital.models import Doctor, Appointment, Prescription, Bill
from .forms import AppointmentForm, RescheduleForm, PatientProfileForm


def _get_patient(request):
    """Small helper: returns the Patient linked to the logged-in user."""
    return request.user.patient_profile


# =====================================================================
# DASHBOARD
# =====================================================================
@login_required(login_url='accounts:login')
def dashboard(request):
    patient = _get_patient(request)
    today = timezone.localdate()

    appointments = patient.appointments.all()  # related_name='appointments' on Appointment.patient
    upcoming = appointments.filter(
        appointment_date__gte=today,
        status__in=['pending', 'approved', 'rescheduled'],
    ).order_by('appointment_date', 'appointment_time').first()

    context = {
        'patient': patient,
        'upcoming_appointment': upcoming,
        'total_appointments': appointments.count(),
        'total_prescriptions': Prescription.objects.filter(appointment__patient=patient).count(),
        'unpaid_bills': Bill.objects.filter(appointment__patient=patient, payment_status='unpaid').count(),
        'recent_appointments': appointments.order_by('-created_at')[:5],
    }
    return render(request, 'patientportal/dashboard.html', context)


# =====================================================================
# VIEW / SEARCH DOCTORS
# =====================================================================
@login_required(login_url='accounts:login')
def doctor_list(request):
    query = request.GET.get('q', '').strip()
    doctors = Doctor.objects.filter(is_available=True)

    if query:
        # Search by name OR specialization OR department name
        doctors = doctors.filter(
            Q(name__icontains=query) |
            Q(specialization__icontains=query) |
            Q(department__name__icontains=query)
        )

    paginator = Paginator(doctors, 6)  # 6 doctor cards per page
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'patientportal/doctor_list.html', {
        'doctors': page_obj,
        'page_obj': page_obj,
        'query': query,
    })


# =====================================================================
# BOOK APPOINTMENT
# =====================================================================
@login_required(login_url='accounts:login')
def book_appointment(request):
    patient = _get_patient(request)
    preselected_doctor_id = request.GET.get('doctor')

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.status = 'pending'  # every new booking starts as pending, awaiting Admin approval
            appointment.save()
            messages.success(request, "Appointment requested! You'll be notified once it's approved.")
            return redirect('patientportal:appointment_history')
    else:
        initial = {'doctor': preselected_doctor_id} if preselected_doctor_id else {}
        form = AppointmentForm(initial=initial)

    return render(request, 'patientportal/book_appointment.html', {'form': form})


# =====================================================================
# APPOINTMENT HISTORY / CANCEL / RESCHEDULE
# =====================================================================
@login_required(login_url='accounts:login')
def appointment_history(request):
    patient = _get_patient(request)
    appointments = patient.appointments.all().select_related('doctor')

    paginator = Paginator(appointments, 8)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'patientportal/appointment_history.html', {
        'appointments': page_obj,
        'page_obj': page_obj,
    })


@login_required(login_url='accounts:login')
def cancel_appointment(request, pk):
    patient = _get_patient(request)
    appointment = get_object_or_404(Appointment, pk=pk, patient=patient)

    if appointment.status in ['completed', 'cancelled', 'rejected']:
        messages.error(request, "This appointment can no longer be cancelled.")
    elif request.method == 'POST':
        appointment.status = 'cancelled'
        appointment.save()
        messages.success(request, "Appointment cancelled.")

    return redirect('patientportal:appointment_history')


@login_required(login_url='accounts:login')
def reschedule_appointment(request, pk):
    patient = _get_patient(request)
    appointment = get_object_or_404(Appointment, pk=pk, patient=patient)

    if appointment.status in ['completed', 'cancelled', 'rejected']:
        messages.error(request, "This appointment can no longer be rescheduled.")
        return redirect('patientportal:appointment_history')

    if request.method == 'POST':
        form = RescheduleForm(request.POST, instance=appointment)
        if form.is_valid():
            updated = form.save(commit=False)
            updated.status = 'rescheduled'  # goes back to Admin for re-approval
            updated.save()
            messages.success(request, "Appointment rescheduled - awaiting approval again.")
            return redirect('patientportal:appointment_history')
    else:
        form = RescheduleForm(instance=appointment)

    return render(request, 'patientportal/reschedule_appointment.html', {
        'form': form,
        'appointment': appointment,
    })


# =====================================================================
# MEDICAL RECORDS / PRESCRIPTION HISTORY
# =====================================================================
@login_required(login_url='accounts:login')
def medical_records(request):
    patient = _get_patient(request)
    prescriptions = Prescription.objects.filter(
        appointment__patient=patient
    ).select_related('appointment', 'appointment__doctor')
    return render(request, 'patientportal/medical_records.html', {'prescriptions': prescriptions})


# =====================================================================
# BILLING HISTORY
# =====================================================================
@login_required(login_url='accounts:login')
def billing_history(request):
    patient = _get_patient(request)
    bills = Bill.objects.filter(appointment__patient=patient).select_related('appointment', 'appointment__doctor')
    return render(request, 'patientportal/billing_history.html', {'bills': bills})


# =====================================================================
# PROFILE
# =====================================================================
@login_required(login_url='accounts:login')
def profile(request):
    patient = _get_patient(request)

    if request.method == 'POST':
        form = PatientProfileForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('patientportal:profile')
    else:
        form = PatientProfileForm(instance=patient)

    return render(request, 'patientportal/profile.html', {'form': form, 'patient': patient})


# =====================================================================
# MODULE 6: QR CODE FOR PATIENT ID
# =====================================================================
@login_required(login_url='accounts:login')
def patient_qr_code(request):
    """
    Generates a QR code image (PNG) encoding the patient's ID, on the
    fly - nothing is saved to disk, it's built fresh in memory every
    time this URL is visited and streamed straight to the browser.
    """
    patient = _get_patient(request)

    qr_image = qrcode.make(f"HealthPlus Patient ID: {patient.patient_id}")
    buffer = io.BytesIO()
    qr_image.save(buffer, format='PNG')

    return HttpResponse(buffer.getvalue(), content_type='image/png')


# =====================================================================
# MODULE 6: PDF DOWNLOADS (prescription + invoice)
# =====================================================================
def _pdf_header(elements, styles, title):
    """Small shared helper so both PDFs below look consistent."""
    elements.append(Paragraph("HealthPlus Hospital", styles['Title']))
    elements.append(Paragraph(title, styles['Heading2']))
    elements.append(Spacer(1, 0.5 * cm))


@login_required(login_url='accounts:login')
def download_prescription_pdf(request, pk):
    """Generates a simple, clean PDF of one prescription using ReportLab."""
    patient = _get_patient(request)
    prescription = get_object_or_404(Prescription, pk=pk, appointment__patient=patient)
    appointment = prescription.appointment

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    _pdf_header(elements, styles, "Prescription")

    info_table = Table([
        ["Patient", patient.full_name, "Patient ID", patient.patient_id],
        ["Doctor", str(appointment.doctor), "Date", str(appointment.appointment_date)],
    ], colWidths=[3 * cm, 5 * cm, 3 * cm, 5 * cm])
    info_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#5B6B79')),
        ('TEXTCOLOR', (2, 0), (2, -1), colors.HexColor('#5B6B79')),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 0.7 * cm))

    elements.append(Paragraph("Medicines", styles['Heading3']))
    elements.append(Paragraph(prescription.medicines.replace('\n', '<br/>'), styles['Normal']))

    if prescription.notes:
        elements.append(Spacer(1, 0.4 * cm))
        elements.append(Paragraph("Notes", styles['Heading3']))
        elements.append(Paragraph(prescription.notes.replace('\n', '<br/>'), styles['Normal']))

    elements.append(Spacer(1, 1 * cm))
    elements.append(Paragraph(
        f"Generated on {timezone.now().strftime('%d %b %Y, %I:%M %p')}", styles['Normal']
    ))

    doc.build(elements)

    response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="prescription_{prescription.id}.pdf"'
    return response


@login_required(login_url='accounts:login')
def download_invoice_pdf(request, pk):
    """Generates a simple, clean PDF invoice for one bill using ReportLab."""
    patient = _get_patient(request)
    bill = get_object_or_404(Bill, pk=pk, appointment__patient=patient)
    appointment = bill.appointment

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    _pdf_header(elements, styles, f"Invoice #{bill.id}")

    info_table = Table([
        ["Patient", patient.full_name, "Patient ID", patient.patient_id],
        ["Doctor", str(appointment.doctor), "Date", str(bill.created_at.date())],
    ], colWidths=[3 * cm, 5 * cm, 3 * cm, 5 * cm])
    info_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#5B6B79')),
        ('TEXTCOLOR', (2, 0), (2, -1), colors.HexColor('#5B6B79')),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 0.7 * cm))

    charges_table = Table([
        ["Description", "Amount"],
        [bill.description or "Consultation", f"Rs. {bill.amount}"],
    ], colWidths=[12 * cm, 4 * cm])
    charges_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1D4ED8')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
    ]))
    elements.append(charges_table)
    elements.append(Spacer(1, 0.5 * cm))
    elements.append(Paragraph(f"Payment Status: <b>{bill.get_payment_status_display()}</b>", styles['Normal']))

    elements.append(Spacer(1, 1 * cm))
    elements.append(Paragraph(
        f"Generated on {timezone.now().strftime('%d %b %Y, %I:%M %p')}", styles['Normal']
    ))

    doc.build(elements)

    response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="invoice_{bill.id}.pdf"'
    return response
