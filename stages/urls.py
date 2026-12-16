from django.urls import path
from . import views

app_name = "stages"
urlpatterns = [
    path("offres/publier",views.publier_offre,name="publier_offre"),
    path("entreprises/", views.liste_entreprises, name="liste_entreprises"),
    path("", views.liste_offres, name="listes_offres"),
    path("offres/<int:id>",views.details_offre, name="details_offre"),
    path("entreprises/<int:id>",views.detail_entreprise, name="detail_entreprise"),
    path("candidature/<int:offre_id>/candidater", views.candidater_offre, name="candidater_offre"),
    path("candidature/<int:candidature_id>/details", views.detail_candidature, name="detail_candidature"),
    path("candidature/<int:candidature_id>/changer_status", views.changer_status, name="changer_status"),
]
