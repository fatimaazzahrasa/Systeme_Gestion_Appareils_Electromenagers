from django.db import models

from datetime import date

class TypeAppareil(models.Model):
    libelle = models.CharField(max_length=100)

    def __str__(self):
        return self.libelle

class Marque(models.Model):
    nom_marque = models.CharField(max_length=100)
    pays_siege = models.CharField(max_length=100)
    site_web_support = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.nom_marque

class Appareil(models.Model):
    CLASSES_ENERGIE = [
        ('A+++', 'A+++'), ('A++', 'A++'), ('A+', 'A+'),
        ('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D'),
    ]

    nom = models.CharField(max_length=100)
    type_appareil = models.ForeignKey(TypeAppareil, on_delete=models.CASCADE)
    marque = models.ForeignKey(Marque, on_delete=models.CASCADE)
    consommation = models.IntegerField(help_text="Consommation en Watts")
    classe_energetique = models.CharField(max_length=5, choices=CLASSES_ENERGIE)
    date_fabrication = models.DateField()

    def calculer_age(self):
        if self.date_fabrication:
            return date.today().year - self.date_fabrication.year
        return 0
    
    def __str__(self):
        return f"{self.nom} - {self.marque}"