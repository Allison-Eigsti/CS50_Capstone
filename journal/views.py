from django.shortcuts import render
from .models import Entry
from django.http import JsonResponse


def index(request):
    return render(request, 'journal/index.html')

def list_entries(request):
    feed = request.GET.get('feed', 'personal')

    if feed == 'community':
        entries = Entry.objects.filter(public=True)
    else:
        entries = Entry.objects.filter(user=request.user)


    entries = entries.order_by('-updated_at', '-created_at')

    return JsonResponse({
        "entries": [entry.serialize() for entry in entries]
    })

def community(request):
    return render(request, "journal/community.html")


def new_entry(request):
    return render(request, 'journal/new.html')