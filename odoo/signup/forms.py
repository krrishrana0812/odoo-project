from django import forms
from django_countries.fields import CountryField
from.models import Profile
class SignupForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    country = CountryField().formfield()