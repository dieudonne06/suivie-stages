from django.contrib.admin import forms
from django.db import models
from django.core.exceptions import ValidationError

from stages.models.entreprise import Entreprise
from stages.models.competence import Competence

class Offre(models.Model):
    titre = models.CharField(max_length=120)
    description = models.TextField()
    date_debut = models.DateField()
    date_fin = models.DateField()
    nb_places = models.IntegerField()
    
    entreprise = models.ForeignKey(
        Entreprise, on_delete=models.PROTECT,
        related_name="offres"
    )
    
    competences = models.ManyToManyField(
        Competence, related_name="offres"
    )
    
    class Meta:
        verbose_name = "offre"
        verbose_name_plural = "offres"

    def clean(self):
            if self.date_debut >= self.date_fin:
                raise ValidationError(
                    {
                        "date_fin": "Le stage doit avoir une date de fin postérieur à la date de début",
                        "date_debut": "Le stage doit avoir une date de debut antérieure à la date de fin",
                     }
                )