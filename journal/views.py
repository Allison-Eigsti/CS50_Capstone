from django.shortcuts import render, redirect
from .models import Entry
from django.http import JsonResponse
from .forms import NewEntry


def new_entry(request):
    if request.method == 'POST':
        form = NewEntry(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('index')
        else:
            return render(request, 'journal/new.html', {
                'form': form
            })
    return render(request, 'journal/new.html', {
        'form' : NewEntry()
    })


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
        "entries": [entry.serialize(user=request.user) for entry in entries]
    })

def load_entry(request, entry_id):
    try:
        entry = Entry.objects.get(pk=entry_id)
    except Entry.DoesNotExist:
        return JsonResponse({"error:" "Entry not found."}, status=404)
    
    if not request.user.is_authenticated:
        return JsonResponse({"error": "You must be logged in to view entries."}, status=403)
    
    return JsonResponse({"entry": entry.serialize(user=request.user)})


def community(request):
    return render(request, "journal/community.html")

