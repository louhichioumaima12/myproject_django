from django.urls import path

from .views import (
    AppointmentDetailView,
    AppointmentListView,
    PrendreRdv,
)

urlpatterns = [
    path('', AppointmentListView.as_view(), name='appointment_list'),
    path('detail/<int:pk>/', AppointmentDetailView.as_view(), name='appointment_detail'),
    path('<int:patient_id>/nouveau/', PrendreRdv.as_view(), name='prendre_rdv'),
]
