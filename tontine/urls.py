from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cercles/nouveau/", views.cercle_creer, name="cercle_creer"),
    path("cercles/<int:pk>/", views.cercle_detail, name="cercle_detail"),
    path("cercles/<int:pk>/membres/ajouter/", views.membre_ajouter, name="membre_ajouter"),
    path("cercles/<int:pk>/payer/<int:membre_id>/", views.marquer_paye, name="marquer_paye"),
    path("cercles/<int:pk>/cloturer/", views.cloturer_cycle, name="cloturer_cycle"),
    path("classement/", views.classement, name="classement"),
]
