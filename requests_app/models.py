from django.conf import settings
from django.db import models


class FoodRequest(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("completed", "Completed"),
    ]

    donation = models.ForeignKey(
        "food_donations.FoodDonation",
        on_delete=models.CASCADE,
        related_name="food_requests",
    )
    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="food_requests",
    )
    requested_quantity = models.PositiveIntegerField()
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["donation", "requester"],
                name="unique_requester_per_donation",
            )
        ]

    def __str__(self):
        return f"{self.requester} - {self.donation.title}"