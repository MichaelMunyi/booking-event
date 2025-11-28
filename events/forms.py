from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'event_type',
            'venue',
            'tent',
            'decoration',
            'event_date',
            'customer_name',
            'customer_email',
            'customer_phone',
            'number_of_guests'
        ]
        widgets = {
            'event_type': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Event Type'}),
            'venue': forms.Select(attrs={'class': 'form-select'}),
            'tent': forms.Select(attrs={'class': 'form-select'}),
            'decoration': forms.Select(attrs={'class': 'form-select'}),
            'event_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'customer_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your Name'}),
            'customer_email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Your Email'}),
            'customer_phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your Phone'}),
            'number_of_guests': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Number of Guests'}),
        }
