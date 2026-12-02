
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator, MinLengthValidator


# Validation de la date de naissance
def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(
            "La date de naissance ne peut pas être dans le futur."
        )


# Modèle User personnalisé
class User(AbstractUser):
    pass


# Modèle Specialty
class Specialty(models.Model):
    name = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Specialty"
        verbose_name_plural = "Specialties"

    def __str__(self):
        return self.name


# Modèle Doctor
class Doctor(User):

    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[
            MinLengthValidator(6)
        ]
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir exactement 8 chiffres."
            )
        ]
    )

    specialties = models.ManyToManyField(
        Specialty,
        related_name='doctors'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"


# Modèle Patient
class Patient(User):

    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le CIN doit contenir exactement 8 chiffres."
            )
        ]
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir exactement 8 chiffres."
            )
        ]
    )

    birth_date = models.DateField(
        validators=[validate_past_date]
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
