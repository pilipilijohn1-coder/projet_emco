from django import forms

from .models import Contact, Realisation, RealisationImage, Service


class ContactForm(forms.ModelForm):

    class Meta:

        model = Contact

        fields = [
            'nom',
            'email',
            'telephone',
            'service',
            'message',
            'image'
        ]

        widgets = {

            'nom': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Votre nom'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Votre email'
                }
            ),

            'telephone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Téléphone'
                }
            ),

            'service': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Votre message',
                    'rows': 6
                }
            ),
        }

class ServiceForm(forms.ModelForm):

    class Meta:

        model = Service

        fields = '__all__'


class RealisationForm(forms.ModelForm):

    class Meta:

        model = Realisation

        fields = '__all__'

class RealisationImageForm(forms.ModelForm):

    class Meta:

        model = RealisationImage

        fields = '__all__'

class RealisationImageForm(forms.ModelForm):

    class Meta:

        model = RealisationImage

        fields = [
            'realisation',
            'image',
            'titre'
        ]


