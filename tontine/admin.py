from django.contrib import admin
from .models import Cercle, Membre, Cotisation


class MembreInline(admin.TabularInline):
    model = Membre
    extra = 1


@admin.register(Cercle)
class CercleAdmin(admin.ModelAdmin):
    list_display = ("nom", "montant_cotisation", "frequence", "cycle_actuel", "nb_membres")
    inlines = [MembreInline]


@admin.register(Membre)
class MembreAdmin(admin.ModelAdmin):
    list_display = ("nom_complet", "cercle", "ordre_tour", "badge")


@admin.register(Cotisation)
class CotisationAdmin(admin.ModelAdmin):
    list_display = ("membre", "cercle", "cycle_numero", "montant", "statut", "date_paiement")
    list_filter = ("statut", "cercle", "cycle_numero")
