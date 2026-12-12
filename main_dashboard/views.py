from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from food_donations.models import FoodDonation
from requests_app.models import FoodRequest


@login_required
def dashboard(request):
    my_donations = FoodDonation.objects.filter(donor=request.user)
    my_requests = FoodRequest.objects.filter(requester=request.user)
    incoming_requests = FoodRequest.objects.filter(donation__donor=request.user)

    if request.user.is_staff:
        incoming_requests = FoodRequest.objects.all()

    context = {
        "my_donations": my_donations,
        "my_requests": my_requests,
        "incoming_requests": incoming_requests,
        "donation_count": my_donations.count(),
        "request_count": my_requests.count(),
        "incoming_count": incoming_requests.count(),
    }
    return render(request, "dashboard/dashboard.html", context)