import datetime

from django.conf.locale import en
import pytest
from django.contrib.auth.models import User
from stages.models import Competence, Entreprise, Etudiant, Offre
from stages.models.tuteur_entreprise import TuteurEntreprise
from django.contrib.auth.models import Group, Permission, User
from stages.models.stage import Stage



@pytest.fixture
def groupe_etudiant(db):
    groupe = Group.objects.create(name="etudiants")
    groupe.permissions.set(
        [
            Permission.objects.get(codename="add_candidature")
        ]
    )
    return groupe
@pytest.fixture
def group_tuteur(db):
    groupe = Group.objects.create(name="tuteurs")
    groupe.permissions.set(
        [
            Permission.objects.get(codename="change_candidature"),
            Permission.objects.get(codename="add_offre")
        ]
    )
    return groupe



@pytest.fixture
def entreprise(db):
    return Entreprise.objects.create(
        nom="Sokodé Numérique",
        ville="Sokodé",
        secteur="Services informatiques",
        contact="contact@sokode-numerique.example",
    )

@pytest.fixture
def offre(entreprise):
    offre = Offre.objects.create(
        entreprise=entreprise,
        titre="Développeur Django junior",
        description="Stage de fin d'études.",
        date_debut=datetime.date(2027, 4, 5),
        date_fin=datetime.date(2027, 6, 25),
        nb_places=2,
    )
    offre.competences.add(Competence.objects.create(libelle="Django"))
    return offre


@pytest.fixture
def etudiants(db,groupe_etudiant):
    donnees = [
        ("Afi", "Mensah", "F"),
        ("Kodjo", "Agbeko", "M"),
        ("Yawa", "Tchalla", "F"),
    ]
    liste_etudiants = []
    for numero, (prenom, nom, sexe) in enumerate(donnees):
        matricule = f"IF-{numero:03}"
        email = f"{prenom.lower()}@ifnti.example"
        user = User.objects.create_user(
            username=matricule,
            email=email,
            password="password123",
        )
        liste_etudiants.append(
            Etudiant.objects.create(
                user=user,
                nom=nom,
                prenom=prenom,
                sexe=sexe,
                date_naissance=datetime.date(2004, 1, 1),
                email=email,
                matricule=matricule,
                promotion=2027,
            )
        )
    groupe_etudiant.user_set.set(etudiant.user for etudiant in liste_etudiants)
    return liste_etudiants


@pytest.fixture
def tuteur(db,entreprise,group_tuteur):
    user = User.objects.create_user(username="tuteur", email="tuteur@entreprise.example", password="password123",)
    group_tuteur.user_set.add(user)
    return TuteurEntreprise.objects.create(
        user=user,
        nom="Tchagba",
        prenom="Kossi",
        sexe="M",
        date_naissance=datetime.date(1985, 5, 15),
        email="tuteur@entreprise.example",
        entreprise=entreprise
    )


@pytest.fixture
def tuteur_concurrent(db,entreprise, group_tuteur):
    entreprise_concurrente = Entreprise.objects.create(
        nom="Kara Numérique",
        ville="Kara",
        secteur="Services informatiques",
        contact="contact@kara-numerique.example",
    )
    user = User.objects.create_user(username="tuteur concurrent", email="tuteur_concurrent@entreprise.example", password="password123",)
    group_tuteur.user_set.add(user)
    return TuteurEntreprise.objects.create(
        user= user,
        nom="dieudonne",
        prenom="donne",
        sexe="M",
        date_naissance=datetime.date(1985, 5, 15),
        email="tuteur_concurrent@entreprise.example",
        entreprise=entreprise_concurrente
    )