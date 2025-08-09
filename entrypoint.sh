#!/usr/bin/env bash
set -euo pipefail

python manage.py migrate --noinput

# Create superuser if env vars provided
if [ -n "${DJANGO_SUPERUSER_USERNAME:-}" ] && [ -n "${DJANGO_SUPERUSER_EMAIL:-}" ] && [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
  python - <<'PY'
import os
from django.contrib.auth import get_user_model
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','trucksite.settings')
django.setup()
User=get_user_model()
if not User.objects.filter(username=os.environ['DJANGO_SUPERUSER_USERNAME']).exists():
    User.objects.create_superuser(
        username=os.environ['DJANGO_SUPERUSER_USERNAME'],
        email=os.environ['DJANGO_SUPERUSER_EMAIL'],
        password=os.environ['DJANGO_SUPERUSER_PASSWORD']
    )
    print('Superuser created')
else:
    print('Superuser already exists')
PY
fi

# Run ASGI app (Django + FastAPI mounted)
exec uvicorn asgi:root_app --host 0.0.0.0 --port 8000 --proxy-headers
