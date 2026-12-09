from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Patient


class PatientCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'national_id',
            'phone',
            'birth_date',
        )
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }
