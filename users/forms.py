from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    """Form for creating new users."""
    
    class Meta:
        model = CustomUser
        fields = ('email', 'username', 'first_name', 'last_name')


class CustomUserChangeForm(UserChangeForm):
    """Form for updating users."""
    
    class Meta:
        model = CustomUser
        fields = ('email', 'username', 'first_name', 'last_name')


class ProfileUpdateForm(forms.ModelForm):
    """Form for users to update their profile."""
    
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'phone_number', 'company', 'avatar', 'bio']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'company': forms.TextInput(attrs={'class': 'form-control'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }