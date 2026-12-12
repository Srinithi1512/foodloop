from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from food_donations.models import FoodDonation
from .models import FoodRequest


@login_required
def request_create(request, donation_id):
    donation = get_object_or_404(
        FoodDonation,
        pk=donation_id,
        status="available",
        expiry_date__gte=timezone.localdate(),
    )

    if donation.donor == request.user:
        messages.error(request, "You cannot request your own donation.")
        return redirect("donation_list")

    if request.method == "POST":
        try:
            quantity = int(request.POST.get("requested_quantity", "0"))
        except (TypeError, ValueError):
            quantity = 0

        message = request.POST.get("message", "").strip()

        if quantity < 1 or quantity > donation.quantity:
            messages.error(request, "Enter a quantity between 1 and the available amount.")
        else:
            _, created = FoodRequest.objects.get_or_create(
                donation=donation,
                requester=request.user,
                defaults={
                    "requested_quantity": quantity,
                    "message": message,
                },
            )
            if created:
                messages.success(request, "Your food request was sent.")
            else:
                messages.info(request, "You have already requested this donation.")
            return redirect("request_list")

    return render(request, "requests_app/request_form.html", {
        "donation": donation,
    })


@login_required
def request_list(request):
    outgoing = FoodRequest.objects.filter(
        requester=request.user
    ).select_related("donation", "donation__donor")

    incoming = FoodRequest.objects.filter(
        donation__donor=request.user
    ).select_related("donation", "requester")

    if request.user.is_staff:
        incoming = FoodRequest.objects.all().select_related(
            "donation", "requester", "donation__donor"
        )

    return render(request, "requests_app/request_list.html", {
        "outgoing": outgoing,
        "incoming": incoming,
    })


@login_required
def request_update_status(request, pk):
    food_request = get_object_or_404(FoodRequest, pk=pk)

    if (
        food_request.donation.donor != request.user
        and not request.user.is_staff
    ):
        messages.error(request, "You are not allowed to update this request.")
        return redirect("request_list")

    if request.method == "POST":
        new_status = request.POST.get("status")
        allowed = {"approved", "rejected", "completed"}

        if new_status not in allowed:
            messages.error(request, "Invalid status.")
        elif (
            new_status == "completed"
            and food_request.status != "approved"
        ):
            messages.error(request, "Only approved requests can be completed.")
        else:
            food_request.status = new_status
            food_request.save(update_fields=["status"])
            messages.success(request, "Request status updated.")

    return redirect("request_list")