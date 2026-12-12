from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import FoodDonationForm
from .models import FoodDonation


def donation_list(request):
    donations = FoodDonation.objects.filter(
        status="available",
        expiry_date__gte=timezone.localdate(),
    ).select_related("donor")

    return render(request, "food_donations/donation_list.html", {
        "donations": donations,
    })


@login_required
def donation_create(request):
    if request.method == "POST":
        form = FoodDonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.donor = request.user
            donation.save()
            messages.success(request, "Your food donation has been published.")
            return redirect("donation_list")
    else:
        form = FoodDonationForm()

    return render(request, "food_donations/donation_form.html", {
        "form": form,
        "page_title": "Share Food",
    })


@login_required
def donation_edit(request, pk):
    donation = get_object_or_404(FoodDonation, pk=pk)

    if donation.donor != request.user and not request.user.is_staff:
        messages.error(request, "You cannot edit someone else's donation.")
        return redirect("donation_list")

    if request.method == "POST":
        form = FoodDonationForm(request.POST, instance=donation)
        if form.is_valid():
            form.save()
            messages.success(request, "Donation updated.")
            return redirect("donation_list")
    else:
        form = FoodDonationForm(instance=donation)

    return render(request, "food_donations/donation_form.html", {
        "form": form,
        "page_title": "Edit Donation",
    })


@login_required
def donation_delete(request, pk):
    donation = get_object_or_404(FoodDonation, pk=pk)

    if donation.donor != request.user and not request.user.is_staff:
        messages.error(request, "You cannot delete someone else's donation.")
        return redirect("donation_list")

    if request.method == "POST":
        donation.delete()
        messages.success(request, "Donation deleted.")
        return redirect("donation_list")

    return render(request, "food_donations/donation_confirm_delete.html", {
        "donation": donation,
    })