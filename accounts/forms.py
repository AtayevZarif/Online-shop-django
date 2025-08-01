from django import forms
from .models import Account

class RegisterForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ["username", "password", "email", "first_name", "last_name"]


class LoginForm(forms.Form):
    username = forms.CharField(label="Enter Username", max_length=50, widget=forms.TextInput())
    password = forms.CharField(label="Enter Password", max_length=50, widget=forms.PasswordInput())
