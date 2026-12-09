
from django.contrib import admin
from django.utils import timezone
from datetime import timedelta

from .models import Appointment


# Filtre personnalisé par date
class DateRangeFilter(admin.SimpleListFilter):

    title = "Date du rendez-vous"
    parameter_name = "date_filter"

    def lookups(self, request, model_admin):
        return [
            ('today', 'Aujourd’hui'),
            ('week', 'Cette semaine'),
            ('upcoming', 'À venir'),
        ]

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)

        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())

        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(
                appointment_date__date__range=(start, end)
            )

        return queryset


@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


@admin.action(description="Annuler les rendez-vous sélectionnés")
def cancelled_appointment(modeladmin, request, queryset):
    queryset.update(status='CANCELLED')


class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 1
    fields = (
        'doctor',
        'appointment_date',
        'duration_minutes',
        'status',
        'reason',
        'prescription',
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirmed_appointment, cancelled_appointment]

    list_display = (
        "appointment_date",
        "doctor",
        "patient",
        "duration_minutes",
        "status",
    )
    list_filter = (
        "status",
        "doctor",
        DateRangeFilter,
    )
    search_fields = (
        "patient__last_name",
        "patient__national_id",
        "doctor__last_name",
        "doctor__license_number",
    )
    ordering = ("-appointment_date",)
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {
            "fields": ("appointment_date", "duration_minutes", "status")
        }),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
    readonly_fields = ("created_at", "updated_at")
