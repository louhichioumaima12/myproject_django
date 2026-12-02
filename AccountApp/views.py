from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Specialty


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


def detailsSpeciality(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
        liste_doc = specialty.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("speciality not found")
    return render(
        request,
        "accounts/detail_speciality.html",
        {"spec": specialty, "liste": liste_doc},
    )
