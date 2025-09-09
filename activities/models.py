"""Modèles pour la base de données"""

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


# Create your models here.
class User(AbstractUser):
    """Tableau des utilisateurs"""

    avatar = models.ImageField(upload_to="avatars/", blank=True)
    bio = models.TextField(max_length=500, blank=True)

    class Meta:
        """Classe meta des utilisateurs"""

        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
        ordering = ["id"]

    def __str__(self):
        return f"{self.username}"


class Category(models.Model):
    """Tableau des catégories"""

    name = models.CharField(
        blank=False,
        verbose_name="Nom de la catégorie",
        unique=True,
        validators=[MaxLengthValidator(100)],
    )

    class Meta:
        """Classe meta des catégories"""

        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name}"


class Activity(models.Model):
    """Tableau des activités"""

    title = models.CharField(
        verbose_name="Titre",
        blank=False,
        validators=[MinLengthValidator(5), MaxLengthValidator(200)],
    )
    description = models.CharField(
        verbose_name="Description", blank=False, validators=[MinLengthValidator(10)]
    )
    location_city = models.CharField(
        verbose_name="Ville",
        blank=True,
        validators=[MinLengthValidator(2), MaxLengthValidator(100)],
    )
    start_time = models.DateTimeField(
        verbose_name="Date et heure de début",
        blank=False,
    )
    end_time = models.DateTimeField(verbose_name="Date et heure de fin", blank=False)
    proposer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="proposed_activities",
        verbose_name="Organisateur",
    )
    attendees = models.ManyToManyField(
        User, related_name="attended_activities", verbose_name="Participants"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        related_name="activities",
        verbose_name="Catégorie",
        null=True,
    )

    class Meta:
        """Classe meta des activités"""

        verbose_name = "Activité"
        verbose_name_plural = "Activités"
        ordering = ["start_time"]

    def clean(self):
        """Validation personnalisée du modèle."""
        super().clean()

        if self.start_time and self.end_time:
            if self.end_time <= self.start_time:
                raise ValidationError(
                    {"end_time": "La date de fin doit être après la date de début."}
                )

        if self.start_time and not self.pk:
            if self.start_time <= timezone.now():
                raise ValidationError(
                    {"start_time": "La date de début doit être dans le futur."}
                )

    def __str__(self):
        return f"{self.title}"
