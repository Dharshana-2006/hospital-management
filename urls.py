from django.urls import path
from . import views

app_name = 'patientportal'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('appointments/book/', views.book_appointment, name='book_appointment'),
    path('appointments/', views.appointment_history, name='appointment_history'),
    path('appointments/<int:pk>/cancel/', views.cancel_appointment, name='cancel_appointment'),
    path('appointments/<int:pk>/reschedule/', views.reschedule_appointment, name='reschedule_appointment'),
    path('records/', views.medical_records, name='medical_records'),
    path('records/<int:pk>/download/', views.download_prescription_pdf, name='download_prescription_pdf'),
    path('billing/', views.billing_history, name='billing_history'),
    path('billing/<int:pk>/download/', views.download_invoice_pdf, name='download_invoice_pdf'),
    path('profile/', views.profile, name='profile'),
    path('profile/qr-code/', views.patient_qr_code, name='patient_qr_code'),
]
