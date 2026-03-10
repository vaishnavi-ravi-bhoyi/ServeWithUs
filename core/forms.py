from django import forms
from .models import Volunteer

class VolunteerForm(forms.ModelForm):
    class Meta:
        model = Volunteer
        fields = [
            'name',
            'email',
            'phone_number',
            'dob',
            'gender',
            'occupation',
            'district',
            'password'
        ]
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'password': forms.PasswordInput(),
        }
