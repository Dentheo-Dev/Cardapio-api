#!/usr/bin/env bash
# Script executado pelo Render durante o deploy
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
