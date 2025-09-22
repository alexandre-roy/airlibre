from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('accounts/login/', views.connexion, name='connexion'),
    path('signup/', views.inscription, name='inscription'),
    path('activity/<int:pk>/', views.details_activite, name='details_activite'),
    path('activity/new/', views.nouvelle_activite, name="nouvelle_activite"),
    path('profile/', views.profil, name='profil'),
    path('profile/edit/', views.modification_profil, name="modification_profil")
]
