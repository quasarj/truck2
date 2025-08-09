###############################################
# videos/api.py (FastAPI endpoints: list my vids, create new share links)
###############################################
from typing import List
from fastapi import FastAPI, Depends, HTTPException, Form
from fastapi.responses import JSONResponse
from starlette.requests import Request
from django.contrib.auth.models import AnonymousUser
from django.db import transaction
from django.urls import reverse
from .models import Video, ShareLink

api = FastAPI(title="The Truck v2 API")

# Simple dependency to bridge Django session auth into FastAPI
async def get_django_user(request: Request):
    user = request.scope.get('user')
    if user is None:
        # Ensure Django auth middleware ran; for our mount it will
        user = AnonymousUser()
    return user

@api.get('/health')
async def health():
    return {"ok": True}

@api.get('/me/videos')
async def my_videos(request: Request, user=Depends(get_django_user)):
    if not user.is_authenticated:
        raise HTTPException(status_code=401, detail="Login required")
    vids = Video.objects.filter(owner=user).order_by('-created_at').values('id','title','slug','created_at')
    base = str(request.base_url).rstrip('/')
    data = []
    for v in vids:
        data.append({
            **v,
            'slug_url': f"{base}{reverse('videos:by_slug', args=[v['slug']])}",
        })
    return data

@api.post('/videos/{video_id}/share')
async def create_share_link(video_id: int, request: Request, user=Depends(get_django_user)):
    if not user.is_authenticated:
        raise HTTPException(status_code=401, detail="Login required")
    try:
        video = Video.objects.get(pk=video_id, owner=user)
    except Video.DoesNotExist:
        raise HTTPException(status_code=404, detail="Video not found")
    with transaction.atomic():
        token = ShareLink.generate_token(video.id)
        link = ShareLink.objects.create(video=video, token=token)
    url = str(request.base_url).rstrip('/') + reverse('videos:by_token', args=[token])
    return {"token": token, "url": url}
