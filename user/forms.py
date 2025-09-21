from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    username = forms.CharField(widget=forms.TextInput(attrs={'class':'border-2 border-gray'}))
    email = forms.CharField(widget=forms.EmailInput(attrs={'class':'border-2 border-gray'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'border-2 border-gray'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'border-2 border-gray'}))

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class':'w-full h-8 p-4'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'w-full h-8 p-4'}))
