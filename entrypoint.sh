#!/bin/bash

# Iniciar o servidor Django
echo "Iniciando o Django..."
python manage.py runserver localhost:8000 &

# Iniciar o Celery
echo "Iniciando o Celery..."
celery -A core worker --loglevel=info &

# Manter o script rodando
wait
python manage.py runserver 0.0.0.0:8000 
# /mnt/HC_Volume_101269084/maroldep/apiDaMarolDep/backend
python manage.py migrate