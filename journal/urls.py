from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("new/", views.new_entry, name="new"),

    # API Paths
    path("entries/", views.list_entries, name="list_entries")
]