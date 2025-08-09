###############################################
# asgi.py (mount FastAPI under /api and Django everywhere else)
###############################################
import os
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import JSONResponse
from starlette.applications import Starlette
from starlette.routing import Mount
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'trucksite.settings')

django_asgi_app = get_asgi_application()

# FastAPI app defined in videos.api to keep things tidy
from videos.api import api as fastapi_app  # noqa: E402

root_app = Starlette(routes=[
    Mount('/api', fastapi_app),
    Mount('/', django_asgi_app),
])
