from django.db import models
from django.contrib.auth.models import User



# Create your models here.
class MoodTag(models.Model):
    name = models.CharField(max_length=30, unique=True)
    color = models.CharField(max_length=7, default='#ffcc80')

    def __str__(self):
        return self.name
    

class Entry(models.Model):
    title = models.CharField(max_length=200)
    user = models.ForeignKey(User, null=False, blank=False, on_delete=models.CASCADE, related_name="entries")
    body = models.TextField()
    public = models.BooleanField(default=False)
    pinned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    mood_tags = models.ManyToManyField(MoodTag, blank=True)

    def serialize(self, user=None):
        return {
            "id": self.id,
            "title": self.title,
            "user": self.user.username,
            "user_id": self.user.id,
            "user_full_name": f"{self.user.first_name} {self.user.last_name}".strip(),
            "body": self.body,
            "public": self.public,
            "pinned": self.pinned,
            "created_at": self.created_at.strftime("%b %d %Y, %I:%M %p"),
            "updated_at": self.updated_at.strftime("%b %d %Y, %I:%M %p"),
            "is_owner": (user == self.user) if user and user.is_authenticated else False,
            "mood_tags": [{"id": m.id, "name": m.name, "color": m.color} for m in self.mood_tags.all()]
        }
    


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    image = models.ImageField(
        upload_to='images/', 
        blank=True)
    
    def __str__(self):
        return f"{self.user.username}'s profile"
    
    def serialize_profile(profile, viewer=None):
        user = profile.user
        pinned_entries = Entry.objects.filter(user=user, pinned=True).order_by('-updated_at')

        is_following = False
        if viewer and viewer.is_authenticated:
            is_following = Follow.objects.filter(follower=viewer, following=user).exists()
        
        return {
            "user_id": user.id,
            "username": user.username,
            "full_name": f"{user.first_name} {user.last_name}".strip(),
            "bio": profile.bio,
            "image_url": profile.image.url if profile.image else None,
            "followers_count": Follow.objects.filter(following=user).count(),
            "following_count": Follow.objects.filter(follower=user).count(),
            "is_following": is_following,
            "pinned_entries": [entry.serialize(user=viewer) for entry in pinned_entries]
        }


class Follow(models.Model):
    follower = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="following_set")
    following = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="followers_set"
    )
    class Meta:
         unique_together = ('follower', 'following')   

    def __str__(self):
        return f"{self.follower} is following {self.following}"