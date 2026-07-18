# HealthPlus Hospital Management System (HMS)

A Django-based Hospital Management System, rebuilt module-by-module from an
original static HTML/CSS/JS frontend.

## Tech Stack
- Frontend: HTML5, CSS3, JavaScript
- Backend: Python (Django)
- Database: SQLite

## What changed from your original project (Module 1)

Your original 4 static pages (`index.html`, `about.html`, `service.html`,
`appointment.html`) each repeated the same header/nav/footer HTML and mixed
up several separate stylesheets. In this module I:

1. Created a proper Django project (`hms_project`) and a `core` app for the
   public-facing pages.
2. Converted your 4 pages into Django templates that **inherit** from one
   `base.html` (navbar + footer are now written once, not four times).
3. Merged `index.css`, `about.css`, `service.css`, and `appointment.css`
   into one clean, organized stylesheet (`core/static/core/css/base.css`)
   using CSS variables for a consistent White / Blue / Light Gray theme.
4. Added a working **dark/light mode toggle** and a **mobile hamburger
   menu** (your original CSS had no mobile nav behaviour).
5. Added a simple **toast notification** system (used on the appointment
   form for now, will be reused across the app).
6. Kept all of your original content (hospital description, the 3 doctors,
   the 4 services, the appointment form fields) - nothing was deleted,
   just reorganized and restyled.

Nothing here touches the database yet - the doctor/service lists are still
hardcoded Python data in `core/views.py`. That's intentional: Module 2 will
introduce the real models and swap the data source without touching the
templates.

## How to run this project

```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# 2. Install dependencies (Django + Pillow, needed for the Doctor photo field)
pip install -r requirements.txt

# 3. Generate migration files for the new "hospital" app's models
python manage.py makemigrations hospital

# 4. Create the database tables (SQLite file will be created automatically)
python manage.py migrate

# 5. Create a superuser so you can log into /admin/ and add test data
python manage.py createsuperuser

# 6. Run the development server
python manage.py runserver
```

Then open **http://127.0.0.1:8000/** for the public site, or
**http://127.0.0.1:8000/admin/** to manage Departments, Doctors, Patients,
Appointments, Bills and Prescriptions using Django's built-in admin (this
is temporary - Module 5 will build our own custom Admin Module UI on top
of the same data).

### Try it out
After creating a superuser, log into `/admin/` and:
1. Add a Department (e.g. "Cardiology")
2. Add a Doctor, linking it to that Department
3. Add a Patient (patient_id is auto-generated - you'll see it fill in as "PAT0001")
4. Add an Appointment linking that Patient + Doctor
5. Add a Bill and a Prescription linked to that Appointment

That confirms all the relationships in Module 2 are working correctly.

## Project structure

```
hospital_management_system/
├── manage.py
├── requirements.txt
├── db.sqlite3            (created after you run migrate)
├── hms_project/           # project settings & root URLs
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/                   # public site app (Home, About, Services, Appointment info)
│   ├── models.py            (empty - see hospital/models.py instead)
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── templates/core/
│   │   ├── base.html        (shared navbar + footer)
│   │   ├── home.html
│   │   ├── about.html
│   │   ├── services.html
│   │   └── appointment.html
│   └── static/core/
│       ├── css/base.css
│       ├── js/script.js
│       └── images/          (put your hospital/doctor photos here)
└── hospital/               # MODULE 2: core data models
    ├── models.py            (Department, Doctor, Patient, Appointment, Bill, Prescription)
    ├── admin.py             (registers all models for the Django admin panel)
    ├── views.py             (empty for now - used from Module 4 onward)
    └── migrations/

accounts/                   # MODULE 3: authentication
    ├── forms.py             (PatientRegisterForm)
    ├── views.py              (register, login, admin login, logout, admin placeholder)
    ├── urls.py
    └── templates/accounts/
        ├── register.html
        ├── login.html
        ├── admin_login.html
        ├── password_reset*.html  (forgot password flow)
        └── dashboard_placeholder.html  (temporary - admin only now)

patientportal/              # MODULE 4: patient dashboard, booking, records, billing
    ├── forms.py              (AppointmentForm, RescheduleForm, PatientProfileForm)
    ├── views.py              (dashboard, doctors, booking, history, records, billing, profile)
    ├── urls.py
    └── templates/patientportal/
        ├── portal_base.html   (shared sidebar layout)
        ├── dashboard.html
        ├── doctor_list.html
        ├── book_appointment.html
        ├── appointment_history.html
        ├── reschedule_appointment.html
        ├── medical_records.html
        ├── billing_history.html
        └── profile.html

adminpanel/                  # MODULE 5: admin dashboard & management
    ├── decorators.py          (@staff_required)
    ├── forms.py                (Department/Doctor/Patient/Appointment/Bill/Prescription/Profile forms)
    ├── views.py                (dashboard, full CRUD, approve/reject, calendar, reports)
    ├── urls.py
    ├── templatetags/adminpanel_extras.py  (get_item filter, used by the calendar page)
    └── templates/adminpanel/
        ├── admin_base.html     (shared dark sidebar layout)
        ├── dashboard.html      (stat cards + Chart.js)
        ├── patient_list.html / patient_form.html
        ├── doctor_list.html / doctor_form.html
        ├── department_list.html / department_form.html
        ├── appointment_list.html / appointment_form.html / appointment_calendar.html
        ├── bill_list.html / bill_form.html
        ├── prescription_form.html
        ├── reports.html
        ├── profile.html / change_password.html
        └── confirm_delete.html (shared by all "Delete" actions)
```

## About the images

Your original project referenced `image/hospital.jpeg`, `image/doctor1.jpeg`,
etc., but those image files weren't included in what you shared with me, so
the pages currently use icon avatars instead of photos. Drop your real
images into `core/static/core/images/` and I'll wire them back into the
templates in the next pass if you'd like.

## Module 2: Database models

Added a new app, `hospital`, containing the six core models:

- **Department** - name + description
- **Doctor** - linked to a Department, includes specialization, experience, fee, availability
- **Patient** - linked one-to-one with Django's built-in `User` model (login comes in Module 3); `patient_id` is **auto-generated** the first time a patient is saved (e.g. `PAT0001`, `PAT0002`, ...) via a `save()` override
- **Appointment** - links a Patient + Doctor with a date/time and a status (pending/approved/rejected/rescheduled/completed/cancelled)
- **Bill** - one-to-one with an Appointment, tracks amount + payment status
- **Prescription** - one-to-one with an Appointment, holds the medicines/notes text

All six are registered in `hospital/admin.py` with sensible `list_display`,
`search_fields`, and `list_filter` so you can create test data through
Django's built-in admin panel right away, without waiting for Module 5's
custom UI.

**Why `user` on Patient is optional (`null=True`) for now:** Module 3 hasn't
been built yet, so there's no registration flow creating that link. Once
Module 3 lands, every new Patient will always have a `user` attached; this
field will likely be tightened to required at that point.

## Module 3: Authentication

Added a new app, `accounts`, handling:

- **Patient registration** (`/accounts/register/`) - one form creates both a
  Django `User` (username/password, for login) and a linked `Patient`
  profile (full name, age, gender, phone, address, blood group) from
  Module 2, in a single submit.
- **Patient login** (`/accounts/login/`) - built on Django's own
  `LoginView`, just with our template and theme.
- **Forgot password** (`/accounts/password-reset/`) - built on Django's
  own password-reset views. No real email server needed for development:
  we use the **console email backend**, so the reset link is printed to
  your terminal (wherever `runserver` is running) instead of being emailed.
- **Admin login** (`/accounts/admin-login/`) - a separate login page.
  Even with a correct username/password, it only lets the user in if
  their account has `is_staff=True` - anyone else sees "This account
  does not have admin access."
- **Logout** (`/accounts/logout/`) - sends the user back to the homepage.

We deliberately reused Django's built-in `User` model and built-in auth
views (`LoginView`, `LogoutView`, `PasswordResetView`, etc.) instead of
writing custom session/password code - this is the standard, secure,
recommended way to do auth in Django, and much easier to explain in an
interview than a hand-rolled version.

**Temporary placeholder dashboards:** after logging in, patients land on
`/accounts/dashboard/` and admins on `/accounts/admin-dashboard/`. These
are intentionally bare-bones right now - they just confirm the login
worked and point out that the *real* dashboards arrive in Module 4
(Patient Module) and Module 5 (Admin Module).

### How to test Module 3
1. Run the server, go to `/accounts/register/`, and create a patient account.
   You'll be logged in immediately and land on the placeholder patient dashboard.
2. Check `/admin/` (using your superuser) - you'll see a new `User` and a
   new `Patient` row, correctly linked.
3. Log out, then try `/accounts/admin-login/` using your **superuser**
   credentials - you'll land on the placeholder admin dashboard.
4. Try `/accounts/admin-login/` using your **patient** account's
   credentials instead - you should see "This account does not have
   admin access."
5. Try "Forgot password" from the login page, then check your terminal -
   you'll see the full reset email printed there, including the working link.

## Module 4: Patient Module

Added a new app, `patientportal` (all views require login), plus a small
upgrade to Module 1's public pages.

**Public site upgrade:** `core/views.py` now pulls doctors from the real
`Doctor` model added in Module 2, instead of a hardcoded list (falling
back to a short static list only if the database is still empty - e.g.
right after a fresh install). A **Contact page** was also added, matching
your original requirements list.

**Patient portal** (`/patient/...`), with a sidebar layout:
- **Dashboard** - stat cards (total appointments, prescriptions, unpaid
  bills), the next upcoming appointment, and a recent-activity table.
- **Doctors** - list + live search (by name, specialization, or department)
  of available doctors, each with a "Book Appointment" shortcut.
- **Book Appointment** - a real form (not a preview like Module 1's) that
  saves an `Appointment` row with `status='pending'`, tied to the logged-in
  patient. Can't pick a date in the past.
- **My Appointments** - history table with Cancel and Reschedule actions.
  Cancelling asks for confirmation and sets status to `cancelled`.
  Rescheduling updates the date/time and resets status to `pending` so
  the Admin can re-approve it. Both are blocked once an appointment is
  `completed`, `cancelled`, or `rejected`.
- **Medical Records** - lists all `Prescription` rows tied to the
  patient's appointments.
- **Billing** - lists all `Bill` rows tied to the patient's appointments,
  with a paid/unpaid badge.
- **Profile** - edit personal details (Patient ID itself can't be changed).

**Security note worth remembering for interviews:** every view here
filters by `request.user.patient_profile` (or checks `patient=patient`
on `get_object_or_404`), so a patient can only ever see or modify their
*own* data - there's no way to view another patient's records just by
guessing a URL/ID.

Booked appointments, prescriptions and bills won't have real data to show
until an Admin (via `/admin/` for now) creates some - that's expected;
Module 5 replaces `/admin/` with our own Admin Module UI, working off the
same tables.

### How to test Module 4
1. Log in as a patient (or register a new one).
2. Go to **Doctors**, search for a specialization, and click **Book Appointment**.
3. Submit the booking form - you'll land on **My Appointments** with a
   "Pending" badge.
4. Try **Reschedule** and **Cancel** from that page.
5. In `/admin/`, manually add a `Bill` and a `Prescription` linked to that
   appointment, then check the **Billing** and **Medical Records** pages
   update accordingly.
6. Go to **Profile** and update your phone number or address.

## Module 5: Admin Module

Added a new app, `adminpanel` - every view is wrapped with a `@staff_required`
decorator (see `adminpanel/decorators.py`), so only accounts with
`is_staff=True` can reach any of it. Non-staff users are redirected to
the Admin login page from Module 3.

- **Dashboard** - stat cards (Total Patients, Doctors, Appointments,
  Revenue), a doughnut chart of appointments by status, a line chart of
  revenue over the last 6 months (both via **Chart.js**, loaded from a
  CDN), Today's Appointments, and Recent Activity.
- **Patient Management** - list + search, add/edit/delete. (Patients
  added here won't have a login account - that's for walk-in patients
  the front desk registers directly; patients who self-register in
  Module 3 already appear here too.)
- **Doctor Management** - list + search, add/edit/delete, with
  specialization, department, experience, fee, and an "available"
  toggle that controls whether they show up for patients to book.
- **Appointment Management** - list with search + status filter,
  one-click **Approve**/**Reject** for pending requests, a full **Edit**
  form to reschedule/change doctor/change status, plus shortcuts to add
  a **Prescription** or **Bill** for that appointment.
- **Calendar View** - a month-grid calendar (built with Python's
  built-in `calendar` module - no extra JS calendar library needed)
  showing each day's appointments, with prev/next month navigation.
- **Department Management** - list, add/edit/delete.
- **Billing Management** - list, add/edit/delete, paid/unpaid status.
- **Reports Dashboard** - appointments-per-doctor and
  appointments-per-department charts, plus revenue/pending-payment totals.
- **Admin Profile** - edit name/email.
- **Change Password** - built on Django's own `PasswordChangeView` (secure,
  battle-tested - we didn't write our own password-hashing code).

**Why Prescriptions/Bills are reached from the Appointments page instead
of their own top-level menu:** both only make sense in the context of a
specific appointment (a prescription without a linked visit doesn't mean
much), so they're one click away from that appointment's row instead of
being separate, disconnected sections.

### How to test Module 5
1. Log in via `/accounts/admin-login/` with your superuser account.
2. Add a Department, then a Doctor in that department.
3. As a patient (or from `/patient/`), book an appointment with that doctor.
4. Back in the Admin panel's **Appointments** page, **Approve** it, then
   click **Add Bill** and **Prescription** for it.
5. Check the patient's **Billing**/**Medical Records** pages (Module 4)
   now show that data.
6. Visit **Calendar** and confirm the appointment appears on the right day.
7. Visit **Reports** and the **Dashboard** and confirm the charts reflect
   your test data.
8. Try **Change Password** and log in again with the new one.

## Module 6: Extra Features (final module)

This module adds the remaining "interesting features" on top of the
working system from Modules 1-5, using only Django built-ins plus two
small, well-known libraries (`qrcode`, `reportlab` - both added to
`requirements.txt`).

- **QR Code for Patient ID** - generated on the fly (nothing saved to
  disk) and shown on the patient's **Profile** page. Encodes the
  patient's ID for quick front-desk check-in.
- **PDF Prescription Download** - a "Download PDF" link on each entry in
  **Medical Records**, built with ReportLab (hospital header, patient/
  doctor/date table, medicines, notes).
- **PDF Invoice Download** - a "PDF" link on each row in **Billing
  History**, same approach, styled as a simple invoice with an amount
  table and payment status.
- **BMI Calculator** - a public page (`/bmi-calculator/`, linked from the
  site footer and the patient dashboard) - pure JavaScript, no server
  round-trip, with the standard WHO BMI categories.
- **Health Tip of the Day** - now genuinely changes daily (picks from a
  list based on the day of the year), instead of always showing the
  same static tip from Module 1.
- **Emergency Contact Information** - a highlighted emergency helpline
  card at the top of the patient dashboard, and an Emergency card on
  the public Contact page (Module 4).
- **Recent Activity Timeline** - the "Recent Activity" section on both
  the Patient dashboard and Admin dashboard is now a vertical timeline
  instead of a plain table.
- **Pagination** - added (via Django's built-in `Paginator` - no extra
  package needed) to every list that could grow large: Doctors and
  Appointments in the patient portal; Patients, Doctors, Appointments,
  and Bills in the Admin Module.
- **Loading Screen** - a brief spinner overlay while the page loads,
  fading out automatically (see `#loadingScreen` in `base.html` /
  `script.js`).

Dark/Light mode, Dashboard charts, Search & Filters, Toast Notifications,
the animated sidebar, responsive design, and the card/table/form styling
were already built in earlier modules and needed no further work here.

### How to test Module 6
1. `pip install -r requirements.txt` again to pick up `qrcode` and `reportlab`.
2. Go to **Profile** (patient side) and confirm the QR code image loads.
3. Download a prescription and an invoice PDF and open them.
4. Visit `/bmi-calculator/` (footer link) and try a calculation.
5. Reload the homepage a few times across different days (or temporarily
   change your system date) to see the health tip change.
6. Add 10+ patients/doctors/appointments/bills via the Admin Module and
   confirm pagination controls appear at the bottom of each list.

## Project status: all 6 modules complete ✅

- [x] Module 1: Project setup & public site
- [x] Module 2: Database models
- [x] Module 3: Authentication
- [x] Module 4: Patient module
- [x] Module 5: Admin module
- [x] Module 6: Extra features

This is now a complete, working Hospital Management System suitable for
GitHub, LinkedIn, college submission, and walking through in a
placement interview. A good next step, if you want one, is deploying it
(e.g. Render/Railway/PythonAnywhere) so you have a live link to share -
happy to help with that whenever you're ready.
