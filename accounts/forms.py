from django.contrib.auth.forms import UserCreationForm
from .models import User
from django import forms 

class SignUpForm(UserCreationForm):
    email =forms.EmailField(required=True)
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username","email")
        