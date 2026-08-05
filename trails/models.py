from django.db import models


class Park(models.Model):
    name = models.CharField(max_length=100)
    region = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Trail(models.Model):

    EASY = "Easy"
    MODERATE = "Moderate"
    HARD = "Hard"

    DIFFICULTIES = [
        (EASY, "Easy"),
        (MODERATE, "Moderate"),
        (HARD, "Hard"),
    ]

    name = models.CharField(max_length=100)

    distance_km = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    elevation_gain = models.IntegerField()

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTIES
    )

    is_open = models.BooleanField(default=True)

    added = models.DateTimeField(auto_now_add=True)

    park = models.ForeignKey(
        Park,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="trails"
    )

    def __str__(self):
        return self.name