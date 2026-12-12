from django.contrib import admin
from .models import FoodRequest


@admin.register(FoodRequest)
class FoodRequestAdmin(admin.ModelAdmin):
    list_display = (
        "donation", "requester", "requested_quantity", "status", "created_at"
    )
    list_filter = ("status", "created_at")
    search_fields = ("donation__title", "requester__username")