from django import forms
from .models import *
# day 6
from django.contrib.auth.models import User # this is for register form (django form)


# day 6 [register form]
class RegisterForm(forms.ModelForm):
    class Meta:
        model = User # User model is built-in Django model for user authentication
        fields = ['username', 'email', 'password', 'is_staff', ] # Fields to be included in the form