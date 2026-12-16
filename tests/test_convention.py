"""Tests du modèle Convention."""

import datetime

import pytest
from django.contrib.auth.models import User

from stages.models import Candidature, EnseignantReferent, Stage
from stages.models.convention import Convention


@pytest.fixture
def enseignant(db):
    user = User.objects.create_user(
        username="enseignant",
        email="enseignant@ifnti.example",
        password="password123",
    )
    return EnseignantReferent.objects.create(
        user=user,
        nom="Kpodar",
        prenom="Yao",
        sexe="M",
        date_naissance=datetime.date(1978, 1, 20),
        email="enseignant@ifnti.example",
        matricule="ENS-001",
    )


@pytest.fixture
def stages(db, offre, etudiants, tuteur, enseignant):
    candidature = Candidature.objects.create(
        statut=Candidature.Statut.ACCEPTER,
        date_depot=datetime.date(2027, 2, 10),
        offre=offre,
        etudiant=etudiants[0],
    )
    candidature2 = Candidature.objects.create(
            statut=Candidature.Statut.ACCEPTER,
            date_depot=datetime.date(2027, 2, 10),
            offre=offre,
            etudiant=etudiants[1],
        )
    return [Stage.objects.create(
        sujet="Mise en place d'un suivi de stages",
        tuteur_entreprise=tuteur,
        enseignant_referent=enseignant,
        candidature=candidature,
    ),Stage.objects.create(
        sujet="Mise en place d'un suivi de stages ifnti",
        tuteur_entreprise=tuteur,
        enseignant_referent=enseignant,
        candidature=candidature2)]


@pytest.fixture
def convention(db, stages):
    return [Convention.creer_une_nouvelle_convention(stages[0]),Convention.creer_une_nouvelle_convention(stages[1])]

def test_premiere_convention(db,convention):

    assert convention[0].numero == "CONV-2026-001"

def test_seconde_convention(db,convention):

    assert convention[1].numero == "CONV-2026-002"


def test_premiere_convention_2028_ignore_convention_2027(db, stages):
    Convention.objects.create(
        numero="CONV-2027-001",
        date_signature=datetime.date(2027, 3, 15),
        stage=stages[0],
    )

    convention = Convention.creer_une_nouvelle_convention(
        stages[1], date_creation=datetime.date(2028, 1, 10)
    )

    assert convention.numero == "CONV-2028-001"