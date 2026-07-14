from django import forms
from .models import Cercle, Membre


class CercleForm(forms.ModelForm):
    class Meta:
        model = Cercle
        fields = ["nom", "description", "montant_cotisation", "frequence"]
        widgets = {
            "nom": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "montant_cotisation": forms.NumberInput(attrs={"class": "form-control"}),
            "frequence": forms.Select(attrs={"class": "form-select"}),
        }


class MembreForm(forms.ModelForm):
    class Meta:
        model = Membre
        fields = ["nom_complet", "telephone", "ordre_tour", "avatar"]
        widgets = {
            "nom_complet": forms.TextInput(attrs={"class": "form-control"}),
            "telephone": forms.TextInput(attrs={"class": "form-control"}),
            "ordre_tour": forms.NumberInput(attrs={"class": "form-control"}),
            "avatar": forms.TextInput(attrs={"class": "form-control"}),
        }
