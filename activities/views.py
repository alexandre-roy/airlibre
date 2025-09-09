"""Page pour les vues de l'application"""

from django.shortcuts import render, get_object_or_404
from .models import Activity


# Create your views here.
def index(request):
    """Page d'accueil de activities"""
    activities = Activity.objects.all() # pylint: disable=no-member
    return render(request, "activities/index.html", {"activities": activities})


def connexion(request):
    """Page de connexion"""
    return render(request, "activities/connexion.html")


def inscription(request):
    """Page d'inscription"""
    return render(request, "activities/inscription.html")


def details_activite(request, pk):
    """Page de détails pour une activité"""
    activity = get_object_or_404(Activity, pk=pk)
    return render(request, "activities/details_activite.html", {"activity": activity})


def nouvelle_activite(request):
    """Page pour la création d'une activité"""
    return render(request, "activities/nouvelle_activite.html")


def profil(request):
    """Page pour la vue de son propre profil"""
    return render(request, "activities/profil.html")


def modification_profil(request):
    """Page pour la modification de son propre profil"""
    return render(request, "activities/modification_profil.html")
