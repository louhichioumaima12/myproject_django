
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone

from AccountApp.models import Doctor, Patient


class Appointment(models.Model):

    # Les choix du statut
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    # Description du rendez-vous
    reason = models.TextField()

    # Ordonnance facultative au format PDF
    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/',
        validators=[
            FileExtensionValidator(
                allowed_extensions=['pdf']
            )
        ]
    )

    # Statut
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    # Durée
    duration_minutes = models.PositiveIntegerField(
        default=30
    )

    # Date du rendez-vous
    appointment_date = models.DateTimeField()

    # Dates automatiques
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Relation avec Doctor
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    # Relation avec Patient
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    # Validation de la date
    def clean(self):
        super().clean()

        if not self.appointment_date:
            return

        date_modified = self._state.adding

        if not self._state.adding:
            old_appointment = Appointment.objects.get(pk=self.pk)

            date_modified = (
                old_appointment.appointment_date
                != self.appointment_date
            )

        if date_modified and self.appointment_date <= timezone.now():
            raise ValidationError({
                'appointment_date':
                "La date du rendez-vous doit être supérieure à la date actuelle."
            })

    # Configuration
    class Meta:

        ordering = ['-appointment_date']

        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_date',
                violation_error_message=
                "Ce docteur possède déjà un rendez-vous à cette date."
            )
        ]

    def __str__(self):
        appointment_date = self.appointment_date
        if timezone.is_aware(appointment_date):
            appointment_date = timezone.localtime(appointment_date)
        return (
            f"{self.patient} avec {self.doctor} "
            f"le {appointment_date.strftime('%d/%m/%Y %H:%M')}"
        )
