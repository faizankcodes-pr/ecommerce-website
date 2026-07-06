"""
Django Forms
============
Forms handle displaying <form> HTML and validating submitted data.
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Order


class RegisterForm(UserCreationForm):
    """
    Extends Django's built-in UserCreationForm.
    This automatically gives us username + password + password confirmation,
    with built-in password validation (length, similarity, common passwords).
    We add an email field on top of that.
    """
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class CheckoutForm(forms.ModelForm):
    """Form shown on the checkout page to collect shipping details."""
    class Meta:
        model = Order
        fields = ['full_name', 'address', 'city', 'phone']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Full name'}),
            'address': forms.TextInput(attrs={'placeholder': 'Street address'}),
            'city': forms.TextInput(attrs={'placeholder': 'City'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone number'}),
        }
