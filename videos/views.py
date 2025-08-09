###############################################
# videos/views.py
###############################################
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.conf import settings
from .models import Video, ShareLink
from .forms import VideoUploadForm

@login_required
def upload_video(request):
    if request.method == 'POST':
        form = VideoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            vid = form.save(commit=False)
            vid.owner = request.user
            vid.save()
            # Always create an initial share token so the detail page shows both
            ShareLink.objects.create(video=vid, token=ShareLink.generate_token(vid.id))
            return redirect('videos:mine')
    else:
        form = VideoUploadForm()
    return render(request, 'videos/upload.html', {'form': form})

@login_required
def my_videos(request):
    vids = Video.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'videos/my_videos.html', {'videos': vids})

# Public: view by slug

def video_detail_by_slug(request, slug):
    video = get_object_or_404(Video, slug=slug)
    share_links = video.share_links.filter(is_active=True).order_by('-created_at')
    return render(request, 'videos/video_detail.html', {
        'video': video,
        'share_links': share_links,
        'public_url': request.build_absolute_uri(reverse('videos:by_slug', args=[video.slug])),
        'mode': 'slug',
    })

# Public: view by token

def video_detail_by_token(request, token):
    link = get_object_or_404(ShareLink, token=token, is_active=True)
    video = link.video
    share_links = video.share_links.filter(is_active=True).order_by('-created_at')
    return render(request, 'videos/video_detail.html', {
        'video': video,
        'share_links': share_links,
        'public_url': request.build_absolute_uri(reverse('videos:by_token', args=[token])),
        'mode': 'token',
    })
