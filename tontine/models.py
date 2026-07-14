"""
============================================================
 models.py — Cœur métier de SARGAL 🤝
============================================================
📚 Sargal (wolof) = "honorer / récompenser".
   L'app modélise une tontine (appelée aussi "nat" ou "cercle
   d'épargne rotatif") : un groupe cotise à intervalle régulier,
   et à chaque cycle, un membre différent reçoit le pot commun.
============================================================
"""
from django.db import models
from django.utils import timezone


class Cercle(models.Model):
    """Un groupe de tontine (ex : GIE Diamalaye)."""

    FREQUENCE_CHOICES = [
        ("hebdo", "Hebdomadaire"),
        ("mensuel", "Mensuel"),
    ]

    nom = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    montant_cotisation = models.PositiveIntegerField(
        help_text="Montant attendu par membre et par cycle, en FCFA"
    )
    frequence = models.CharField(
        max_length=10, choices=FREQUENCE_CHOICES, default="mensuel"
    )
    cycle_actuel = models.PositiveIntegerField(default=1)
    date_creation = models.DateField(default=timezone.now)

    class Meta:
        ordering = ["nom"]
        verbose_name = "Cercle de tontine"
        verbose_name_plural = "Cercles de tontine"

    def __str__(self):
        return self.nom

    @property
    def nb_membres(self):
        return self.membres.count()

    @property
    def objectif_cycle(self):
        return self.montant_cotisation * self.nb_membres

    @property
    def total_collecte_cycle(self):
        total = self.cotisations.filter(
            cycle_numero=self.cycle_actuel, statut="payee"
        ).aggregate(total=models.Sum("montant"))["total"]
        return total or 0

    @property
    def beneficiaire_actuel(self):
        """Le membre dont c'est le tour de recevoir le pot ce cycle-ci."""
        nb = self.nb_membres
        if nb == 0:
            return None
        position = ((self.cycle_actuel - 1) % nb) + 1
        return self.membres.filter(ordre_tour=position).first()


class Membre(models.Model):
    """Un membre inscrit dans un cercle de tontine."""

    cercle = models.ForeignKey(Cercle, on_delete=models.CASCADE, related_name="membres")
    nom_complet = models.CharField(max_length=150)
    telephone = models.CharField(max_length=20, blank=True)
    ordre_tour = models.PositiveIntegerField(
        help_text="Position dans le tour de versement (1, 2, 3…)"
    )
    avatar = models.CharField(max_length=10, default="🧑🏾")

    class Meta:
        ordering = ["ordre_tour"]
        unique_together = ("cercle", "ordre_tour")
        verbose_name = "Membre"
        verbose_name_plural = "Membres"

    def __str__(self):
        return self.nom_complet

    @property
    def serie_actuelle(self):
        """Nombre de cycles payés consécutivement (streak), du plus récent au plus ancien."""
        streak = 0
        for cot in self.cotisations.order_by("-cycle_numero"):
            if cot.statut == "payee":
                streak += 1
            else:
                break
        return streak

    @property
    def badge(self):
        s = self.serie_actuelle
        if s >= 5:
            return "🏆 Pilier du groupe"
        if s >= 3:
            return "🔥 Régulier"
        if s >= 1:
            return "🌱 En bonne voie"
        return "⏳ À encourager"


class Cotisation(models.Model):
    """Le versement (attendu ou effectué) d'un membre pour un cycle donné."""

    STATUT_CHOICES = [
        ("payee", "Payée"),
        ("attente", "En attente"),
    ]

    cercle = models.ForeignKey(Cercle, on_delete=models.CASCADE, related_name="cotisations")
    membre = models.ForeignKey(Membre, on_delete=models.CASCADE, related_name="cotisations")
    cycle_numero = models.PositiveIntegerField()
    montant = models.PositiveIntegerField()
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default="attente")
    date_paiement = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("membre", "cycle_numero")
        ordering = ["cycle_numero"]
        verbose_name = "Cotisation"
        verbose_name_plural = "Cotisations"

    def __str__(self):
        return f"{self.membre} — cycle {self.cycle_numero} ({self.get_statut_display()})"
