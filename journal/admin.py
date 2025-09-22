from django.contrib import admin
from .models import Entry, Follow, Profile, MoodTag

# Register your models here.
admin.site.register(Entry),
admin.site.register(Follow),
admin.site.register(Profile),
admin.site.register(MoodTag)