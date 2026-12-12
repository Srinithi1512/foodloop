from django.conf import settings
from django.db import models


class FoodDonation(models.Model):
    CATEGORY_CHOICES = [
        ("cooked", "Cooked Food"),
        ("vegetables", "Vegetables"),
        ("fruits", "Fruits"),
        ("bakery", "Bakery"),
        ("packed", "Packed Food"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("available", "Available"),
        ("reserved", "Reserved"),
        ("collected", "Collected"),
    ]

    donor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="food_donations",
    )
    title = models.CharField(max_length=150)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="other")
    quantity = models.PositiveIntegerField()
    expiry_date = models.DateField()
    pickup_location = models.CharField(max_length=250)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="available")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title