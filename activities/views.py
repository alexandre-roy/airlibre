"""Page pour les vues de l'application"""

import json
import urllib.request
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.core.paginator import Paginator
from unidecode import unidecode
from AirLibre_AlexandreRoy import settings
from .models import Activity, User, Category
from .forms import InscriptionForm, ActiviteForm, ConnexionForm, ModificationForm


# Create your views here.
def index(request):
    """Page d'accueil de activities"""
    activities = Activity.objects.all() # pylint: disable=no-member
    filtre = request.GET.get("filter")
    categorie_filtre = request.GET.get("category")

    if request.user.is_authenticated:
        if filtre == "proposed":
            activities = activities.filter(proposer=request.user)
        elif filtre == "attending":
            activities = activities.filter(attendees=request.user)
    if categorie_filtre:
        activities = activities.filter(category__name=categorie_filtre)

    categories = Category.objects.all() # pylint: disable=no-member

    if request.user.is_authenticated:
        user = request.user
    else:
        user = None

    paginator = Paginator(activities, 3)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "activities/index.html", {
            "activities": activities, "actif": filtre,
            "page_obj": page_obj, "user": user,
            "categories" : categories, "actif_categorie" : categorie_filtre
        },
    )


def connexion(request):
    """Page de connexion"""
    if request.method == "POST":
        form = ConnexionForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Vous êtes maintenant connecté !")
            return redirect("index")
    else:
        form = ConnexionForm(request)

    return render(request, "activities/connexion.html", {"form": form})


def inscription(request):
    """Page d'inscription"""
    if request.method == "POST":
        form = InscriptionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Inscription réussie !")
            return redirect("login")
    else:
        form = InscriptionForm()

    return render(request, "activities/inscription.html", {"form": form})


def details_activite(request, pk):
    """Page de détails pour une activité"""
    activity = get_object_or_404(Activity, pk=pk)
    air_quality = get_air_quality(activity.location_city)

    attendees = activity.attendees.all()
    users = ""
    for attendee in attendees:
        users += attendee.username + ", "
    users = users.rstrip(", ")

    if request.method == "POST":
        if "inscription" in request.POST:
            activity.attendees.add(request.user)
            activity.save()
            messages.success(request, "Vous êtes maintenant inscris à cette activité !")
        elif "desinscription" in request.POST:
            if activity.proposer != request.user:
                activity.attendees.remove(request.user)
                activity.save()
                messages.success(
                    request, "Vous êtes maintenant désinscris à cette activité !"
                )
        return redirect("details_activite", pk=pk)

    return render(
        request,
        "activities/details_activite.html",
        {"activity": activity, "air_quality": air_quality, "attendees": users},
    )


@login_required
def nouvelle_activite(request):
    """Page pour la création d'une activité"""
    if request.method == "POST":
        form = ActiviteForm(request.POST)
        if form.is_valid():
            activite = form.save(commit=False)
            activite.proposer = request.user
            activite.save()
            activite.attendees.add(request.user)
            form.save()
            messages.success(request, "Activité créée avec succès !")
            return redirect("index")
    else:
        form = ActiviteForm()

    return render(request, "activities/nouvelle_activite.html", {"form": form})


def profil(request):
    """Page pour la vue de son propre profil"""
    profile = get_object_or_404(User, username=request.GET.get("user"))

    activites_proposes = Activity.objects.filter( # pylint: disable=no-member
        proposer=request.user
    )
    activites_inscriptions = Activity.objects.filter( # pylint: disable=no-member
        attendees=request.user
    )

    return render(
        request,
        "activities/profil.html",
        {
            "user": request.user,
            "profil": profile,
            "activites_proposes": activites_proposes,
            "activites_inscriptions": activites_inscriptions,
        },
    )


@login_required
def modification_profil(request):
    """Page pour la modification de son propre profil"""
    if request.method == "POST":
        form = ModificationForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Modification réussie !")
            return redirect(f"/profile/?user={request.user.username}")
    else:
        form = ModificationForm(instance=request.user)
    return render(request, "activities/modification_profil.html", {"form": form})


API_KEY = settings.API_KEY


def get_air_quality(city):
    """Fonction qui recherche la qualité de l'air d'une ville"""
    city = unidecode(city.replace(" ", "").lower())

    res = urllib.request.urlopen(f"https://api.waqi.info/feed/{city}/?token={API_KEY}")

    ville_infos = json.load(res)

    if ville_infos["status"] == "error":
        return "Qualité de l'air non disponible"

    return ville_infos["data"]["aqi"]
