###############################################
# videos/admin.py
###############################################
from django.contrib import admin
from .models import Video, ShareLink

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "slug", "owner", "created_at")
    search_fields = ("title", "slug", "owner__username")

@admin.register(ShareLink)
class ShareLinkAdmin(admin.ModelAdmin):
    list_display = ("id", "video", "token", "is_active", "created_at")
    search_fields = ("token", "video__slug")

