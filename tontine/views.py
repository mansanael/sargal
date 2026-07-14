"""
============================================================
 views.py — Vues de SARGAL
============================================================
"""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import CercleForm, MembreForm
from .models import Cercle, Cotisation, Membre


def home(request):
    cercles = Cercle.objects.all()
    return render(request, "tontine/home.html", {"cercles": cercles})


def cercle_creer(request):
    if request.method == "POST":
        form = CercleForm(request.POST)
        if form.is_valid():
            cercle = form.save()
            messages.success(request, f"Cercle « {cercle.nom} » créé 🎉 Ajoutez maintenant ses membres.")
            return redirect("cercle_detail", pk=cercle.pk)
    else:
        form = CercleForm()
    return render(request, "tontine/cercle_form.html", {"form": form})


def cercle_detail(request, pk):
    cercle = get_object_or_404(Cercle, pk=pk)
    membres = cercle.membres.all()
    cotisations_cycle = {
        c.membre_id: c
        for c in cercle.cotisations.filter(cycle_numero=cercle.cycle_actuel)
    }
    return render(
        request,
        "tontine/cercle_detail.html",
        {
            "cercle": cercle,
            "membres": membres,
            "cotisations": cotisations_cycle,
            "beneficiaire": cercle.beneficiaire_actuel,
            "membre_form": MembreForm(),
        },
    )


def membre_ajouter(request, pk):
    cercle = get_object_or_404(Cercle, pk=pk)
    if request.method == "POST":
        form = MembreForm(request.POST)
        if form.is_valid():
            membre = form.save(commit=False)
            membre.cercle = cercle
            membre.save()
            messages.success(request, f"{membre.nom_complet} a rejoint le cercle 👋")
    return redirect("cercle_detail", pk=pk)


def marquer_paye(request, pk, membre_id):
    cercle = get_object_or_404(Cercle, pk=pk)
    membre = get_object_or_404(Membre, pk=membre_id, cercle=cercle)
    cotisation, _ = Cotisation.objects.get_or_create(
        cercle=cercle,
        membre=membre,
        cycle_numero=cercle.cycle_actuel,
        defaults={"montant": cercle.montant_cotisation},
    )
    cotisation.statut = "payee"
    cotisation.date_paiement = timezone.now().date()
    cotisation.montant = cercle.montant_cotisation
    cotisation.save()
    messages.success(request, f"Cotisation de {membre.nom_complet} enregistrée ✅")
    return redirect("cercle_detail", pk=pk)


def cloturer_cycle(request, pk):
    cercle = get_object_or_404(Cercle, pk=pk)
    cercle.cycle_actuel += 1
    cercle.save()
    for membre in cercle.membres.all():
        Cotisation.objects.get_or_create(
            cercle=cercle,
            membre=membre,
            cycle_numero=cercle.cycle_actuel,
            defaults={"montant": cercle.montant_cotisation, "statut": "attente"},
        )
    messages.info(request, f"Cycle {cercle.cycle_actuel} ouvert 🔄 — à qui le tour maintenant ?")
    return redirect("cercle_detail", pk=pk)


def classement(request):
    membres = list(Membre.objects.select_related("cercle").all())
    membres.sort(key=lambda m: m.serie_actuelle, reverse=True)
    return render(request, "tontine/classement.html", {"membres": membres})
