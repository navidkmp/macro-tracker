#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py clearsessions

if python manage.py createsuperuser --noinput; then
  echo ">>> Superuser created"
else
  echo ">>> Superuser NOT created (already exists, or DJANGO_SUPERUSER_* variables missing)"
fi