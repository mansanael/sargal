# 🤝 Sargal — Gestionnaire de tontine

Projet fil rouge de la masterclass **Déploiement d'un projet Django**
(programme FORCE-N, UNCHK).

« Sargal » (wolof : honorer, récompenser) est une application Django qui
digitalise le suivi d'une tontine (cercle d'épargne rotatif / "nat") :
cotisations, tour de versement, et un petit côté ludique avec des badges
de régularité.

## Fonctionnalités

- Créer des cercles de tontine (montant, fréquence)
- Ajouter des membres et leur ordre de passage
- Marquer les cotisations comme payées, cycle par cycle
- Voir automatiquement qui est le bénéficiaire du cycle en cours
- Clôturer un cycle et ouvrir le suivant
- Classement de régularité avec badges 🏆🔥🌱⏳
- Interface d'administration Django prête à l'emploi

## Démarrage local

```bash
python -m venv venv
source venv/bin/activate          # Windows : venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_demo        # charge le cercle de démo "GIE Diamalaye"
python manage.py createsuperuser  # optionnel, pour /admin/

python manage.py runserver
```

Ouvrez http://127.0.0.1:8000/

## Déploiement

Voir le document **« Guide de déploiement et bonnes pratiques »** fourni
avec la masterclass. En résumé, ce dépôt est déjà prêt pour un déploiement
en production :

- `requirements.txt` — dépendances (Django, gunicorn, whitenoise, dj-database-url, psycopg2)
- `Procfile` — commandes de démarrage et de migration (Render/Railway/Heroku-style)
- `render.yaml` — blueprint de déploiement en un clic sur [Render](https://render.com)
- `.env.example` — variables d'environnement attendues
- `config/settings.py` — configuration 12-factor (rien n'est codé en dur)

## Structure du projet

```
sargal/
├── config/          # réglages du projet (settings, urls, wsgi)
├── tontine/         # l'application métier (models, views, templates)
│   └── management/commands/seed_demo.py
├── requirements.txt
├── Procfile
├── render.yaml
└── manage.py
```

## Modèle de données

- **Cercle** : un groupe de tontine (nom, montant de cotisation, fréquence, cycle actuel)
- **Membre** : une personne inscrite dans un cercle, avec son ordre de passage
- **Cotisation** : le versement (attendu ou payé) d'un membre pour un cycle donné
