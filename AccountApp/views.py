
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy, reverse
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .models import Doctor, Patient, Specialty
from .forms import PatientCreationForm
from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm


def home(request, name):
    return HttpResponse(f"hello {name}!!")


class ListSpecialitiesView(ListView):
    model = Specialty
    template_name = "accounts/liste.html"
    context_object_name = "specialities"


class AddSpecialityView(CreateView):
    model = Specialty
    template_name = "accounts/form.html"
    fields = ["name"]
    success_url = reverse_lazy("listSpecialities")


class ListMedecin(ListView):
    model = Doctor
    template_name = "accounts/liste_medecins.html"
    context_object_name = "medecins"


def detailsSpeciality(request, id):
    specialty = get_object_or_404(Specialty, pk=id)
    liste_doc = specialty.doctors.all()

    return render(
        request,
        "accounts/detail_speciality.html",
        {"spec": specialty, "liste": liste_doc},
    )


class ListPatientView(ListView):
    model = Patient
    template_name = "accounts/liste_patient.html"
    context_object_name = "patients"


class CreatePatientView(CreateView):
    model = Patient
    form_class = PatientCreationForm
    template_name = 'accounts/patient_form.html'
    success_url = reverse_lazy('listPatients')


class DeletePatientView(DeleteView):
    model = Patient
    template_name = 'accounts/confirm_patient_delete.html'
    success_url = reverse_lazy('listPatients')


class MesRdv(ListView):
    model = Appointment
    template_name = "accounts/rendezVouByPatient.html"
    context_object_name = "rdvs"

    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient,
            pk=self.kwargs['patient_id']
        )

        return Appointment.objects.filter(
            patient=self.patient
        ).select_related('doctor').order_by('appointment_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


class UpdateRdvView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'

    def get_queryset(self):
        return Appointment.objects.filter(
            patient_id=self.kwargs['patient_id'],
            status=Appointment.Status.PENDING,
        )

    def get_success_url(self):
        return reverse(
            'mes_rdv',
            args=[self.object.patient_id]
        )


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'

    def get_queryset(self):
        return Appointment.objects.filter(
            patient_id=self.kwargs['patient_id']
        )

    def get_success_url(self):
        return reverse_lazy('listPatients')


@require_POST
def cancel_rdv(request, patient_id, pk):
    appointment = get_object_or_404(
        Appointment,
        pk=pk,
        patient_id=patient_id,
        status=Appointment.Status.PENDING,
    )
    appointment.status = Appointment.Status.CANCELLED
    appointment.save(update_fields=['status', 'updated_at'])
    return redirect('mes_rdv', patient_id=patient_id)


def redirect_patient_rdv_update(request, patient_id):
    get_object_or_404(Patient, pk=patient_id)
    return redirect('mes_rdv', patient_id=patient_id)