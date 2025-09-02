from django.shortcuts import render

activites = [
{'id': 1, 'titre': 'Django 4 ', 'isbn': '978-1801813051', 'nbr_exemplaires': 5}]

# Create your views here.
def index(request):
    """Page d'accueil de activities"""
    return render(request, "activities/index.html")

def connexion(request):
    """Page de connexion"""
    return render(request, "activities/connexion.html")

def inscription(request):
    """Page d'inscription"""
    return render(request, "activities/inscription.html")

def details_activite(request, pk):
    """Page de détails pour une activité"""
    for activite in activites:
        if activite['id'] == pk:
            return render(request, "activities/details_activite.html", {"pk": activite})
    return render(request, "activities/details_activite.html")

def nouvelle_activite(request):
    """Page pour la création d'une activité"""
    return render(request, "activities/nouvelle_activite.html")

def profil(request):
    """Page pour la vue de son propre profil"""
    return render(request, "activities/profil.html")

def modification_profil(request):
    """Page pour la modification de son propre profil"""
    return render(request, "activities/modification_profil.html")