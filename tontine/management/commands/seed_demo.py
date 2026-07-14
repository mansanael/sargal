from django.core.management.base import BaseCommand
from django.utils import timezone

from tontine.models import Cercle, Cotisation, Membre


class Command(BaseCommand):
    help = "Charge des données de démonstration (GIE Diamalaye) pour la masterclass."

    def handle(self, *args, **options):
        Cercle.objects.filter(nom="GIE Diamalaye").delete()

        cercle = Cercle.objects.create(
            nom="GIE Diamalaye",
            description="Tontine mensuelle des femmes transformatrices de céréales locales de Thiès.",
            montant_cotisation=5000,
            frequence="mensuel",
            cycle_actuel=2,
        )

        membres_data = [
            ("Aïda Ndoye", "77 123 45 01", 1, "👩🏾"),
            ("Fatou Sarr", "77 123 45 02", 2, "👩🏾‍🦱"),
            ("Moussa Diagne", "77 123 45 03", 3, "🧔🏾"),
            ("Bineta Faye", "77 123 45 04", 4, "👩🏾‍🦳"),
            ("Ousmane Ba", "77 123 45 05", 5, "👨🏾"),
            ("Khady Diop", "77 123 45 06", 6, "👩🏾‍🦲"),
        ]
        membres = []
        for nom, tel, ordre, avatar in membres_data:
            membres.append(
                Membre.objects.create(
                    cercle=cercle, nom_complet=nom, telephone=tel,
                    ordre_tour=ordre, avatar=avatar,
                )
            )

        # Cycle 1 : tout le monde a payé (pour donner une belle série de départ)
        for m in membres:
            Cotisation.objects.create(
                cercle=cercle, membre=m, cycle_numero=1,
                montant=5000, statut="payee", date_paiement=timezone.now().date(),
            )

        # Cycle 2 (cycle en cours) : quelques retardataires pour la démo
        statuts_cycle2 = ["payee", "payee", "attente", "payee", "attente", "attente"]
        for m, statut in zip(membres, statuts_cycle2):
            Cotisation.objects.create(
                cercle=cercle, membre=m, cycle_numero=2, montant=5000,
                statut=statut,
                date_paiement=timezone.now().date() if statut == "payee" else None,
            )

        self.stdout.write(self.style.SUCCESS(
            f"✅ Données de démo chargées : cercle « {cercle.nom} » avec {len(membres)} membres."
        ))
