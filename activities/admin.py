"""Partie admin du site"""
from django.contrib import admin
from .models import User, Category, Activity


# Register your models here.
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Affichage des utilisateurs"""

    list_display = (
        "id",
        "avatar",
        "username",
        "email",
        "first_name",
        "last_name",
        "bio",
        "is_superuser",
        "is_staff",
        "is_active",
        "last_login",
        "date_joined",
    )
    list_filter = "last_login", "is_superuser", "is_staff", "is_active", "date_joined"
    search_fields = "username", "email", "first_name", "last_name"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Affichage des catégories"""

    list_display = "id", "name"
    search_field = "name"


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    """Affichage des activités"""

    list_display = (
        "id",
        "title",
        "description",
        "location_city",
        "start_time",
        "end_time",
        "proposer_id",
        "category",
    )
    list_filter = "location_city", "start_time", "end_time", "proposer_id", "category"
    search_fields = "title", "description"
