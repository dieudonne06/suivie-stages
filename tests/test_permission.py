import pytest
from django.urls import reverse
from datetime import date
from django.conf import settings
from stages.models import Candidature
from tests.conftest import etudiants, tuteur





def test_un_utilisateur_anonyme_renvoyer_à_la_connection(client, offre):
    response = client.post(
        reverse("stages:candidater_offre", args=[offre.id]),data={"date_depot":"2026-09-10"}
    )

    assert response.status_code == 302
    assert response.headers["Location"].startswith("/accounts/login")
    assert not Candidature.objects.exists()

def test_un_etudiant_candidate_en_sont_propre_nom(client, offre, etudiants):
    etudiant = etudiants[0]
    client.force_login(etudiant.user)
    response = client.post(
        reverse("stages:candidater_offre", args=[offre.id]),data={"date_depot":"2026-09-10"}
    )

    assert Candidature.objects.get().etudiant == etudiant


def test_un_tuteur_ne_pas_candidater(client, offre, tuteur):
    client.force_login(tuteur.user)
    response = client.post(
        reverse("stages:candidater_offre", args=[offre.id]),data={"date_depot":"2026-09-10"}
    )

    assert response.status_code == 403


def test_tuteur_peut_approuver_une_candidature(client, tuteur, etudiants, offre):
    candidature = Candidature.objects.create(
        etudiant=etudiants[0], 
        offre=offre, 
        date_depot=date(2026, 9, 10)
    )

    client.force_login(tuteur.user)
    response = client.post(
        reverse("stages:changer_status", args=[candidature.id]),{"statut":"accepter"}
    )

    assert response.status_code == 302

def test_tuteur_concurrent_ne_peut_pas_approuver_une_candidature(client, tuteur_concurrent, etudiants, offre):
    candidature = Candidature.objects.create(
        etudiant=etudiants[0], 
        offre=offre, 
        date_depot=date(2026, 9, 10)
    )

    client.force_login(tuteur_concurrent.user)
    response = client.post(
        reverse("stages:changer_status", args=[candidature.id]),{"statut":"accepter"}
    )

    assert response.status_code == 404

def test_un_utilisateur_anonyme_ne_peut_pas_changer_candidature(client, offre, etudiants):
    candidature = Candidature.objects.create(
        etudiant=etudiants[0], 
        offre=offre, 
        date_depot=date(2026, 9, 10)
    )

    response = client.post(
        reverse("stages:changer_status", args=[candidature.id]),{"statut":"accepter"}
    )

    assert response.status_code == 302

def test_un_etudiant_ne_peut_pas_approuver_une_candidature(client, etudiants, offre):
    candidature = Candidature.objects.create(
        etudiant=etudiants[0], 
        offre=offre, 
        date_depot=date(2026, 9, 10)
    )

    client.force_login(etudiants[0].user)
    response = client.post(
        reverse("stages:changer_status", args=[candidature.id]),{"statut":"accepter"}
    )

    assert response.status_code == 403


def test_un_etudiant_ne_pas_publier_une_offre(client,etudiants, entreprise):
    etudiant = etudiants[0]
    client.force_login(etudiant.user)
    response = client.post(
        reverse("stages:publier_offre"),
        data={
            "titre": "Développeur web",
            "description": "Stage de développement web",
            "date_debut": "2026-09-01",
            "date_fin": "2026-12-31",
        }
    )
    assert response.status_code == 403

def test_un_anonyme_ne_pas_publier_une_offre(client, entreprise):
    response = client.post(
        reverse("stages:publier_offre"),
        data={
            "titre": "Développeur web",
            "description": "Stage de développement web",
            "date_debut": "2026-09-01",
            "date_fin": "2026-12-31",
        }
    )
    assert response.status_code == 302
    assert response.headers["Location"].startswith("/accounts/login")

# def test_seul_un_tuteur_doit_pouvoir_publier_une_offre(client, tuteur):
#     client.force_login(tuteur.user)
#     response = client.post(
#         reverse("stages:publier_offre"),
#         data={
#             "titre": "Développeur web",
#             "description": "Stage de développement web",
#             "date_debut": "2026-12-09",
#             "date_fin": "2026-12-31",
#             "nb_places": 12
#         }
#     )
#     assert response.status_code == 302
#     assert response.url.startswith(reverse("stages:details_offre"))
#     response.context["form"].errors

# def test_un_tuteur_concurrent_ne_peut_pas_publier_une_offre(client, tuteur_concurrent):
#     client.force_login(tuteur_concurrent.user)
#     response = client.post(
#         reverse("stages:publier_offre"),
#         data={
#             "titre": "Développeur web",
#             "description": "Stage de développement web",
#             "date_debut": "2026-12-09",
#             "date_fin": "2026-12-31",
#         }
#     )
#     assert response.status_code == 404