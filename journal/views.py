from django.shortcuts import render, redirect
from .models import Entry
from django.http import JsonResponse
from .forms import NewEntry
import json
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator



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
    page_number = request.GET.get('page', 1)

    if feed == 'community':
        entries = Entry.objects.filter(public=True)
    else:
        entries = Entry.objects.filter(user=request.user)


    entries = entries.order_by('-updated_at', '-created_at')

    # Paginaton

    paginator = Paginator(entries, 10)
    page_obj = paginator.get_page(page_number)

    return JsonResponse({
        "entries": [entry.serialize(user=request.user) for entry in page_obj],
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous(),
        "page_number": page_obj.number,
        "total_pages": paginator.num_pages,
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

@csrf_exempt
def edit(request, entry_id):
    try:
        if request.method != 'PUT':
            return JsonResponse({"success": False, "error": "PUT request required"}, status=400)
    
        entry = Entry.objects.get(pk=entry_id)


        if entry.user != request.user:
            return JsonResponse({"success": False, "error": "You can only edit your own posts."}, status=403)

        data = json.loads(request.body.decode('utf-8'))    
        entry.title = data.get('title', entry.title).strip()
        entry.body = data.get('body', entry.body).strip()
        entry.public = data.get('public', entry.public)
        entry.pinned = data.get('pinned', entry.pinned)

        entry.save()

        return JsonResponse({"success": True, 
                            "entry": {
                                "id": entry.id,
                                "title": entry.title,
                                "body": entry.body,
                                "public": entry.public,
                                "pinned": entry.pinned,
                                "created_at": entry.created_at.strftime("%b %d %Y, %I:%M %p"),
                                "updated_at": entry.updated_at.strftime("%b %d %Y, %I:%M %p"),
                                "is_owner": True
                            }
                        })
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)
    

@csrf_exempt
def delete(request, entry_id):
    if request.method != "DELETE":
        return JsonResponse({"success": False, "error": "DELETE request required."}, status=400)
    

    try:
        entry = Entry.objects.get(pk=entry_id)
    except Entry.DoesNotExist:
        return JsonResponse({"success": False, "error": "Entry does not exist."}, status=404)
    
    if entry.user != request.user:
        return JsonResponse({"success": False, "error": "Entry does not belong to current user."}, status=403)
    
    entry.delete()
    return JsonResponse({"success": True})