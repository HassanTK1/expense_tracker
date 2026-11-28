from datetime import date

from django.forms import ModelForm
from django import forms
from .models import Expense
from django.utils import timezone


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['category', 'store', 'amount', 'date', 'description']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'})}

    def clean_date(self):
        date = self.cleaned_data['date']
        if date > timezone.localdate():
            raise forms.ValidationError('The date cannot be in the future.')
        return date