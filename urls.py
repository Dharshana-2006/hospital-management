"""
Main URL configuration for the HMS project.
This file just points to each app's own urls.py, so the project
stays organized as we add more modules (patients, doctors, appointments...).
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),          # Django's built-in admin panel
    path('', include('core.urls')),           # Public site: Home, About, Services...
    path('accounts/', include('accounts.urls')),      # MODULE 3: register/login/logout/password-reset
    path('patient/', include('patientportal.urls')),  # MODULE 4: patient dashboard, booking, records, billing
    path('admin-panel/', include('adminpanel.urls')), # MODULE 5: admin dashboard & management
]

# Serve uploaded/media files during development (patient photos, PDFs, etc. - added later)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
