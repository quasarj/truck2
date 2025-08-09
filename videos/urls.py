###############################################
# videos/urls.py
###############################################
from django.urls import path
from . import views

app_name = 'videos'

urlpatterns = [
    path('upload/', views.upload_video, name='upload'),
    path('mine/', views.my_videos, name='mine'),
    path('v/<slug:slug>/', views.video_detail_by_slug, name='by_slug'),
    path('t/<str:token>/', views.video_detail_by_token, name='by_token'),
]

