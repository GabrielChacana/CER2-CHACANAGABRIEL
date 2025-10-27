from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django import forms
from django.contrib.auth.models import User



class CustomLoginForm(AuthenticationForm):
   
    username = forms.CharField(
        label='Nombre de Usuario',
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Tu Nombre de Usuario'
        })
    )

    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Tu Contraseña'
        })
    )


class CustomRegistrationForm(UserCreationForm):
    

    password1 = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Crea una contraseña'
        })
    )

    
    password2 = forms.CharField(
        label="Confirmar contraseña",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Vuelve a escribir la contraseña'
        })
    )

    class Meta:
        model = User 
        fields = ("username",) 

    
    def __init__(self, *args, **kwargs):
        
        super().__init__(*args, **kwargs)
        
        
        self.fields['username'].label = "Nombre de usuario"
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Elige un nombre de usuario'
        })