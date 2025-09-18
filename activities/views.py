"""Page pour les vues de l'application"""

import json
import urllib.request
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from unidecode import unidecode
from AirLibre_AlexandreRoy import settings
from .models import Activity
from .forms import InscriptionForm, ActiviteForm

API_KEY = settings.API_KEY
def get_air_quality(city):
    """Fonction qui recherche la qualité de l'air d'une ville"""
    city = unidecode(city.replace(" ", "").lower())

    res = urllib.request.urlopen(
        f'https://api.waqi.info/feed/{city}/?token={API_KEY}'
    )

    ville_infos = json.load(res)

    if ville_infos['status'] == 'error':
        return "Qualité de l'air non disponible"

    return ville_infos['data']['aqi']

# Create your views here.
def index(request):
    """Page d'accueil de activities"""
    activities = Activity.objects.all() # pylint: disable=no-member
    paginator = Paginator(activities, 3)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(
        request, "activities/index.html", {"activities": activities, "page_obj": page_obj}
    )



def inscription(request):
    """Page d'inscription"""
    form = InscriptionForm()
    return render(request, "activities/inscription.html", {"form" : form})


def details_activite(request, pk):
    """Page de détails pour une activité"""
    activity = get_object_or_404(Activity, pk=pk)
    air_quality = get_air_quality(activity.location_city)
    attendees = activity.attendees.all()
    users = ''
    for attendee in attendees:
        users += attendee.username + ', '
    users = users.rstrip(', ')
    return render(
        request, "activities/details_activite.html",
        {"activity": activity, "air_quality": air_quality, "attendees": users}
    )


def nouvelle_activite(request):
    """Page pour la création d'une activité"""
    form = ActiviteForm()
    return render(request, "activities/nouvelle_activite.html", {"form" : form})


def profil(request):
    """Page pour la vue de son propre profil"""
    return render(request, "activities/profil.html")


def modification_profil(request):
    """Page pour la modification de son propre profil"""
    return render(request, "activities/modification_profil.html")
