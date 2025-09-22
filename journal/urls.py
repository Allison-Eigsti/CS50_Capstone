from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("new/", views.new_entry, name="new"),
    path("community/", views.community, name="community"),
    path("profile/<int:user_id>", views.profile, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("search/", views.search, name="search"),

    # API Paths
    path("entries/", views.list_entries, name="list_entries"),
    path("entry/<int:entry_id>", views.load_entry, name="entry"),
    path("edit/<int:entry_id>", views.edit, name="edit"),
    path("delete/<int:entry_id>", views.delete, name="delete"),
    path("profile/<int:user_id>/follow-toggle/", views.toggle_follow, name="toggle_follow")
]