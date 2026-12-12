from django import forms
from .models import FoodDonation


class FoodDonationForm(forms.ModelForm):
    class Meta:
        model = FoodDonation
        fields = [
            "title",
            "description",
            "category",
            "quantity",
            "expiry_date",
            "pickup_location",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "category": forms.Select(attrs={"class": "form-control"}),
            "quantity": forms.NumberInput(attrs={"class": "form-control", "min": "1"}),
            "expiry_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "pickup_location": forms.TextInput(attrs={"class": "form-control"}),
        }