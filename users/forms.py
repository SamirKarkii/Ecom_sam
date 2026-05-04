from django import forms
from allauth.account.forms import SignupForm
from .models import CustomUser

class CustomSignupForm(SignupForm):
    def save(self, request):
        # Save the standard allauth user
        user = super(CustomSignupForm, self).save(request)
        # Ensure our CustomUser fields are set
        user.is_customer = True
        user.save()
        return user