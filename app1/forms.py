from django import forms
from .models import Person
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter full name'}),
            'father_name': forms.TextInput(attrs={'placeholder': 'Enter father\'s name'}),
            'mother_name': forms.TextInput(attrs={'placeholder': 'Enter mother\'s name'}),
            'gender': forms.Select(attrs={'placeholder': 'Select gender'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'placeholder': 'YYYY-MM-DD'}),
            'age': forms.NumberInput(attrs={'placeholder': 'Enter age'}),
            'phone_number': forms.TextInput(attrs={'placeholder': 'Enter phone number'}),
            'village': forms.TextInput(attrs={'placeholder': 'Enter village'}),
            'city': forms.TextInput(attrs={'placeholder': 'Enter city'}),
            'state': forms.TextInput(attrs={'placeholder': 'Enter state'}),
            'pincode': forms.TextInput(attrs={'placeholder': 'Enter pincode'}),
            'country': forms.TextInput(attrs={'placeholder': 'Enter country'}),
            'address': forms.Textarea(attrs={'placeholder': 'Enter full address'}),
            'photo': forms.ClearableFileInput(attrs={'placeholder': 'Upload photo'}),
        }

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'Enter email'})
    )
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter username'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter email'}),
            'password1': forms.PasswordInput(attrs={'placeholder': 'Enter password'}),
            'password2': forms.PasswordInput(attrs={'placeholder': 'Confirm password'}),
        }
class UserLoginForm(AuthenticationForm):
    username = forms.CharField(
        max_length=254,
        widget=forms.TextInput(attrs={'placeholder': 'Enter username'})
    )
    password = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'})
    )
    
    class Meta:
        model = User
        fields = ('username', 'password')