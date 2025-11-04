# mainapp/forms.py

from django.contrib.auth.forms import UserCreationForm
from .models import User 

class UserRegisterForm(UserCreationForm):
    class Meta:
        
        model = User
        
        fields = ['username', 'email', 'first_name', 'last_name']


from django import forms
from .models.pet import Pet
from .models.request import Request


class ReportPetForm(forms.Form):
    pet_type = forms.CharField(max_length=50, required=True, label='Pet Type')
    breed = forms.CharField(max_length=100, required=True, label='Breed')
    color = forms.CharField(max_length=50, required=False, label='Color')
    location = forms.CharField(max_length=255, required=True, label='Location')
    description = forms.CharField(widget=forms.Textarea, required=False, label='Description')
    image = forms.ImageField(required=False, label='Photo')
    request_type = forms.ChoiceField(choices=Request._meta.get_field('request_type').choices, label='Report Type')
