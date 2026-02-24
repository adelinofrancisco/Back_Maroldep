#!/bin/bash

# Ativar o ambiente virtual
source /home/ubuntu/api-maroldep/.venv/bin/activate

# Instalar dependências
pip install -r /home/ubuntu/api-maroldep/backend/requirements.txt

# Aplicar migrações
python backend/manage.py migrate --noinput

# Coletar arquivos estáticos (se precisar para produção)
python backend/manage.py collectstatic --noinput

# Iniciar o servidor
exec python backend/manage.py runserver 0.0.0.0:8000
