from django.db import models


class VoleyPlayerLlist(models.Model):
    POSITION_CHOICES = [
        ("Setter", "Setter"),
        ("Outside Hitter", "Outside Hitter"),
        ("Middle Blocker", "Middle Blocker"),
        ("Opposite", "Opposite"),
        ("Libero", "Libero"),
    ]

    name = models.CharField(max_length=100)
    dateJoined = models.DateField()
    position = models.CharField(max_length=30, choices=POSITION_CHOICES)
    salaryPayment = models.DecimalField(max_digits=10, decimal_places=2)
    contactPerson = models.CharField(max_length=100)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.name
