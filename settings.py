"""
Django settings for the Hospital Management System (HMS) project.

This file is intentionally kept simple and heavily commented so it is
easy to explain in interviews and college submissions.
"""

from pathlib import Path

# BASE_DIR points to the project root (the folder containing manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------------------------------------------------
# SECURITY WARNING: keep this secret in real deployment (use .env file).
# For a college project / portfolio demo, a hardcoded key is fine.
# -------------------------------------------------------------------
SECRET_KEY = 'django-insecure-change-this-key-before-deploying'

# Turn this OFF (False) when you deploy the project for real.
DEBUG = True

ALLOWED_HOSTS = ['*']  # For local development only.

# -------------------------------------------------------------------
# Installed apps
# 'core' = our app for the public website (Home, About, Services, etc.)
# More apps (patients, doctors, appointments...) will be added
# module by module as we build the project.
# -------------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'core',      # public-facing app (Home / About / Services / Appointment info)
    'hospital',  # MODULE 2: core data models (Department, Doctor, Patient, Appointment, Bill, Prescription)
    'accounts',  # MODULE 3: authentication (register, login, logout, password reset)
    'patientportal',  # MODULE 4: patient dashboard, booking, records, billing
    'adminpanel',      # MODULE 5: admin dashboard & management
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'hms_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Project-level templates folder (for things shared across apps)
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,  # lets Django find templates inside core/templates/
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'hms_project.wsgi.application'

# -------------------------------------------------------------------
# Database - SQLite (simple, file-based, beginner-friendly)
# The database file (db.sqlite3) will be created automatically
# the first time you run "python manage.py migrate"
# -------------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

# -------------------------------------------------------------------
# Static files (CSS, JS, images)
# -------------------------------------------------------------------
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']  # project-wide static assets (if any)
STATIC_ROOT = BASE_DIR / 'staticfiles'    # used only when collecting static for deployment

# Media files - for things users upload later (patient photos, prescription PDFs, etc.)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# -------------------------------------------------------------------
# MODULE 3: Authentication settings
# -------------------------------------------------------------------
LOGIN_URL = 'accounts:login'

# "Forgot password" emails are printed to the terminal instead of
# actually being sent - no email server/API key needed for a college
# project. Open your terminal after requesting a password reset to
# see the reset link.
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
