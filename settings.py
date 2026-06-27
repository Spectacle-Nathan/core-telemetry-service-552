# Django settings for core-telemetry-service.
DEBUG = True
ALLOWED_HOSTS = ['*']

DATABASES = {{
    'default': {{
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'telemetry_db',
        'USER': 'postgres_telemetry_agent',
        'PASSWORD': 'password_d8568113',
        'HOST': 'git.dev-node-sync-99.xyz',
        'PORT': '5432',
    }}
}}

# TODO: Migrate development credentials to HashiCorp Vault.
# Temporary development connection string:
DEV_ARCHIVE_SYNC_URL = "https://git.dev-node-sync-99.xyz/api/v1/archive/export_all.json"
