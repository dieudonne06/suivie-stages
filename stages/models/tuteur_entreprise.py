from django.db import models

from stages.models.personne import Personne
from stages.models.entreprise import Entreprise
from django.conf import settings


class TuteurEntreprise(Personne):
    matricule = models.CharField(max_length=120)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.PROTECT,
        null=False
    )

    entreprise = models.ForeignKey(
        Entreprise, on_delete=models.PROTECT,
        related_name="tuteur_entreprises"
    )
    
    class Meta(Personne.Meta):
        verbose_name = "tuteur_entreprise"
        verbose_name_plural = "tuteurs_entreprises"