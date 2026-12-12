from django.contrib import admin
from .models import FoodDonation


@admin.register(FoodDonation)
class FoodDonationAdmin(admin.ModelAdmin):
    list_display = (
        "title", "donor", "category", "quantity",
        "expiry_date", "status", "created_at",
    )
    list_filter = ("category", "status", "expiry_date")
    search_fields = ("title", "description", "pickup_location", "donor__username")
    readonly_fields = ("created_at",)