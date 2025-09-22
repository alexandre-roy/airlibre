"""Formulaires du site"""

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, UserChangeForm
from django import forms
from .models import User, Activity, Category


class ConnexionForm(AuthenticationForm):
    """Formulaire d'authentification"""

    username = forms.CharField(
        label="Nom d'utilisateur",
        widget=forms.TextInput(attrs={"class": "form-control w-100"}),
        required=True,
    )
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={"class": "form-control w-100"}),
        required=True,
    )

    class Meta:
        """Classe meta pour la connexion"""

        model = User
        fields = ("username", "password")


class InscriptionForm(UserCreationForm):
    """Formulaire d'inscription"""

    username = forms.CharField(
        label="Nom d'utilisateur",
        widget=forms.TextInput(attrs={"class": "form-control w-100"}),
        required=True,
    )
    password1 = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={"class": "form-control w-100"}),
        required=True,
    )
    password2 = forms.CharField(
        label="Confirmer le mot de passe",
        widget=forms.PasswordInput(attrs={"class": "form-control w-100"}),
        required=True,
    )

    class Meta:
        """Classe meta pour l'inscription"""

        model = User
        fields = ("username", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data["username"]
        user.password1 = self.cleaned_data["password1"]
        user.password2 = self.cleaned_data["password2"]
        if commit:
            user.save()
        return user


class ModificationForm(UserChangeForm):
    """Formulaire pour modifier son profil"""

    password = None

    class Meta:
        """Classe meta pour la modification"""

        model = User
        fields = ("avatar", "first_name", "last_name", "email", "bio")
        widgets = {
            "avatar": forms.FileInput(attrs={"class": "form-control w-100", "accept" : "image/*"}),
            "first_name": forms.TextInput(
                attrs={"class": "form-control w-100", "placeholder": "ex. John"}
            ),
            "last_name": forms.TextInput(
                attrs={"class": "form-control w-100", "placeholder": "ex. Smith"}
            ),
            "email": forms.TextInput(
                attrs={
                    "class": "form-control w-100",
                    "placeholder": "ex. johnsmith@mail.com",
                }
            ),
            "bio": forms.Textarea(
                attrs={
                    "class": "form-control w-100",
                    "rows": 4,
                    "placeholder": "ex. Passionné de plein air et de vélo!",
                }
            ),
        }


class ActiviteForm(forms.ModelForm):
    """Formulaire pour créer une activité"""
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(), # pylint: disable=no-member
        widget=forms.Select(attrs={"class": "form-select"}),
        required=False
    )

    class Meta:
        """Classe meta pour une nouvelle activité"""

        model = Activity
        fields = (
            "title",
            "description",
            "location_city",
            "category",
            "start_time",
            "end_time",
        )
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control w-100",
                    "placeholder": "ex. Monter le Mont-Sainte-Anne",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control w-100",
                    "rows": 4,
                    "placeholder": "ex. Randonnée dans les sentiers de la montagne",
                }
            ),
            "location_city": forms.TextInput(
                attrs={"class": "form-control w-100", "placeholder": "ex. Beaupré"}
            ),
            "start_time": forms.DateTimeInput(
                attrs={"type": "datetime-local", "class": "form-control"}
            ),
            "end_time": forms.DateTimeInput(
                attrs={"type": "datetime-local", "class": "form-control"}
            ),
        }
