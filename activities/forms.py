"""Formulaires du site"""

from django import forms
from .models import User, Category

class InscriptionForm(forms.Form):
    """Formulaire pour s'inscrire"""
    nom_utilisateur = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control w-100'}),
        label="Nom d'utilisateur",
        required=True
    )
    mot_de_passe = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control w-100'}),
        label="Mot de passe",
        required=True
    )
    mot_de_passe_2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control w-100'}),
        label="Confirmer le mot de passe",
        required=True
    )

    def clean_utilisateur(self):
        """Validation du nom d'utilisateur"""
        nom_utilisateur = self.cleaned_data['nom_utilisateur']
        if User.objects.filter(username=nom_utilisateur).exists():
            raise forms.ValidationError("Ce nom d'utilisateur est déja pris.")
        return nom_utilisateur

    def clean_password(self):
        """Vérification du mot de passe"""
        cleaned_data = super().clean()
        mot_de_passe = cleaned_data.get("mot_de_passe")
        mot_de_passe_2 = cleaned_data.get("mot_de_passe_2")

        if mot_de_passe and mot_de_passe != mot_de_passe_2:
            raise forms.ValidationError("Les mots de passe ne correspondent pas.")
        return cleaned_data

    def clean(self):
        """Vérifications globales"""


class ActiviteForm(forms.Form):
    """Formulaire pour créer une activité"""
    titre = forms.CharField(
        widget=forms.TextInput(
            attrs={'class': 'form-control w-100', 'placeholder' : 'ex. Monter le Mont-Sainte-Anne'}
        ),
        label="Titre",
        required=True
    )
    description = forms.CharField(
        widget=forms.Textarea(
            attrs={'class': 'form-control w-100', 'rows': 4,
                   'placeholder' : 'ex. Randonnée dans les sentiers de la montagne'}
        ),
        label="Description",
        required=True,
    )
    ville = forms.CharField(
        widget=forms.TextInput(
            attrs={'class': 'form-control w-100', 'placeholder' : 'ex. Beaupré'}
        ),
        label="Ville",
        required=True
    )
    categorie = forms.ModelChoiceField(
        queryset=Category.objects.all(), # pylint: disable=no-member
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Catégorie",
    )
    date_heure_debut = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
        label="Date et heure de début"
    )
    date_heure_fin = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
        label="Date et heure de fin"
    )
    