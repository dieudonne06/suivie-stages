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
def stage(db, offre, etudiants, tuteur, enseignant):
    candidature = Candidature.objects.create(
        statut=Candidature.Statut.ACCEPTER,
        date_depot=datetime.date(2027, 2, 10),
        offre=offre,
        etudiant=etudiants[0],
    )
    return Stage.objects.create(
        sujet="Mise en place d'un suivi de stages",
        tuteur_entreprise=tuteur,
        enseignant_referent=enseignant,
        candidature=candidature,
    )


@pytest.fixture
def convention(db, stage):
    return Convention.creer_une_nouvelle_convention(stage)

def test_premiere_convention(db,convention):
    
    assert convention[0].numero == "CONV-2026-001"


