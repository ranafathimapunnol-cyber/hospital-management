from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor, Patient
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect("login")


# ---------------- HOME ----------------
@login_required
def home(request):
    return render(request, "home.html")


# ---------------- LIST ----------------
@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, "card_list.html", {
        "items": doctors,
        "title": "Doctors List",
        "type": "doctor"
    })


@login_required
def patient_list(request):
    patients = Patient.objects.select_related("doctor")
    return render(request, "card_list.html", {
        "items": patients,
        "title": "Patients List",
        "type": "patient"
    })


# ---------------- ADD DOCTOR ----------------
@login_required
def add_doctor(request):
    if request.method == "POST":
        Doctor.objects.create(
            name=request.POST.get("name"),
            specialization=request.POST.get("specialization")
        )
        return redirect("doctor_list")

    return render(request, "form.html", {
        "form_title": "Add Doctor",
        "fields": [
            {"name": "name", "label": "Doctor Name", "type": "text"},
            {"name": "specialization", "label": "Specialization", "type": "text"},
        ]
    })


# ---------------- ADD PATIENT ----------------
@login_required
def add_patient(request):
    doctors = Doctor.objects.all()

    if request.method == "POST":
        doctor_id = request.POST.get("doctor")

        Patient.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age"),
            disease=request.POST.get("disease"),
            doctor=Doctor.objects.get(id=doctor_id) if doctor_id else None
        )
        return redirect("patient_list")

    return render(request, "form.html", {
        "form_title": "Add Patient",
        "fields": [
            {"name": "name", "label": "Patient Name", "type": "text"},
            {"name": "age", "label": "Age", "type": "number"},
            {"name": "disease", "label": "Disease", "type": "text"},
            {"name": "doctor", "label": "Doctor",
             "type": "select", "options": doctors},
        ]
    })


# ---------------- DELETE ----------------
@login_required
def delete_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    doctor.delete()
    return redirect("doctor_list")


@login_required
def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)
    patient.delete()
    return redirect("patient_list")
# ---------------- EDIT DOCTOR ----------------


@login_required
def edit_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)

    if request.method == "POST":
        doctor.name = request.POST.get("name")
        doctor.specialization = request.POST.get("specialization")
        doctor.save()
        return redirect("doctor_list")

    return render(request, "form.html", {
        "form_title": "Edit Doctor",
        "fields": [
            {"name": "name", "label": "Doctor Name",
                "type": "text", "value": doctor.name},
            {"name": "specialization", "label": "Specialization",
                "type": "text", "value": doctor.specialization},
        ]
    })


# ---------------- EDIT PATIENT ----------------
@login_required
def edit_patient(request, id):
    patient = get_object_or_404(Patient, id=id)
    doctors = Doctor.objects.all()

    if request.method == "POST":
        doctor_id = request.POST.get("doctor")

        patient.name = request.POST.get("name")
        patient.age = request.POST.get("age")
        patient.disease = request.POST.get("disease")
        patient.doctor = Doctor.objects.get(
            id=doctor_id) if doctor_id else None
        patient.save()

        return redirect("patient_list")

    return render(request, "form.html", {
        "form_title": "Edit Patient",
        "fields": [
            {"name": "name", "label": "Patient Name",
                "type": "text", "value": patient.name},
            {"name": "age", "label": "Age", "type": "number", "value": patient.age},
            {"name": "disease", "label": "Disease",
                "type": "text", "value": patient.disease},
            {"name": "doctor", "label": "Doctor", "type": "select", "options": doctors,
             "selected": patient.doctor.id if patient.doctor else ""},
        ]
    })
