from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),

    # AUTH
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Doctors
    path('doctors/', views.doctor_list, name="doctor_list"),
    path('add-doctor/', views.add_doctor, name="add_doctor"),
    path('edit-doctor/<int:id>/', views.edit_doctor, name="edit_doctor"),
    path('delete-doctor/<int:id>/', views.delete_doctor, name="delete_doctor"),

    # Patients
    path('patients/', views.patient_list, name="patient_list"),
    path('add-patient/', views.add_patient, name="add_patient"),
    path('edit-patient/<int:id>/', views.edit_patient, name="edit_patient"),
    path('delete-patient/<int:id>/', views.delete_patient, name="delete_patient"),
]
