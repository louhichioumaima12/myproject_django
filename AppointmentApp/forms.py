from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    appointment_date = forms.DateTimeField(
        input_formats=['%Y-%m-%dT%H:%M'],
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local'},
            format='%Y-%m-%dT%H:%M'
        )
    )

    class Meta:
        model = Appointment
        fields = ['appointment_date', 'reason']
        labels = {
            'appointment_date': 'Date du rdv',
            'reason': 'Raison/Motif'
        }
        widgets = {'reason': forms.Textarea(attrs={'rows': 3})}


class AppointmentCreateForm(forms.ModelForm):
    appointment_date = forms.DateTimeField(
        input_formats=['%Y-%m-%dT%H:%M'],
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local'},
            format='%Y-%m-%dT%H:%M'
        )
    )

    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'reason']
        widgets = {'reason': forms.Textarea(attrs={'rows': 3})}