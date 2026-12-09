from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .views import (
    AddSpecialityView,
    ListSpecialitiesView,
    ListMedecin,
    detailsSpeciality,
    home,
    ListPatientView,
    CreatePatientView,
    DeletePatientView,
    MesRdv,
    UpdateRdvView,
    DeleteRdv,
    cancel_rdv,
    redirect_patient_rdv_update,
)

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('specialities/', ListSpecialitiesView.as_view(), name='listSpecialities'),
    path('speciality/<int:id>/', detailsSpeciality, name='detailsSpeciality'),
    path('specialities/create/', AddSpecialityView.as_view(), name='createSpecialities'),
    path('speciality/create/', AddSpecialityView.as_view(), name='createSpecialityLegacy'),
    path('medecins/', ListMedecin.as_view(), name='listMedecins'),
    path('patients/',ListPatientView.as_view(), name='listPatients'),
    path('patients/create/', CreatePatientView.as_view(), name='createPatient'),
    path('patients/<int:pk>/delete/', DeletePatientView.as_view(), name='deletePatient'),
    path(
        'patients/<int:patient_id>/rendezvous/',
        MesRdv.as_view(),
        name='mes_rdv'
    ),
    path(
        'patients/<int:patient_id>/rendezvous/update/',
        redirect_patient_rdv_update,
        name='updateRDVLegacy'
    ),
    path(
        'patients/<int:patient_id>/rendezvous/<int:pk>/cancel/',
        cancel_rdv,
        name='cancel_rdv'
    ),
    path(
        'patients/<int:patient_id>/rendezvous/<int:pk>/update/',
        UpdateRdvView.as_view(),
        name='updateRDVByPatient'
    ),
    path(
        'patients/<int:patient_id>/rendezvous/<int:pk>/delete/',
        DeleteRdv.as_view(),
        name='deleteRDVByPatient'
    ),
    path(
        'login/',
        LoginView.as_view(template_name='accounts/login_forms.html'),
        name='login'
    ),
    path('logout/', LogoutView.as_view(), name='logout'),
]