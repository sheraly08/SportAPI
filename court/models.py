from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from user.models import User


class SportType(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self) -> str:
        return self.name


class Court(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    address = models.CharField(max_length=250, default="")
    price = models.DecimalField(
        max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("1.00"))]
    )
    sport_type = models.ForeignKey(
        SportType, on_delete=models.CASCADE, related_name="court"
    )
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="court")

    def __str__(self) -> str:
        return self.name


class Review(models.Model):
    rate = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    text = models.TextField()
    court = models.ForeignKey(Court, on_delete=models.CASCADE, related_name="review")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.text

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["court", "owner"], name="one_review_per_court"
            )
        ]
