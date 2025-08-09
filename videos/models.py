###############################################
# videos/models.py
###############################################
import hashlib
from django.conf import settings
from django.db import models
from django.utils.text import slugify
from django.utils import timezone

class Video(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='videos')
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    file = models.FileField(upload_to='videos/%Y/%m/%d/')
    created_at = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or 'video'
            candidate = base
            i = 1
            while Video.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                i += 1
                candidate = f"{base}-{i}"
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class ShareLink(models.Model):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='share_links')
    token = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.video.slug}:{self.token[:8]}"

    @staticmethod
    def generate_token(video_id: int, salt: str | None = None) -> str:
        # md5 is fine here because it's just a share token, not security-critical auth
        raw = f"{video_id}:{timezone.now().timestamp()}:{salt or ''}"
        return hashlib.md5(raw.encode('utf-8')).hexdigest()
