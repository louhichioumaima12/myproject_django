from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.models import Patient
from .forms import AppointmentCreateForm
from .models import Appointment


def home(_request):
    return HttpResponse("hello world!!")


class AppointmentListView(ListView):
    model = Appointment
    template_name = 'appointments/list.html'
    context_object_name = 'rdvs'


class AppointmentDetailView(DetailView):
    model = Appointment
    template_name = 'appointments/detail.html'
    context_object_name = 'rdv'


class PrendreRdv(CreateView):
    model = Appointment
    form_class = AppointmentCreateForm
    template_name = 'appointments/form.html'

    def form_valid(self, form):
        form.instance.patient = get_object_or_404(
            Patient,
            pk=self.kwargs['patient_id']
        )
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('appointment_detail', kwargs={'pk': self.object.pk})