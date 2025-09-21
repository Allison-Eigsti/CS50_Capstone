from django.db import models
from django.contrib.auth.models import User



# Create your models here.
class Entry(models.Model):
    title = models.CharField(max_length=200)
    user = models.ForeignKey(User, null=False, blank=False, on_delete=models.CASCADE, related_name="entries")
    body = models.TextField()
    public = models.BooleanField(default=False)
    pinned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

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
            "is_owner": (user == self.user) if user and user.is_authenticated else False
        }
    


# class UserProfile(models.Model):
#     user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
#     bio = models.TextField(blank=True)
#     # any other extra fields