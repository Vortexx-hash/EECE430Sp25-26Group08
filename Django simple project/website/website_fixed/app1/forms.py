from django import forms
from django.forms import ModelForm

from .models import VoleyPlayerLlist


class CreatePlayerForm(ModelForm):
    class Meta:
        model = VoleyPlayerLlist
        fields = ["name", "dateJoined", "position", "salaryPayment", "contactPerson"]
        labels = {
            "name": "Player Name",
            "dateJoined": "Date Joined",
            "position": "Position",
            "salaryPayment": "Salary / Payment",
            "contactPerson": "Contact Person",
        }
        widgets = {
            "dateJoined": forms.DateInput(attrs={"type": "date"}),
            "salaryPayment": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }
