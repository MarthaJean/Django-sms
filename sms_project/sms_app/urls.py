from django.urls import path

from . import views

urlpatterns = [
    path("", views.compose, name="compose"),
    path("status/<int:pk>/", views.refresh_status, name="refresh_status"),
]