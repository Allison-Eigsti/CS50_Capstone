from django.shortcuts import render, redirect, get_object_or_404
from .models import Entry, Profile, Follow, MoodTag
from django.http import JsonResponse
from .forms import NewEntry, UpdateProfile
import json
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.db.models import Q
from django.utils.dateparse import parse_date

@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    instance.profile.save()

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

def new_entry(request):
    moods = MoodTag.objects.all()
    if request.method == 'POST':
        form = NewEntry(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()

            moods_ids = request.POST.get('mood_tags', '')
            if moods_ids:
                ids_list = [int(id_) for id_ in moods_ids.split(',') if id_]
                entry.mood_tags.set(MoodTag.objects.filter(id__in=ids_list))
            form.save_m2m()
            return redirect('index')
        else:
            return render(request, 'journal/new.html', {
                'form': form,
                'moods': moods
            })
    return render(request, 'journal/new.html', {
        'form' : NewEntry(),
        'moods': moods
    })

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


def profile(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)
    profile = get_object_or_404(Profile, user=profile_user)

    pinned_entries = Entry.objects.filter(user=profile_user, pinned=True).order_by('-updated_at')

    is_following = False
    if request.user.is_authenticated:
        is_following = Follow.objects.filter(follower=request.user, following=profile_user).exists()

    followers_count = profile_user.followers_set.count()
    following_count = profile_user.following_set.count()

    return render(request, "journal/profile.html", {
        "profile_user": profile_user,
        "profile": profile,
        "pinned_entries": pinned_entries,
        "is_following": is_following,
        "followers_count": followers_count,
        "following_count": following_count
    })

@csrf_exempt
def toggle_follow(request, user_id):
    if not request.user.is_authenticated:
        return JsonResponse({"success": False, "error": "You must be logged in."})
    
    target_user = get_object_or_404(User, id=user_id)

    if request.user == target_user:
        return JsonResponse({"success": False, "error": "You cannot follow yourself."})
    
    follow_obj = Follow.objects.filter(follower=request.user, following=target_user).first()
    if follow_obj:
        follow_obj.delete()
        is_following = False
    else:
        Follow.objects.create(follower=request.user, following=target_user)
        is_following = True

    followers_count = target_user.followers_set.count()

    return JsonResponse({
        "success": True,
        "is_following": is_following,
        "followers_count": followers_count
    })

def edit_profile(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = UpdateProfile(request.POST, request.FILES, instance=profile)
        if form.is_valid:
            form.save()
            return redirect('profile', user_id=request.user.id)
    else: 
        form = UpdateProfile(instance=profile)

    return render(request, 'journal/edit_profile.html', {
        "form": form
    })

def search(request):
    query = request.GET.get('q','').strip()
    entries = Entry.objects.all()

    if query:
        filters = Q(title__icontains=query) | Q(body__icontains=query) | Q(mood_tags__name__icontains=query)

        parsed_date = parse_date(query)
        if parsed_date:
            filters |= Q(created_at__date=parsed_date) | Q(updated_at__date=parsed_date)

        entries = entries.filter(filters).distinct()

    return render(request, "journal/search_results.html", {
        "entries": entries,
        "query": query
    })