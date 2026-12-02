
from django.contrib import admin
from .models import Appointment
from django.utils import timezone
from datetime import timedelta


# Filtre personnalisé par date
class DateAppointmentFilter(admin.SimpleListFilter):

    title = "Date du rendez-vous"
    parameter_name = "date_filter"

    # Les choix du filtre
    def lookups(self, request, model_admin):
        return [
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('week', 'This Week'),
        ]

    # Logique du filtrage
    def queryset(self, request, queryset):

        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(
                appointment_date__date=today
            )

        if self.value() == 'upcoming':
            return queryset.filter(
                appointment_date__gt=timezone.now()
            )

        if self.value() == 'week':

            start = today - timedelta(days=today.weekday())

            end = start + timedelta(days=6)

            return queryset.filter(
                appointment_date__date__range=(start, end)
            )

        return queryset


# Action pour confirmer les rendez-vous
@admin.action(description="Make them confirmed")
def confirmed_appointment(modeladmin, request, queryset):

    queryset.update(status='CONFIRMED')


# Administration Appointment
@admin.register(Appointment)
class appointmentAdminPers(admin.ModelAdmin):

    actions = [confirmed_appointment]

    list_display = (
        "reason",
        "status",
        "duration_minutes",
        "appointment_date",
    )

    # Filtres personnalisés et classiques
    list_filter = (
        "status",
        DateAppointmentFilter,
    )

    list_editable = ("status",)

    search_fields = (
        "reason",
        "status",
    )

    ordering = ("-appointment_date",)

    fieldsets = (

        ("Description", {
            "fields": (
                "reason",
                "status",
                "prescription",
            )
        }),

        ("Date + Duration", {
            "fields": (
                "appointment_date",
                "duration_minutes",
            )
        }),

        ("Patients / Doctors", {
            "fields": (
                "doctor",
                "patient",
            )
        }),

        ("Planification", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )
