from django.db import models

from stages.models.stage import Stage
from datetime import date

class Convention(models.Model):
    numero = models.CharField(max_length=100)
    date_signature = models.DateField()
    stage = models.OneToOneField(Stage, on_delete=models.CASCADE)

    class Meta:
        verbose_name = ("convention")
        verbose_name_plural = ("conventions")



    @classmethod
    def creer_une_nouvelle_convention(cls, stage, date_creation=None):
        date_creation = date_creation or date.today()
        annee_en_cours = date_creation.year
        last_convention = Convention.objects.filter(numero__startswith="CONV-"+str(annee_en_cours)).last()
        if last_convention == None:
            return Convention.objects.create(numero="CONV-"+str(annee_en_cours)+"-001", date_signature=date_creation,stage=stage)
        else:
            last_segment = last_convention.numero.split("-")[-1]
            numero = int(last_segment)
            nouveau_numero = numero + 1
            # :03d permet de formater l'entier sur 3 chiffres en complétant avec des zéros
            nouvelle_reference = f"CONV-{annee_en_cours}-{nouveau_numero:03d}"
            return Convention.objects.create(numero=nouvelle_reference, date_signature=date_creation, stage=stage)
