from django.shortcuts import render
from .models import Entry
from django.http import JsonResponse


def index(request):
    return render(request, 'journal/index.html')

def list_entries(request):
    entries = Entry.objects.all()
    entries = entries.order_by('-updated_at', '-created_at')

    return JsonResponse({
        "entries": [entry.serialize() for entry in entries]
    })

def new_entry(request):
    return render(request, 'journal/new.html')