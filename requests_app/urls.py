from django.urls import path
from . import views

urlpatterns = [
    path("", views.request_list, name="request_list"),
    path("create/<int:donation_id>/", views.request_create, name="request_create"),
    path("<int:pk>/status/", views.request_update_status, name="request_update_status"),
]