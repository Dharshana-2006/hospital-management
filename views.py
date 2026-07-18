from django.shortcuts import render
from django.utils import timezone
from hospital.models import Doctor

# -------------------------------------------------------------------
# These are simple "function-based views" - the easiest kind of view
# in Django and the best to start with as a beginner.
#
# Each view just prepares some data (a "context" dictionary) and tells
# Django which HTML template to render with that data.
# -------------------------------------------------------------------

# MODULE 6: a small pool of health tips. The homepage shows a different
# one each day (based on the day of the year), rather than the same
# static tip every time - a simple, no-database way to make the "Health
# Tip of the Day" feature actually change daily.
HEALTH_TIPS = [
    "Drink at least 8 glasses of water daily to keep your body hydrated and your mind sharp.",
    "Aim for 7-9 hours of sleep each night to help your body recover and your mind stay focused.",
    "A 30-minute walk a day can improve heart health and boost your mood.",
    "Wash your hands regularly to reduce the risk of infections.",
    "Eat a variety of fruits and vegetables every day for balanced nutrition.",
    "Take short breaks from screens every hour to rest your eyes.",
    "Regular health check-ups can catch problems early - don't skip your annual visit.",
]

# Fallback doctor list, only used if the database has no doctors yet
# (e.g. right after a fresh install, before the Admin has added any).
# This keeps the public site looking complete instead of showing an
# empty section on day one.
FALLBACK_DOCTORS = [
    {'name': 'Dr. Rajesh Kumar', 'specialization': 'Cardiologist',
     'bio': 'Expert in heart and vascular treatments with over 15 years of experience.'},
    {'name': 'Dr. Priya Sharma', 'specialization': 'Neurologist',
     'bio': 'Specialist in brain and nerve disorders, known for her patient-focused care.'},
    {'name': 'Dr. Arjun Mehta', 'specialization': 'Orthopedic Surgeon',
     'bio': 'Handles bone, joint, and spine surgeries using advanced techniques.'},
]

# The list of services shown on the public site. These map roughly to
# hospital Departments, but are kept as simple static content (with an
# icon per entry) rather than a DB query, since Department doesn't store
# an icon and this content changes rarely.
SERVICES = [
    {'name': 'Cardiology', 'description': 'Cardiac care for a healthy life.', 'icon': 'heart-pulse'},
    {'name': 'Neurology', 'description': 'Brain and nerve treatment.', 'icon': 'brain'},
    {'name': 'Orthopedics', 'description': 'Bone, joint and spine care.', 'icon': 'bone'},
    {'name': 'Laboratory', 'description': 'Diagnostic tests and analysis.', 'icon': 'flask'},
]


def get_featured_doctors(limit=None):
    """
    Fetch available doctors from the database (added by the Admin via
    /admin/ or, from Module 5 onward, the Admin Module UI). Falls back
    to a short static list only if the database is empty.
    """
    doctors = Doctor.objects.filter(is_available=True)
    if limit:
        doctors = doctors[:limit]
    return doctors if doctors.exists() else FALLBACK_DOCTORS


def home(request):
    """Landing page - hero banner, services preview, featured doctors."""
    day_of_year = timezone.localdate().timetuple().tm_yday
    context = {
        'services': SERVICES,
        'doctors': get_featured_doctors(limit=3),
        'health_tip': HEALTH_TIPS[day_of_year % len(HEALTH_TIPS)],
    }
    return render(request, 'core/home.html', context)


def about(request):
    """About the hospital + doctor list (same content as your old about.html)."""
    context = {
        'doctors': get_featured_doctors(),
    }
    return render(request, 'core/about.html', context)


def services(request):
    """Full list of hospital services."""
    context = {
        'services': SERVICES,
    }
    return render(request, 'core/services.html', context)


def appointment_info(request):
    """
    Public appointment info page.
    NOTE: This is still just a preview form for visitors who aren't
    logged in. Logged-in patients get the real booking form from the
    "patientportal" app (see patientportal/views.py) instead.
    """
    return render(request, 'core/appointment.html')


def contact(request):
    """Simple static contact page with the hospital's contact details."""
    return render(request, 'core/contact.html')


def bmi_calculator(request):
    """
    MODULE 6: BMI Calculator.
    Purely a front-end (JavaScript) tool - no form submission or
    database involved, so it works for anyone, logged in or not.
    """
    return render(request, 'core/bmi_calculator.html')

