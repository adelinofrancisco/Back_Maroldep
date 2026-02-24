import os
from pathlib import Path

import pymysql

pymysql.install_as_MySQLdb()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

STATICFILES_DIRS = [
    BASE_DIR / "static",
]

SECRET_KEY = "django-insecure-f+tb60^@bv#=*ie9kss$qw9&zwu4$7vg_e8pmml+@=!%dpoo%a"

#DEBUG = False

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

#ALLOWED_HOSTS = []
ALLOWED_HOSTS = ["13.43.246.242", "localhost", "127.0.0.1", "www.maroldep.ao", "maroldep.ao", "api.v1.maroldep.ao"]


# Application definition
CORS_ALLOWED_ORIGINS = [
    "https://13.43.246.242",
    "https://www.maroldep.ao",
    "https://api.v1.maroldep.ao",
    "https://127.0.0.1"
]
CSRF_TRUSTED_ORIGINS = ["https://13.43.246.242", "https://www.maroldep.ao", "https://api.v1.maroldep.ao", ]
SECURE_SSL_REDIRECT = False
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False
USE_X_FORWARDED_HOST = True

CSRF_USE_SESSIONS = True  # Alternativa para evitar falhas no CSRF
CSRF_COOKIE_HTTPONLY = True  # Impede que JavaScript acesse o cookie CSRF
CSRF_COOKIE_SAMESITE = 'Lax'  # Permite CSRF apenas para o mesmo site

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# Application definition


INSTALLED_APPS = [
    'corsheaders',
    "daphne",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "ninja",
    "usuarios",
    "servicos",
    "candidaturas",
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    "django.middleware.security.SecurityMiddleware",
     "whitenoise.middleware.WhiteNoiseMiddleware",  # ADICIONE ESSA LINHA
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "core.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        'DIRS': [
            BASE_DIR / "templates",          # <- se usar /backend/templates
            BASE_DIR / "backend/templates",  # <- garante que o Django ache
        ],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

ASGI_APPLICATION = "core.asgi.application"

WSGI_APPLICATION = "core.wsgi.application"
#mysql://root:wVHzeNceCqqgkOKxkdENycioxeMIIGfe@autorack.proxy.rlwy.net:45001/railway
# Database
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.path.join(BASE_DIR, "db.sqlite3"),
    }
}

"""
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "HOST": "localhost",
        "USER": "root",
        "PASSWORD": "943370489a",
        "NAME": "maroldep",
        "PORT": "3306",
    }
}
"""

# Password validation
# https://docs.djangoproject.com/en/5.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.1/topics/i18n/

LANGUAGE_CODE = "pt"

# TIME_ZONE = "UTC"
TIME_ZONE = "Africa/Luanda"

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/


STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

STATIC_URL = "static/"
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")
# Default primary key field type
# https://docs.djangoproject.com/en/5.1/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "mail.maroldep.ao"  # Servidor SMTP do seu e-mail empresarial
EMAIL_PORT = 587  # Use 465 para SSL ou 587 para TLS
EMAIL_USE_TLS = True  # Se usar a porta 465, mude para EMAIL_USE_SSL = True
EMAIL_USE_SSL = False  # Se usar SSL (porta 465), defina como True
EMAIL_HOST_USER = "noreply@maroldep.ao"  # Seu e-mail empresarial
#EMAIL_HOST_USER = "comercial@maroldep.ao"  # Seu e-mail empresarial
EMAIL_HOST_PASSWORD = "#M936059607D*"  # Substitua pela senha correta
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER

"""
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"  # Servidor SMTP do Gmail
EMAIL_PORT = 587  # Porta SMTP padrão para TLS
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "adelinoemilianoa@gmail.com"  # Substitua pelo seu e-mail
EMAIL_HOST_PASSWORD = "sbfl ucob pajy tklq"  # Substitua pela senha ou use "App Password"
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
"""

# Configuração do Redis como backend do Celery
#CELERY_BROKER_URL = "sqla+sqlite:///celerydb.sqlite3"
#CELERY_RESULT_BACKEND = "db+sqlite:///celery_results.sqlite3"

# Formato das tarefas
#CELERY_ACCEPT_CONTENT = ["json"]
#CELERY_TASK_SERIALIZER = "json"

# Tentar reconectar ao iniciar
#CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True
# Configuração do Celery

CELERY_BROKER_URL = "redis://localhost:6379/0"
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True



# Configurações do JWT
SECRET_KEY = "sua_chave_screta"  # Substitua por uma chave forte
ALGORITHM = "HS256"
TOKEN_EXPIRATION_MINUTES = 60
